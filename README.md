# `opicalc` — Python SDK

## Install the 1.0.1 GitHub release

The release includes an installable artifact and SHA-256 checksums. Registry releases are published separately.

```bash
python -m pip install https://github.com/jjingofarouk/opicalc-python/releases/download/v1.0.1/opicalc-1.0.1-py3-none-any.whl
```

[View release and checksums](https://github.com/jjingofarouk/opicalc-python/releases/tag/v1.0.1)

Official zero-dependency Python client for the **OpiCalc Clinical & Drug API**.

- **7,953+ structured drug monographs**
- **191,000+ pairwise drug–drug interaction records** & batch medication-list screening
- **1,602+ calculator pages** in the searchable catalog, including **161 server-side compute implementations**
- **National & society clinical guidelines** search

Get a free API key (1,000 requests/month) at [opicalc.com/developers](https://www.opicalc.com/developers/sandbox?utm_source=github&utm_medium=developer_referral&utm_campaign=api_sdk_release_2026q4&utm_content=python_readme#dashboard).

## Installation

```bash
pip install git+https://github.com/jjingofarouk/opicalc-python.git@v1.0.1

# Registry installation
pip install opicalc
```

## Quickstart

```python
import os
from opicalc import OpiCalc

client = OpiCalc(api_key=os.environ["OPICALC_API_KEY"])

# 1. Check a drug-drug interaction
pair = client.interactions.check("warfarin", "aspirin")
if pair["has_interaction"]:
    print(pair["interaction"]["severity"], pair["interaction"]["description"])

# 2. Screen up to 20 drugs in a single request
screen = client.interactions.batch(["warfarin", "aspirin", "amiodarone", "fluconazole"])
print(f"Found {screen['interactions_found']} interactions across {screen['pairs_checked']} pairs")

# 3. Compute a clinical score server-side
egfr = client.calculators.compute(
    "egfr-ckd-epi-2021",
    {"creatinine_mg_dl": 1.2, "age_years": 58, "sex": "female"},
)
print(egfr["result"]["value"], egfr["result"]["unit"], egfr["result"]["interpretation"])

# 4. Search drugs & fetch monographs
hits = client.drugs.search("amoxicillin")
monograph = client.drugs.get("amoxicillin", fields=["dosing", "warnings"])

# 5. Search clinical guidelines
guidelines = client.guidelines.search(q="hypertension", country="uganda")
```

## Error Handling

```python
from opicalc import OpiCalc, OpiCalcError

try:
    client.drugs.get("unknown-drug")
except OpiCalcError as err:
    print(err.status, err.code, str(err), err.request_id)
```

## License

MIT — [OpiCalc](https://www.opicalc.com)

## Clinical and data-use scope

Calculator API responses include a source reference, limitations, and `clinical_validation_status: "not_independently_validated"`. Verify formulas, units, populations and local guidance before clinical use. Use synthetic examples while evaluating. Do not send patient data unless your organization has separately confirmed the applicable data rights, privacy terms and deployment safeguards. Keep API keys in server-side environment variables; do not place live keys in browser or mobile code.

## Laboratory and imaging examples

Run the [synthetic Python laboratory and quantitative imaging examples](./examples/quantitative-workflows/README.md).

## Agent framework examples

Register OpiCalc tools with [LangChain, LlamaIndex, OpenAI Agents or Pydantic AI](./examples/agent-frameworks/README.md).
