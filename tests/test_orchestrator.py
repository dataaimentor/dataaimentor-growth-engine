import json
import urllib.request

import pytest

from growth_engine.orchestrator import (
    ALLOWED_TARGETS,
    DispatchError,
    build_operations_plan,
    dispatch_workflow,
)


def test_plan_is_recommendation_only():
    plan = build_operations_plan([
        {"post_id": "r1", "format": "reel", "views": 500, "skip_rate": 90, "avg_watch_seconds": 2.0},
        {"post_id": "r2", "format": "reel", "views": 50, "skip_rate": 70, "avg_watch_seconds": 5.0},
    ])
    assert plan["publishing_enabled"] is False
    assert plan["mode"] == "recommendation_only"
    assert plan["top_posts"][0]["post_id"] == "r1"


def test_only_allowlisted_workflows_can_dispatch():
    with pytest.raises(DispatchError):
        dispatch_workflow("publish.yml", token="fake")
    with pytest.raises(DispatchError):
        dispatch_workflow("unknown", token="fake")


def test_dispatch_requires_token():
    with pytest.raises(DispatchError, match="CROSS_REPO_GITHUB_TOKEN"):
        dispatch_workflow("guides_produce", token="")


def test_guides_dispatch_targets_production_buffer_only(monkeypatch):
    captured = {}

    class Response:
        status = 204
        def __enter__(self): return self
        def __exit__(self, *args): return False

    def fake_urlopen(req, timeout):
        captured["url"] = req.full_url
        captured["body"] = json.loads(req.data)
        captured["headers"] = dict(req.header_items())
        return Response()

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    result = dispatch_workflow("guides_produce", token="test-token")
    assert result["publishing_triggered"] is False
    assert result["mode"] == "production_buffer_only"
    assert captured["url"].endswith("/dataaimentor/guides/actions/workflows/produce.yml/dispatches")
    assert captured["body"]["inputs"] == {"count": "2"}


def test_platform_preview_is_explicitly_preview():
    captured = {}
    class Response:
        status = 204
        def __enter__(self): return self
        def __exit__(self, *args): return False
    def fake_urlopen(req, timeout):
        captured["body"] = json.loads(req.data)
        return Response()
    import growth_engine.orchestrator as mod
    original = mod.urllib.request.urlopen
    mod.urllib.request.urlopen = fake_urlopen
    try:
        result = dispatch_workflow("platform_preview", token="test-token", topic="Idempotent CDC")
    finally:
        mod.urllib.request.urlopen = original
    assert result["mode"] == "preview_only"
    assert captured["body"]["inputs"]["topic"] == "Idempotent CDC"
    assert result["publishing_triggered"] is False
