from __future__ import annotations

from typing import Any, Optional

import requests

from .exceptions import TicketAlgoAPIError


class TicketAlgoClient:
    """Minimal public Python SDK for TicketAlgo Live API."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        access_token: Optional[str] = None,
        base_url: str = "https://ticketalgo.com",
        timeout: float = 30.0,
    ):
        self.base_url = self._normalize_base_url(base_url)
        self.timeout = float(timeout)
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
            }
        )

        token = access_token or api_key
        if token:
            self.set_token(token)

    @staticmethod
    def _normalize_base_url(base_url: str) -> str:
        base = str(base_url or "").strip().rstrip("/")
        if not base:
            raise ValueError("base_url is required")
        if base.endswith("/api/v1"):
            return base
        return f"{base}/api/v1"

    def set_token(self, token: str) -> None:
        token = str(token or "").strip()
        if not token:
            raise ValueError("token is required")
        self.session.headers["Authorization"] = f"Bearer {token}"

    def clear_token(self) -> None:
        self.session.headers.pop("Authorization", None)

    def close(self) -> None:
        self.session.close()

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        url = f"{self.base_url}{path}"
        timeout = kwargs.pop("timeout", self.timeout)
        resp = self.session.request(method=method, url=url, timeout=timeout, **kwargs)

        if resp.status_code >= 400:
            payload: Any = None
            message = resp.text.strip() or "Request failed"
            try:
                payload = resp.json()
                if isinstance(payload, dict):
                    message = str(payload.get("detail") or payload.get("error") or message)
            except Exception:
                payload = None
            raise TicketAlgoAPIError(resp.status_code, message, payload=payload)

        if not resp.content:
            return None

        ctype = resp.headers.get("content-type", "")
        if "application/json" in ctype.lower():
            return resp.json()

        return resp.text

    # ----- Live API -----
    def live_check(self, url: str, platform: str) -> dict[str, Any]:
        return self._request("POST", "/live/check", json={"url": url, "platform": platform})

    def live_check_platform(self, platform: str, url: str) -> dict[str, Any]:
        return self._request("POST", f"/live/platforms/{platform}/check", json={"url": url})

    def live_quota(self) -> dict[str, Any]:
        return self._request("GET", "/live/quota")

    def live_history(
        self,
        page: int = 1,
        per_page: int = 20,
        platform: Optional[str] = None,
        source: Optional[str] = None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {"page": int(page), "per_page": int(per_page)}
        if platform:
            params["platform"] = platform
        if source:
            params["source"] = source
        return self._request("GET", "/live/history", params=params)

    def live_history_detail(self, log_id: int) -> dict[str, Any]:
        return self._request("GET", f"/live/history/{int(log_id)}")

    def live_stats(self, days: int = 30, monitor_id: Optional[int] = None) -> dict[str, Any]:
        params: dict[str, Any] = {"days": int(days)}
        if monitor_id is not None:
            params["monitor_id"] = int(monitor_id)
        return self._request("GET", "/live/stats", params=params)

    def live_platforms(self) -> list[dict[str, Any]]:
        return self._request("GET", "/live/platforms")
