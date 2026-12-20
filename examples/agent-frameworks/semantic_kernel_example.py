"""Register OpiCalc reference tools with Microsoft Semantic Kernel."""
from semantic_kernel import Kernel
from semantic_kernel.functions import kernel_function
from opicalc_tools import search_drugs, check_interaction, search_guidelines


class OpiCalcReferencePlugin:
    @kernel_function(name="search_drugs", description="Search structured drug references by name.")
    def search_drugs(self, query: str) -> str:
        return search_drugs(query)

    @kernel_function(name="check_interaction", description="Look up an interaction reference for two medications.")
    def check_interaction(self, drug_one: str, drug_two: str) -> str:
        return check_interaction(drug_one, drug_two)

    @kernel_function(name="search_guidelines", description="Search clinical guideline references by topic.")
    def search_guidelines(self, query: str) -> str:
        return search_guidelines(query)


kernel = Kernel()
kernel.add_plugin(OpiCalcReferencePlugin(), plugin_name="OpiCalc")

if __name__ == "__main__":
    print("OpiCalc tools registered with Semantic Kernel.")
