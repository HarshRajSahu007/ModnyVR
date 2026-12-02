import tempfile
import unittest
import json
import sqlite3
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from backend.app import db


class ProgressTests(unittest.TestCase):
    def test_case_snapshot_is_persisted_with_session(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(
            db, "PATH", str(Path(directory) / "snapshot.sqlite")
        ):
            case = {"case_id": "test", "patient_profile": {
                        "name": "Synthetic", "age": 20, "behaviour_axes": {"verbosity": "high"}},
                    "clinical_facts": {"symptom_details": [{"symptom": "dry eyes", "severity": "high"}]},
                    "clinical_state": {"exam_findings": ["Draft finding"]}}
            db.save_session({"session_id": "one", "created_at": "2026-01-01", "case": case,
                             "transcript": [], "status": "active", "report": None})
            with closing(sqlite3.connect(db.PATH)) as connection:
                row = connection.execute(
                    "SELECT case_json FROM case_snapshots WHERE session_id = ?", ("one",)
                ).fetchone()
            self.assertEqual(json.loads(row[0]), case)
            self.assertEqual(db.history()[0]["setup"]["behaviour_axes"], {"verbosity": "high"})

    def test_progress_ignores_not_assessed_scores(self):
        scores = {
            "communication_and_empathy": 2,
            "presenting_complaint_and_symptom_analysis": None,
            "relevant_ocular_and_general_history": 4,
            "red_flag_screening": None,
            "examination_planning": None,
            "clinical_reasoning": None,
            "explanation_and_management_communication": None,
        }
        with tempfile.TemporaryDirectory() as directory, patch.object(
            db, "PATH", str(Path(directory) / "progress.sqlite")
        ):
            for session_id, created_at, report_scores in (
                ("first", "2026-01-01", scores),
                (
                    "second",
                    "2026-01-02",
                    {**scores, "communication_and_empathy": None,
                     "relevant_ocular_and_general_history": None,
                     "presenting_complaint_and_symptom_analysis": 3},
                ),
                ("third", "2026-01-03", {key: None for key in scores}),
            ):
                db.save_session({
                    "session_id": session_id,
                    "created_at": created_at,
                    "case": {
                        "case_id": "test",
                        "patient_profile": {"name": "Synthetic", "age": 20},
                    },
                    "transcript": [],
                    "status": "finished",
                    "report": {"scores": report_scores},
                })

            result = db.progress()

        self.assertEqual(result["averages"], {
            "communication_and_empathy": 2,
            "relevant_ocular_and_general_history": 4,
            "presenting_complaint_and_symptom_analysis": 3,
        })
        self.assertEqual(result["trend"][0], {
            "at": "2026-01-01",
            "total": 6,
            "max": 8,
            "assessed": 2,
        })
        self.assertEqual(result["trend"][1]["total"], 3)
        self.assertEqual(result["trend"][1]["max"], 4)
        self.assertEqual(result["trend"][2]["total"], 0)
        self.assertEqual(result["trend"][2]["max"], 0)


if __name__ == "__main__":
    unittest.main()
