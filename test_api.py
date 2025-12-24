from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == {"message": "Привет, это Юдин Владислав Александрович, группа ИВТ-432Б"}


def test_todo_lifecycle():
    # ensure empty
    r = client.get("/todo")
    assert r.status_code == 200
    assert r.json() == {"todos": []}

    # add
    payload = {"id": 1, "item": {"item": "First Todo", "status": "pending"}}
    r = client.post("/todo", json=payload)
    assert r.status_code == 200
    assert r.json()["message"] == "Todo added successfully"

    # get by id
    r = client.get("/todo/1")
    assert r.status_code == 200
    assert r.json()["todo"]["id"] == 1

    # update
    upd = {"item": "First Todo updated", "status": "done"}
    r = client.put("/todo/1", json=upd)
    assert r.status_code == 200

    # delete
    r = client.delete("/todo/1")
    assert r.status_code == 200
