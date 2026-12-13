import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    database = str(tmp_path / "test_students.db")

    app = create_app({
        "TESTING": True,
        "DATABASE": database
    })

    with app.test_client() as client:
        yield client


def test_add_student(client):
    response = client.post("/add", data={
        "name": "Ali Ahmed",
        "email": "ali@example.com",
        "registration_number": "BSSE-001",
        "department": "Software Engineering"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Ali Ahmed" in response.data


def test_view_students(client):
    client.post("/add", data={
        "name": "Sara Khan",
        "email": "sara@example.com",
        "registration_number": "BSSE-002",
        "department": "Computer Science"
    })

    response = client.get("/")

    assert response.status_code == 200
    assert b"Sara Khan" in response.data


def test_update_student(client):
    client.post("/add", data={
        "name": "Ali Ahmed",
        "email": "ali@example.com",
        "registration_number": "BSSE-001",
        "department": "Software Engineering"
    })

    response = client.post("/update/1", data={
        "name": "Ali Updated",
        "email": "ali.updated@example.com",
        "registration_number": "BSSE-001",
        "department": "Computer Science"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Ali Updated" in response.data


def test_delete_student(client):
    client.post("/add", data={
        "name": "Ali Ahmed",
        "email": "ali@example.com",
        "registration_number": "BSSE-001",
        "department": "Software Engineering"
    })

    response = client.post("/delete/1", follow_redirects=True)

    assert response.status_code == 200
    assert b"Ali Ahmed" not in response.data