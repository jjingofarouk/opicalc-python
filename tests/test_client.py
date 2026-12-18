from __future__ import annotations

import io
import json
import unittest
import urllib.error
from email.message import Message
from unittest.mock import patch

from opicalc import OpiCalc, OpiCalcError


class _FakeResponse:
    def __init__(self, body: dict, headers: dict | None = None):
        self._raw = json.dumps(body).encode("utf-8")
        self.headers = Message()
        for k, v in (headers or {"X-Request-Id": "req_py_1"}).items():
            self.headers[k] = v

    def read(self) -> bytes:
        return self._raw

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class TestOpiCalcClient(unittest.TestCase):
    def test_requires_api_key_for_authed_endpoints(self):
        client = OpiCalc(api_key="")
        with self.assertRaises(OpiCalcError) as ctx:
            client.usage.get()
        self.assertEqual(ctx.exception.status, 401)
        self.assertEqual(ctx.exception.code, "missing_api_key")

    @patch("urllib.request.urlopen")
    def test_interactions_check_and_meta(self, mock_urlopen):
        mock_urlopen.return_value = _FakeResponse(
            {"drug1": "warfarin", "drug2": "aspirin", "has_interaction": True},
            {"X-Request-Id": "req_123", "X-OpiCalc-Plan": "api_sandbox"},
        )
        client = OpiCalc(api_key="opc_test_abc")
        res = client.interactions.check("warfarin", "aspirin")
        self.assertTrue(res["has_interaction"])
        self.assertEqual(client.last_meta["request_id"], "req_123")
        req = mock_urlopen.call_args[0][0]
        self.assertIn("drug1=warfarin", req.full_url)
        self.assertEqual(req.get_header("Authorization"), "Bearer opc_test_abc")

    @patch("urllib.request.urlopen")
    def test_http_error_raises_structured_opicalc_error(self, mock_urlopen):
        headers = Message()
        headers["Retry-After"] = "30"
        headers["X-Request-Id"] = "req_429"
        err_body = json.dumps({"error": {"code": "rate_limited", "message": "Too many requests"}}).encode("utf-8")
        mock_urlopen.side_effect = urllib.error.HTTPError(
            url="https://www.opicalc.com/api/v1/usage",
            code=429,
            msg="Too Many Requests",
            hdrs=headers,
            fp=io.BytesIO(err_body),
        )
        client = OpiCalc(api_key="opc_test_abc")
        with self.assertRaises(OpiCalcError) as ctx:
            client.usage.get()
        self.assertEqual(ctx.exception.status, 429)
        self.assertEqual(ctx.exception.code, "rate_limited")
        self.assertEqual(ctx.exception.retry_after, 30)
        self.assertEqual(ctx.exception.request_id, "req_429")


if __name__ == "__main__":
    unittest.main()
