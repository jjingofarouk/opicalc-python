import io
import json
import unittest
from unittest.mock import Mock

from python_example import run_imaging, run_lab


class ExampleTests(unittest.TestCase):
    def test_lab_uses_sdk(self):
        client = Mock()
        client.calculators.compute.return_value = {"result": {"value": 2}}
        self.assertEqual(run_lab(client)["result"]["value"], 2)
        client.calculators.compute.assert_called_once_with("method-comparison-deming", {
            "reference_values": "1,2,3,4,5", "test_values": "2,4,6,8,10",
        })

    def test_imaging_uses_documented_endpoint(self):
        class Response(io.BytesIO):
            headers = {"X-Request-Id": "req_test"}

        def open_url(request, timeout):
            self.assertEqual(request.full_url, "https://www.opicalc.com/api/v1/imaging/ellipsoid-volume")
            self.assertEqual(request.get_header("Authorization"), "Bearer test-key")
            self.assertEqual(json.loads(request.data)["lengthMm"], 30)
            return Response(b'{"result":{"volumeMl":4.7}}')

        self.assertEqual(run_imaging("test-key", open_url)["requestId"], "req_test")

    def test_missing_key(self):
        with self.assertRaises(ValueError):
            run_imaging("")


if __name__ == "__main__":
    unittest.main()
