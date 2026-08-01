from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Expense Tracker API"}


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "id": 100,
            "title": "Lunch",
            "amount": 150,
            "category": "Food",
            "date": "2026-08-01"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 100
    assert data["title"] == "Lunch"
    assert data["amount"] == 150
    assert data["category"] == "Food"
    assert data["date"] == "2026-08-01"


def test_get_expenses():
    response = client.get("/expenses")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_total_expenses():
    response = client.get("/expenses/total")

    assert response.status_code == 200
    assert "total" in response.json()
    assert isinstance(response.json()["total"], (int, float))


def test_filter_category():
    response = client.get("/expenses/category/Food")

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    for expense in response.json():
        assert expense["category"].lower() == "food"


def test_total_by_category():
    response = client.get("/expenses/total/Food")

    assert response.status_code == 200
    assert response.json()["category"] == "Food"
    assert "total" in response.json()
    assert isinstance(response.json()["total"], (int, float))


def test_delete_expense():
    response = client.delete("/expenses/100")

    assert response.status_code == 200
    assert response.json()["message"] == "Expense deleted successfully"


def test_delete_nonexistent_expense():
    response = client.delete("/expenses/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Expense not found."


def test_duplicate_expense_id():
    expense = {
        "id": 200,
        "title": "Coffee",
        "amount": 100,
        "category": "Food",
        "date": "2026-08-01"
    }

    first_response = client.post("/expenses", json=expense)

    assert first_response.status_code == 200

    second_response = client.post("/expenses", json=expense)

    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Expense ID already exists."

    client.delete("/expenses/200")