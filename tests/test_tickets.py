from fastapi.testclient import TestClient

from main import app
from app.db.database import reset_db, init_db

client = TestClient(app)


def setup_function():
    reset_db()
    init_db()


def create_sample_ticket(title="Issue", description="Something not working", status="open"):
    payload = {"title": title, "description": description, "status": status}
    r = client.post("/tickets/", json=payload)
    assert r.status_code == 201, r.text
    return r.json()


def test_create_ticket():
    ticket = create_sample_ticket()
    assert ticket["id"] == 1
    assert ticket["status"] == "open"
    assert ticket["title"] == "Issue"


def test_list_tickets():
    create_sample_ticket(title="A", description="a")
    create_sample_ticket(title="B", description="b")
    r = client.get("/tickets/")
    assert r.status_code == 200
    tickets = r.json()
    assert len(tickets) == 2
    assert tickets[0]["title"] == "A"
    assert tickets[1]["title"] == "B"


def test_get_ticket_found():
    t = create_sample_ticket()
    r = client.get(f"/tickets/{t['id']}")
    assert r.status_code == 200
    assert r.json()["status"] == "open"
    assert r.json()["title"] == "Issue"


def test_get_ticket_not_found():
    r = client.get("/tickets/999")
    assert r.status_code == 404


def test_update_ticket():
    t = create_sample_ticket()
    r = client.put(f"/tickets/{t['id']}", json={
        "title": "New Title",
        "description": "New Description",
        "status": "stalled"
    })
    assert r.status_code == 200, r.text
    updated = r.json()
    assert updated["title"] == "New Title"
    assert updated["status"] == "stalled"


def test_update_ticket_not_found():
    t = create_sample_ticket()
    r = client.put("/tickets/999", json={
        "title": "New Title",
        "description": "New Description",
        "status": "stalled"
    })
    assert r.status_code == 404, r.text


def test_close_ticket():
    t = create_sample_ticket()
    r = client.patch(f"/tickets/{t['id']}/close")
    assert r.status_code == 200
    assert r.json()["status"] == "closed"


def test_close_ticket_not_found():
    t = create_sample_ticket()
    r = client.patch("/tickets/999/close")
    assert r.status_code == 404


def test_close_ticket_already_closed():
    t = create_sample_ticket()
    client.patch(f"/tickets/{t['id']}/close")
    r = client.patch(f"/tickets/{t['id']}/close")
    assert r.status_code == 200
    assert r.json()["status"] == "closed"
    # assert r.json()["message"] == "Ticket already closed"



