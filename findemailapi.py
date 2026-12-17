"""
FindEmailAPI Python SDK — Zero external dependencies (Python 3.9+ stdlib only).
Waterfall B2B Work Email Finder & Deliverability Verification API.
"""

from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional


class FindEmailAPIError(Exception):
    def __init__(self, status: int, payload: Dict[str, Any]):
        self.status = status
        self.payload = payload
        msg = (payload.get("error") or {}).get("message") or f"HTTP {status}"
        super().__init__(msg)


class FindEmailAPI:
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: int = 20,
    ) -> None:
        self.api_key = api_key or os.getenv("FINDEMAILAPI_API_KEY", "")
        self.base_url = (base_url or os.getenv("FINDEMAILAPI_BASE_URL", "https://findemailapi.com")).rstrip("/")
        self.timeout = timeout

    def _request(
        self,
        method: str,
        path: str,
        body: Optional[Dict[str, Any]] = None,
        auth: bool = True,
    ) -> Dict[str, Any]:
        headers = {"Content-Type": "application/json", "User-Agent": "findemailapi-python/1.0.0"}
        if auth:
            if not self.api_key:
                raise ValueError("FINDEMAILAPI_API_KEY is required for authenticated endpoints.")
            headers["Authorization"] = f"Bearer {self.api_key}"

        data = json.dumps(body).encode("utf-8") if body is not None else None
        req = urllib.request.Request(f"{self.base_url}{path}", data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", errors="replace")
            try:
                payload = json.loads(raw)
            except Exception:
                payload = {"error": {"message": raw}}
            raise FindEmailAPIError(e.code, payload) from e

    def signup(self, email: str) -> Dict[str, Any]:
        raise RuntimeError("Sign in at https://findemailapi.com/dashboard/ to get your API key.")

    def domain_health(self, domain: str) -> Dict[str, Any]:
        """FREE: Inspect domain MX, SPF, DMARC, mail gateway, and work email patterns."""
        q = urllib.parse.urlencode({"domain": domain, "ch": "python_sdk"})
        return self._request("GET", f"/v1/domain/health?{q}", auth=False)

    def find_email(
        self,
        first_name: str,
        last_name: str,
        domain: str,
        verify: bool = True,
    ) -> Dict[str, Any]:
        """Find & verify a B2B work email (1 credit on hit, 0 on miss)."""
        return self._request(
            "POST",
            "/v1/email/find?ch=python_sdk",
            {
                "first_name": first_name,
                "last_name": last_name,
                "domain": domain,
                "verify": verify,
            },
        )

    def verify_email(self, email: str) -> Dict[str, Any]:
        """Verify email deliverability (0.2 credit, 0 on unknown)."""
        return self._request("POST", "/v1/email/verify?ch=python_sdk", {"email": email})

    def bulk_find(self, leads: List[Dict[str, str]]) -> Dict[str, Any]:
        """Batch waterfall enrich up to 50 leads."""
        return self._request("POST", "/v1/email/bulk?ch=python_sdk", {"leads": leads, "format": "json"})

    def account(self) -> Dict[str, Any]:
        """Check credit balance and active plan."""
        return self._request("GET", "/v1/account")

    def disposable(self, domain: str) -> Dict[str, Any]:
        """Check a domain against the public disposable list without a key."""
        query = urllib.parse.urlencode({"domain": domain, "ch": "python_sdk"})
        return self._request("GET", f"/v1/tools/disposable?{query}", auth=False)

    def bulk_verify(self, emails: List[str]) -> Dict[str, Any]:
        """Verify 1 to 100 emails. Use a longer client timeout for large batches."""
        return self._request("POST", "/v1/email/verify/bulk?ch=python_sdk", {"emails": emails})
