import json
from pathlib import Path
from typing import Any, Dict, List

from openai import AsyncOpenAI

from ..config import OPENAI_API_KEY

client = AsyncOpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None
AGENTS_DIR = Path(__file__).parent


def require_client():
    if client is None:
        raise RuntimeError("OPENAI_API_KEY is missing. Add it to .env and restart FastAPI.")
    return client


def case_context(case: Dict[str, Any]) -> str:
    return json.dumps(case, ensure_ascii=False, indent=2)


def format_transcript(transcript: List[Dict[str, str]]) -> str:
    return "\n".join(
        f"{'EXAMINATION COMMAND' if item.get('kind') == 'command' else item['role'].upper()}: {item['content']}"
        for item in transcript
    )


def load_knowledge_section(path: Path, section: str) -> Any:
    text = path.read_text(encoding="utf-8")
    marker = f"<!-- archive-data: clinical_knowledge.json#{section} -->\n\n```json\n"
    if text.count(marker) != 1:
        raise ValueError(f"Expected exactly one {section} section in {path}")
    _, _, content = text.partition(marker)
    data, end, _ = content.partition("\n```")
    if not end:
        raise ValueError(f"Missing closing JSON fence for {section} in {path}")
    try:
        return json.loads(data)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in {section} section of {path}") from error
