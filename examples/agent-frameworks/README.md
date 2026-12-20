# OpiCalc tools for Python agents

These examples expose drug search, interaction lookup and guideline search as read-only tools. They register tools without invoking a language model or sending an API request. Connect the resulting tools to your framework's agent when ready.

## Setup

Install the OpiCalc SDK and one framework in a virtual environment. Set `OPICALC_API_KEY` in your server environment using a key from the [OpiCalc developer sandbox](https://www.opicalc.com/developers/sandbox). Run commands from this directory.

| Framework | Install | Run | API sandbox |
| --- | --- | --- | --- |
| LangChain | `python -m pip install opicalc langchain-core` | `python langchain_example.py` | [Open sandbox](https://www.opicalc.com/developers/sandbox?utm_source=github&utm_medium=developer_referral&utm_campaign=python_agent_examples&utm_content=langchain) |
| LlamaIndex | `python -m pip install opicalc llama-index-core` | `python llamaindex_example.py` | [Open sandbox](https://www.opicalc.com/developers/sandbox?utm_source=github&utm_medium=developer_referral&utm_campaign=python_agent_examples&utm_content=llamaindex) |
| OpenAI Agents SDK | `python -m pip install opicalc openai-agents` | `python openai_agents_example.py` | [Open sandbox](https://www.opicalc.com/developers/sandbox?utm_source=github&utm_medium=developer_referral&utm_campaign=python_agent_examples&utm_content=openai_agents) |
| Pydantic AI | `python -m pip install opicalc pydantic-ai-slim` | `python pydantic_ai_example.py` | [Open sandbox](https://www.opicalc.com/developers/sandbox?utm_source=github&utm_medium=developer_referral&utm_campaign=python_agent_examples&utm_content=pydantic_ai) |
| Google ADK | `python -m pip install opicalc google-adk` | `python google_adk_example.py` | [Open sandbox](https://www.opicalc.com/developers/sandbox?utm_source=github&utm_medium=developer_referral&utm_campaign=python_agent_examples&utm_content=google_adk) |
| Semantic Kernel | `python -m pip install opicalc semantic-kernel` | `python semantic_kernel_example.py` | [Open sandbox](https://www.opicalc.com/developers/sandbox?utm_source=github&utm_medium=developer_referral&utm_campaign=python_agent_examples&utm_content=semantic_kernel) |

For an explicit synthetic API call, import `search_drugs` from `opicalc_tools` and call `search_drugs("amoxicillin")`. Some endpoints require a paid plan or credits. The framework examples themselves do not need model-provider keys.

## Integration notes

Keep keys on your server. Use synthetic inputs for evaluation and avoid sending patient identifiers. Review the [API data-handling page](https://www.opicalc.com/developers/data-handling) and your organization's privacy requirements before production use. Reference results require appropriate clinical review and are not a substitute for professional judgment. Handle `OpiCalcError` from the SDK in your application and apply your own authorization and rate limits to agent tools.

See the [developer documentation](https://www.opicalc.com/developers/docs) for endpoint details.

For offline registration tests, run `python -m unittest test_extended_frameworks.FrameworkRegistrationTests.test_google_adk` in the Google ADK environment and `python -m unittest test_extended_frameworks.FrameworkRegistrationTests.test_semantic_kernel` in the Semantic Kernel environment. Separate environments avoid dependency conflicts. The examples do not configure or invoke a model.
