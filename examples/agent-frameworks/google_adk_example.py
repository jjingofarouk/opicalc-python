"""Register OpiCalc reference tools with Google ADK."""
from google.adk.agents import Agent
from opicalc_tools import search_drugs, check_interaction, search_guidelines

root_agent = Agent(
    name="opicalc_reference",
    model="gemini-2.5-flash",
    instruction=(
        "Use the reference tools to retrieve OpiCalc records. Preserve source "
        "context and limitations. Do not make prescribing decisions or request "
        "patient identifiers."
    ),
    tools=[search_drugs, check_interaction, search_guidelines],
)

if __name__ == "__main__":
    print("OpiCalc tools registered with Google ADK.")
