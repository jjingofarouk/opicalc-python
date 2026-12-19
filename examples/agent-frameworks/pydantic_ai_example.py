"""Register OpiCalc reference tools with Pydantic AI."""
from pydantic_ai import Agent
from opicalc_tools import search_drugs, check_interaction, search_guidelines

agent = Agent(None, tools=[search_drugs, check_interaction, search_guidelines])

if __name__ == "__main__":
    print("OpiCalc tools registered with the Pydantic AI agent.")
