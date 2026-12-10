
import os
import time
import pytest
import requests

BASE_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com")
MAX_SECONDS = 2.0


@pytest.fixture
def call():
    def _call(method, path, **kwargs):
        start = time.perf_counter()
        r = requests.request( method,BASE_URL + path, timeout=10, **kwargs)
        return r, time.perf_counter() - start

    return _call


def test_get_single_post(call):
    r, secs = call("GET", "/posts/1")

    assert r.status_code == 200  # 1. Status code
    assert secs < MAX_SECONDS  # 2. Response time
    assert "application/json" in r.headers["Content-Type"]

    data = r.json()  # 3. JSON body

    assert data["id"] == 1

    for field in ("userId", "id", "title", "body"):
        assert field in data


def test_create_post(call):
    body = { "title": "My first API test", "body": "Created by pytest", "userId": 1
    }

    r, secs = call("POST", "/posts", json=body)

    assert r.status_code == 201  # 201 = Created

    data = r.json()

    assert data["title"] == body["title"]
    assert "id" in data


