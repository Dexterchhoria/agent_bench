"""Tests for Flask Notes API."""

import sys
import os
import json

sys.path.insert(
    0,
    os.path.join(
        os.path.dirname(__file__),
        '..'
    )
)

from app import app  # type: ignore


def test_home():

    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200


def test_create_note():

    client = app.test_client()

    payload = {
        "title": "Test Note",
        "content": "Hello"
    }

    response = client.post(
        "/notes",
        data=json.dumps(payload),
        content_type="application/json"
    )

    assert response.status_code in [200, 201]


def test_get_notes():

    client = app.test_client()

    response = client.get("/notes")

    assert response.status_code == 200


def test_get_single_note():

    client = app.test_client()

    response = client.get("/notes/1")

    assert response.status_code in [200, 404]


def test_update_note():

    client = app.test_client()

    payload = {
        "title": "Updated",
        "content": "Updated content"
    }

    response = client.put(
        "/notes/1",
        data=json.dumps(payload),
        content_type="application/json"
    )

    assert response.status_code in [200, 404]


def test_delete_note():

    client = app.test_client()

    response = client.delete("/notes/1")

    assert response.status_code in [200, 404]