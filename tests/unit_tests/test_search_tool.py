from __future__ import annotations

import json
from typing import Any

from langchain_hydrafetch import HydrafetchSearchTool

RESULTS = [
    {
        "title": "Rate limiting in Go",
        "url": "https://example.com/go-rate-limit",
        "snippet": "A token bucket per client.",
        "rank": 1,
        "publishedAt": "2026-12-18T00:00:00.000Z",
        "data": None,
    },
    {
        "title": "Go Wiki: Rate Limiting",
        "url": "https://go.dev/wiki/RateLimiting",
        "snippet": "Prefer a token bucket.",
        "rank": 2,
        "publishedAt": None,
        "data": None,
    },
]


class FakeClient:
    def search(self, query: str, **kwargs: Any) -> Any:
        return {"query": query, "status": "ok", "results": RESULTS}


def test_search_keeps_the_publish_date_when_the_engine_gives_one() -> None:
    tool = HydrafetchSearchTool(api_key="test-key")
    tool._client = FakeClient()
    out = json.loads(tool.invoke({"query": "rate limit go"}))
    assert out["results"] == [
        {
            "title": "Rate limiting in Go",
            "url": "https://example.com/go-rate-limit",
            "publishedAt": "2026-12-18T00:00:00.000Z",
            "snippet": "A token bucket per client.",
        },
        {
            "title": "Go Wiki: Rate Limiting",
            "url": "https://go.dev/wiki/RateLimiting",
            "snippet": "Prefer a token bucket.",
        },
    ]
