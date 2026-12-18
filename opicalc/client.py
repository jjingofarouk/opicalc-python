from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional, Sequence, Union

DEFAULT_BASE_URL = "https://www.opicalc.com/api/v1"


class OpiCalcError(Exception):
    """Raised when the OpiCalc API returns an error response."""

    def __init__(
        self,
        message: str,
        *,
        status: int = 500,
        code: str = "unknown_error",
        request_id: Optional[str] = None,
        docs_url: Optional[str] = None,
        upgrade_url: Optional[str] = None,
        retry_after: Optional[int] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.request_id = request_id
        self.docs_url = docs_url
        self.upgrade_url = upgrade_url
        self.retry_after = retry_after
        self.details = details


class _CalculatorsResource:
    def __init__(self, client: OpiCalc) -> None:
        self._client = client

    def list(
        self,
        *,
        q: Optional[str] = None,
        specialty: Optional[str] = None,
        computable_only: Optional[bool] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> Dict[str, Any]:
        return self._client._request(
            "GET",
            "/calculators",
            query={
                "q": q,
                "specialty": specialty,
                "computable_only": "true" if computable_only is True else ("false" if computable_only is False else None),
                "limit": limit,
                "offset": offset,
            },
        )

    def get(self, calculator_id: str) -> Dict[str, Any]:
        return self._client._request("GET", f"/calculators/{urllib.parse.quote(calculator_id, safe='')}")

    def compute(self, calculator: str, inputs: Dict[str, Any]) -> Dict[str, Any]:
        return self._client._request(
            "POST",
            "/calculators/compute",
            body={"calculator": calculator, "inputs": inputs},
        )


class _DrugsResource:
    def __init__(self, client: OpiCalc) -> None:
        self._client = client

    def search(self, q: str, *, limit: Optional[int] = None) -> Dict[str, Any]:
        return self._client._request("GET", "/drugs/search", query={"q": q, "limit": limit})

    def get(self, slug: str, *, fields: Optional[Union[Sequence[str], str]] = None) -> Dict[str, Any]:
        fields_param = ",".join(fields) if isinstance(fields, (list, tuple)) else fields
        return self._client._request(
            "GET",
            f"/drugs/{urllib.parse.quote(slug, safe='')}",
            query={"fields": fields_param},
        )


class _InteractionsResource:
    def __init__(self, client: OpiCalc) -> None:
        self._client = client

    def check(self, drug1: str, drug2: str) -> Dict[str, Any]:
        return self._client._request("GET", "/drugs/interactions", query={"drug1": drug1, "drug2": drug2})

    def for_drug(self, drug: str, *, limit: Optional[int] = None) -> Dict[str, Any]:
        return self._client._request("GET", "/drugs/interactions", query={"drug": drug, "limit": limit})

    def batch(self, drugs: Sequence[str]) -> Dict[str, Any]:
        return self._client._request("POST", "/drugs/interactions/batch", body={"drugs": list(drugs)})


class _GuidelinesResource:
    def __init__(self, client: OpiCalc) -> None:
        self._client = client

    def search(
        self,
        *,
        q: Optional[str] = None,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> Dict[str, Any]:
        return self._client._request("GET", "/guidelines", query={"q": q, "country": country, "limit": limit})


class _UsageResource:
    def __init__(self, client: OpiCalc) -> None:
        self._client = client

    def get(self) -> Dict[str, Any]:
        return self._client._request("GET", "/usage")


class OpiCalc:
    """Zero-dependency client for the OpiCalc Clinical & Drug API."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 15.0,
    ) -> None:
        self.api_key = api_key or os.environ.get("OPICALC_API_KEY", "")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.last_meta: Optional[Dict[str, Optional[str]]] = None

        self.calculators = _CalculatorsResource(self)
        self.drugs = _DrugsResource(self)
        self.interactions = _InteractionsResource(self)
        self.guidelines = _GuidelinesResource(self)
        self.usage = _UsageResource(self)

    def health(self) -> Dict[str, Any]:
        return self._request("GET", "/health", auth=False)

    def _request(
        self,
        method: str,
        path: str,
        *,
        query: Optional[Dict[str, Any]] = None,
        body: Optional[Dict[str, Any]] = None,
        auth: bool = True,
    ) -> Dict[str, Any]:
        if auth and not self.api_key:
            raise OpiCalcError(
                "Missing API key. Pass api_key=... to OpiCalc() or set OPICALC_API_KEY.",
                status=401,
                code="missing_api_key",
            )

        url = f"{self.base_url}{path}"
        if query:
            filtered = {k: str(v) for k, v in query.items() if v is not None and v != ""}
            if filtered:
                url = f"{url}?{urllib.parse.urlencode(filtered)}"

        headers = {"Accept": "application/json", "User-Agent": "opicalc-python/1.0.1"}
        if auth:
            headers["Authorization"] = f"Bearer {self.api_key}"
        data_bytes: Optional[bytes] = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data_bytes = json.dumps(body).encode("utf-8")

        req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method)

        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                self._capture_meta(resp.headers)
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            self._capture_meta(exc.headers)
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                payload = json.loads(raw)
            except Exception:
                payload = {}
            err = payload.get("error") if isinstance(payload, dict) else {}
            err = err if isinstance(err, dict) else {}
            retry_after_raw = exc.headers.get("Retry-After") if exc.headers else None
            raise OpiCalcError(
                err.get("message") or f"OpiCalc API error ({exc.code})",
                status=exc.code,
                code=err.get("code") or "api_error",
                request_id=err.get("request_id") or (self.last_meta or {}).get("request_id"),
                docs_url=err.get("docs_url"),
                upgrade_url=err.get("upgrade_url"),
                retry_after=int(retry_after_raw) if retry_after_raw and retry_after_raw.isdigit() else None,
                details=err,
            ) from exc

    def _capture_meta(self, headers: Any) -> None:
        if not headers:
            return
        self.last_meta = {
            "request_id": headers.get("X-Request-Id"),
            "plan": headers.get("X-OpiCalc-Plan"),
            "usage_month": headers.get("X-OpiCalc-Usage-Month"),
            "monthly_quota": headers.get("X-OpiCalc-Monthly-Quota"),
            "credits_remaining": headers.get("X-OpiCalc-Credits-Remaining"),
            "rate_limit_limit": headers.get("X-RateLimit-Limit"),
            "rate_limit_remaining": headers.get("X-RateLimit-Remaining"),
            "rate_limit_reset": headers.get("X-RateLimit-Reset"),
        }
