import json
import random
import unittest
from copy import deepcopy

from backend.app import review
from backend.app.agents.patient.agent import patient_known_context
from backend.app.agents.scenario.patient_generator import LIBRARY, SIMULATION_DATA, generate_patient_case
from backend.app.knowledge.generator import generate_case
from backend.app.knowledge.library import LEVELS
from backend.app.main import CASES


class PatientGeneratorTests(unittest.TestCase):
    def test_generated_cases_are_varied_consistent_and_role_filtered(self):
        for condition, data in SIMULATION_DATA.items():
            template = deepcopy(CASES[condition])
            cases = [generate_patient_case(template, random.Random(seed)) for seed in range(50)]
            self.assertEqual(template, CASES[condition])
            self.assertGreater(len({c["opening_statement"] for c in cases}), 1)
            self.assertTrue(any(not c["clinical_facts"]["associated_symptoms"]
                                and c["clinical_facts"]["severity"] == "No symptoms noticed" for c in cases))
            for case in cases:
                facts = case["clinical_facts"]
                entries = {item["id"]: item for item in data["symptoms"]}
                symptoms = ([] if facts["severity"] == "No symptoms noticed"
                            else [facts["main_complaint"], *facts["associated_symptoms"]])
                for detail in facts["symptom_details"]:
                    entry = entries[detail["id"]]
                    self.assertIn(entry["reportability"], ("patient", "both"))
                    self.assertEqual(detail["description"],
                                     entry["severity_descriptions"][detail["severity"].replace(" ", "_")])
                if symptoms:
                    self.assertIn(symptoms[0].lower(), case["opening_statement"].lower())
                    self.assertEqual(facts["laterality"], case["clinical_state"]["laterality"])
                known = json.loads(patient_known_context(case))
                self.assertNotIn("clinical_state", known)
                self.assertNotIn(case["condition"].lower(), json.dumps(known).lower())
                exam = review.exam_findings(case)
                self.assertEqual(exam["findings"], case["clinical_state"]["exam_findings"])
                self.assertEqual(exam, review.exam_findings(case))

    def test_patient_context_excludes_unexpected_clinical_fields(self):
        case = generate_patient_case(CASES["blepharitis"], random.Random(3))
        case["patient_profile"]["diagnosis"] = "hidden diagnosis"
        case["clinical_facts"]["exam_only"] = "hidden slit lamp finding"
        case["clinical_facts"]["symptom_details"] = [
            {"symptom": "itchy eyelids", "severity": "high", "exam_only": "hidden finding"}
        ]
        self.assertNotIn("hidden slit lamp finding", patient_known_context(case))
        self.assertNotIn("hidden finding", patient_known_context(case))
        self.assertNotIn("hidden diagnosis", patient_known_context(case))
        self.assertEqual(json.loads(patient_known_context(case))["clinical_facts"]["symptom_details"],
                         [{"symptom": "itchy eyelids", "severity": "high"}])

    def test_each_sampled_symptom_has_its_own_stable_severity(self):
        for condition, data in SIMULATION_DATA.items():
            cases = [generate_patient_case(CASES[condition], random.Random(seed)) for seed in range(100)]
            severities = set()
            different_within_one_case = False
            for case in cases:
                facts = case["clinical_facts"]
                details = facts["symptom_details"]
                symptoms = ([] if facts["severity"] == "No symptoms noticed"
                            else [facts["main_complaint"], *facts["associated_symptoms"]])
                self.assertEqual([item["symptom"] for item in details], symptoms)
                self.assertEqual(json.loads(patient_known_context(case))["clinical_facts"]["symptom_details"],
                                 [{key: item[key] for key in ("symptom", "severity", "description")}
                                  for item in details])
                if details:
                    self.assertEqual(facts["severity"], details[0]["severity"])
                levels = {item["severity"] for item in details}
                self.assertTrue(levels.issubset({level.replace("_", " ") for level in LEVELS}))
                severities.update(levels)
                different_within_one_case |= len(levels) > 1
            self.assertEqual(severities, {level.replace("_", " ") for level in LEVELS})
            self.assertTrue(different_within_one_case)

    def test_disease_severity_and_burden_use_pathology_rules(self):
        for condition, data in SIMULATION_DATA.items():
            for level in LEVELS:
                case = generate_case(LIBRARY, pathology_id=condition, disease_severity=level, seed=2)
                state = case["clinical_state"]
                self.assertEqual(state["disease_severity"], level)
                self.assertGreater(data["severity_model"]["symptom_burden"][level][state["symptom_burden"]], 0)
                entries = {item["id"]: item for item in data["symptoms"]}
                for detail in case["clinical_facts"]["symptom_details"]:
                    minimum = entries[detail["id"]].get("min_disease_severity", "very_low")
                    self.assertGreaterEqual(LEVELS.index(level), LEVELS.index(minimum))
                self.assertNotIn("disease_severity", patient_known_context(case))

    def test_findings_follow_the_assigned_eye_severity(self):
        for condition, data in SIMULATION_DATA.items():
            signs = {entry["id"]: entry for entry in data["signs"]}
            checked = 0
            for seed in range(25):
                case = generate_patient_case(CASES[condition], random.Random(seed))
                state = case["clinical_state"]
                for sign in state["signs"]:
                    source = signs[sign["sign_id"]]
                    if "by_severity" in source:
                        self.assertEqual(sign["finding"],
                                         source["by_severity"][state["eye_levels"][sign["eye"]]])
                        checked += 1
            self.assertGreater(checked, 0)

    def test_symptom_burden_none_does_not_invent_discomfort(self):
        for condition in SIMULATION_DATA:
            case = generate_case(LIBRARY, pathology_id=condition, symptom_burden="none", seed=3)
            entries = {item["id"]: item for item in SIMULATION_DATA[condition]["symptoms"]}
            self.assertTrue(all(entries[item["id"]].get("visual_awareness")
                                for item in case["clinical_facts"]["symptom_details"]))
