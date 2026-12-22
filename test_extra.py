
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Test 1: GET /posts/1
def test_get_post_1():
    response = requests.get(BASE_URL + "/posts/1")

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1


# Test 2: POST /posts
def test_create_post():
    payload = {
        "title": "My Test Post",
        "body": "This is a test post",
        "userId": 1
    }

    response = requests.post(
        BASE_URL + "/posts",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()
    assert data["title"] == "My Test Post"
