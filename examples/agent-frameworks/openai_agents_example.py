"""Register OpiCalc reference tools with the OpenAI Agents SDK."""
from agents import function_tool
from opicalc_tools import search_drugs, check_interaction, search_guidelines

tools = [function_tool(fn) for fn in
         (search_drugs, check_interaction, search_guidelines)]

if __name__ == "__main__":
    print([item.name for item in tools])
