def test_create_tip(client):
    payload = {"title": "Use multi-stage builds", "content": "Reduces image size."}
    response = client.post("/tips", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Use multi-stage builds"
    assert data["content"] == "Reduces image size."
    assert "id" in data


def test_random_tip_empty(client):
    response = client.get("/tips/random")
    assert response.status_code == 404


def test_random_tip(client):
    client.post("/tips", json={"title": "Tip 1", "content": "Content 1"})
    response = client.get("/tips/random")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Tip 1"
