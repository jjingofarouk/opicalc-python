"""Register OpiCalc reference tools with LangChain."""
from langchain_core.tools import tool
from opicalc_tools import search_drugs, check_interaction, search_guidelines

tools = [tool(fn) for fn in (search_drugs, check_interaction, search_guidelines)]

if __name__ == "__main__":
    print([item.name for item in tools])
