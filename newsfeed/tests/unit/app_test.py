import runpy

import feedparser
import pytest


def load_app():
    return runpy.run_path("app.py")["app"].test_client()


def test_token_comes_from_the_environment(monkeypatch):
    monkeypatch.setenv("NEWSFEED_SERVICE_TOKEN", "placeholder-for-test")
    monkeypatch.setattr(feedparser, "parse", lambda url, **options: feedparser.FeedParserDict(feed={}, entries=[]))

    response = load_app().get("/api/feeds", headers={"X-Auth-Token": "placeholder-for-test"})

    assert response.status_code == 200


def test_start_fails_without_a_token(monkeypatch):
    monkeypatch.delenv("NEWSFEED_SERVICE_TOKEN", raising=False)

    with pytest.raises(KeyError):
        load_app()
