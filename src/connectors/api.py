"""
Generic HTTP API connector using httpx.

Wraps a base URL + API key into a simple client with GET/POST helpers.
Authentication is sent as a Bearer token by default; adjust _headers() for
other schemes (Basic, query param, etc.).

Usage:
    from src.connectors.api import APIClient

    client = APIClient()
    data = client.get("/v1/records", params={"limit": 100})
"""

from typing import Any

import httpx

from src.config import API_BASE_URL, API_KEY


class APIClient:
    def __init__(self, base_url: str = API_BASE_URL, api_key: str = API_KEY):
        self.base_url = base_url.rstrip("/")
        self._api_key = api_key

    def _headers(self) -> dict[str, str]:
        headers: dict[str, str] = {"Accept": "application/json"}
        if self._api_key:
            headers["Authorization"] = f"Bearer {self._api_key}"
        return headers

    def get(self, path: str, params: dict | None = None) -> Any:
        """Send a GET request and return the parsed JSON response."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = httpx.get(url, headers=self._headers(), params=params or {})
        response.raise_for_status()
        return response.json()

    def post(self, path: str, payload: dict | None = None) -> Any:
        """Send a POST request with a JSON body and return the parsed JSON response."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = httpx.post(url, headers=self._headers(), json=payload or {})
        response.raise_for_status()
        return response.json()
