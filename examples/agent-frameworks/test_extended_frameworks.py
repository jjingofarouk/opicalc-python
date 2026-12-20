"""Offline registration and delegation checks. No API or model calls."""
import unittest
from unittest.mock import patch


class FrameworkRegistrationTests(unittest.TestCase):
    def test_google_adk(self):
        from google_adk_example import root_agent
        from opicalc_tools import search_drugs, check_interaction, search_guidelines
        self.assertEqual(root_agent.name, "opicalc_reference")
        self.assertEqual(root_agent.tools, [search_drugs, check_interaction, search_guidelines])

    def test_semantic_kernel(self):
        from semantic_kernel_example import kernel, OpiCalcReferencePlugin
        self.assertIn("OpiCalc", kernel.plugins)
        for name in ("search_drugs", "check_interaction", "search_guidelines"):
            self.assertIsNotNone(kernel.get_function("OpiCalc", name))
        with patch("semantic_kernel_example.search_drugs", return_value='{"ok":true}') as search:
            self.assertEqual(OpiCalcReferencePlugin().search_drugs("amoxicillin"), '{"ok":true}')
            search.assert_called_once_with("amoxicillin")


if __name__ == "__main__":
    unittest.main()
