# tests/test_app.py
import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

# Inherit existing deduplication tests (placeholder)
def test_deduplicate():
    from app import deduplicate
    assert deduplicate([1, 2, 2, 3]) == [1, 2, 3]

# New login tests (YOUR CODE HERE)
def test_login_success(client):
    response = client.post(
        '/login',
        json={'username': 'admin', 'password': '123456'}
    )
    assert response.status_code == 200
    assert response.json['status'] == 'success'

def test_login_failure(client):
    response = client.post(
        '/login',
        json={'username': 'invalid', 'password': '123456'}
    )
    assert response.status_code == 401
    assert response.json['status'] == 'error'
