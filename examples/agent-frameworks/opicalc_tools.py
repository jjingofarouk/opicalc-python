"""Shared, read-only OpiCalc tools for agent examples."""
import json
from opicalc import OpiCalc


def search_drugs(query: str) -> str:
    """Search structured drug references by name."""
    return json.dumps(OpiCalc().drugs.search(query, limit=5))


def check_interaction(drug_one: str, drug_two: str) -> str:
    """Look up a pair of medications in the interaction reference."""
    return json.dumps(OpiCalc().interactions.check(drug_one, drug_two))


def search_guidelines(query: str) -> str:
    """Search the clinical guideline reference by topic."""
    return json.dumps(OpiCalc().guidelines.search(q=query, limit=5))
