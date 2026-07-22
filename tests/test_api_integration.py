from flask.testing import FlaskClient


def test_health_endpoint(client: FlaskClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_list_events_starts_empty(client: FlaskClient) -> None:
    response = client.get("/events")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_event_returns_201(client: FlaskClient) -> None:
    response = client.post(
        "/events",
        json={"title": "Konzert", "date": "2026-08-01", "location": "Berlin"},
    )
    assert response.status_code == 201
    body = response.get_json()
    assert body["id"] == 1
    assert body["title"] == "Konzert"


def test_create_event_without_title_returns_400(client: FlaskClient) -> None:
    response = client.post("/events", json={"date": "2026-08-01"})
    assert response.status_code == 400


def test_create_event_without_body_returns_400(client: FlaskClient) -> None:
    response = client.post("/events")
    assert response.status_code == 400


def test_get_single_event(client: FlaskClient) -> None:
    client.post("/events", json={"title": "Meetup", "date": "2026-08-02"})
    response = client.get("/events/1")
    assert response.status_code == 200
    assert response.get_json()["title"] == "Meetup"


def test_get_unknown_event_returns_404(client: FlaskClient) -> None:
    response = client.get("/events/99")
    assert response.status_code == 404


def test_update_event(client: FlaskClient) -> None:
    client.post("/events", json={"title": "Meetup", "date": "2026-08-02"})
    response = client.put("/events/1", json={"location": "Hannover"})
    assert response.status_code == 200
    assert response.get_json()["location"] == "Hannover"


def test_update_unknown_event_returns_404(client: FlaskClient) -> None:
    response = client.put("/events/99", json={"title": "X"})
    assert response.status_code == 404


def test_delete_event(client: FlaskClient) -> None:
    client.post("/events", json={"title": "Meetup", "date": "2026-08-02"})
    response = client.delete("/events/1")
    assert response.status_code == 204
    assert client.get("/events/1").status_code == 404


def test_delete_unknown_event_returns_404(client: FlaskClient) -> None:
    response = client.delete("/events/99")
    assert response.status_code == 404


def test_full_crud_flow(client: FlaskClient) -> None:
    client.post("/events", json={"title": "A", "date": "2026-01-01"})
    client.post("/events", json={"title": "B", "date": "2026-01-02"})
    assert len(client.get("/events").get_json()) == 2
    client.delete("/events/1")
    remaining = client.get("/events").get_json()
    assert len(remaining) == 1
    assert remaining[0]["title"] == "B"
