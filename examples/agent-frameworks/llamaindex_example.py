"""Register OpiCalc reference tools with LlamaIndex."""
from llama_index.core.tools import FunctionTool
from opicalc_tools import search_drugs, check_interaction, search_guidelines

tools = [FunctionTool.from_defaults(fn=fn) for fn in
         (search_drugs, check_interaction, search_guidelines)]

if __name__ == "__main__":
    print([item.metadata.name for item in tools])
