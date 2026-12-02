"""Small SQLite store (stdlib only): consultations, reports and a progress summary across restarts."""
import json, os, sqlite3
from contextlib import closing

PATH = os.getenv("DB_PATH", os.path.join(os.path.dirname(os.path.dirname(__file__)), "modnyvr.db"))


def _conn():
    c = sqlite3.connect(PATH)
    c.row_factory = sqlite3.Row
    c.execute("""CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY, created_at TEXT, student TEXT, patient TEXT,
                 case_id TEXT, setup TEXT, status TEXT, transcript TEXT, report TEXT)""")
    c.execute("CREATE TABLE IF NOT EXISTS case_snapshots(session_id TEXT PRIMARY KEY, case_json TEXT NOT NULL)")
    return c


def save_session(s):
    p = s["case"]["patient_profile"]
    setup = {k: p.get(k) for k in ("anxiety_level", "cooperation_level", "trait_levels", "personality", "behaviour_axes")}
    with closing(_conn()) as c, c:
        c.execute("INSERT OR REPLACE INTO sessions VALUES(?,?,?,?,?,?,?,?,?)",
                  (s["session_id"], s["created_at"], s.get("student_name"), f'{p["name"]}, {p["age"]}', s["case"]["case_id"],
                   json.dumps(setup), s["status"], json.dumps(s["transcript"]), json.dumps(s["report"]) if s.get("report") else None))
        c.execute("INSERT OR REPLACE INTO case_snapshots(session_id, case_json) VALUES(?, ?)",
                  (s["session_id"], json.dumps(s["case"])))


def history(limit=40):
    with closing(_conn()) as c:
        rows = c.execute("SELECT id,created_at,student,patient,case_id,setup,status,report IS NOT NULL AS has_report "
                         "FROM sessions ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
    return [{**dict(r), "setup": json.loads(r["setup"] or "{}"), "has_report": bool(r["has_report"])} for r in rows]


def get_report(sid):
    with closing(_conn()) as c:
        r = c.execute("SELECT patient,created_at,report FROM sessions WHERE id=?", (sid,)).fetchone()
    return r and r["report"] and {**json.loads(r["report"]), "patient_label": r["patient"], "created_at": r["created_at"]}


def progress():
    """Average score per category over all saved reports, oldest to newest."""
    with closing(_conn()) as c:
        rows = c.execute("SELECT created_at,report FROM sessions WHERE report IS NOT NULL ORDER BY created_at").fetchall()
    reports = [(r["created_at"], json.loads(r["report"])) for r in rows]
    totals = {}
    for _, rep in reports:
        for k, v in rep["scores"].items():
            if v is None:
                continue
            totals.setdefault(k, []).append(v)
    trend = []
    for created_at, rep in reports:
        scored = [score for score in rep["scores"].values() if score is not None]
        trend.append({
            "at": created_at,
            "total": sum(scored),
            "max": 4 * len(scored),
            "assessed": len(scored),
        })
    return {"sessions": len(reports),
            "averages": {k: round(sum(v) / len(v), 2) for k, v in totals.items()},
            "trend": trend}
