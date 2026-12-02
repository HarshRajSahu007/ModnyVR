import random
from typing import Any, Dict

from ...knowledge.generator import generate_case
from ...knowledge.library import LEVELS, Library

LIBRARY = Library(mode="draft")
SIMULATION_DATA = {condition: item.data for condition, item in LIBRARY.pathologies.items()}
SYMPTOM_SEVERITY_LEVELS = tuple(level.replace("_", " ") for level in LEVELS)


def generate_patient_case(template: Dict[str, Any], rng=None) -> Dict[str, Any]:
    """Generate a stable draft patient from the matching pathology knowledge."""
    rng = rng if rng is not None else random.SystemRandom()
    return generate_case(LIBRARY, pathology_id=template["case_id"], seed=rng.randrange(2 ** 32))
