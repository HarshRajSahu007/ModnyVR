import json
from pathlib import Path
from typing import Any, Dict, List

from openai import AsyncOpenAI

from ..config import OPENAI_API_KEY, OPENAI_TIMEOUT, REASONING_EFFORT

client = AsyncOpenAI(api_key=OPENAI_API_KEY, timeout=OPENAI_TIMEOUT, max_retries=1) if OPENAI_API_KEY else None
_effort_ok = bool(REASONING_EFFORT)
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


async def fast(method, **kwargs):
    """Calls a Responses API method with low reasoning effort (less thinking time = lower latency).
    If the model rejects the parameter, retries once without it and remembers not to send it again."""
    global _effort_ok
    if _effort_ok:
        try:
            return await method(reasoning={"effort": REASONING_EFFORT}, **kwargs)
        except Exception as error:  # BadRequestError for models without reasoning support
            if "reasoning" not in str(error).lower():
                raise
            _effort_ok = False
    return await method(**kwargs)
