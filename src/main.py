from fastapi import FastAPI, HTTPException
from src.models import Expense
from src.storage import load_data, save_data

app = FastAPI(
    title="Expense Tracker API",
    description="REST API for managing personal expenses",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Expense Tracker API"}


@app.post("/expenses")
def add_expense(expense: Expense):
    expenses = load_data()

    if any(e["id"] == expense.id for e in expenses):
        raise HTTPException(status_code=400, detail="Expense ID already exists.")

    expenses.append(expense.model_dump(mode="json"))
    save_data(expenses)

    return expense


@app.get("/expenses")
def get_expenses():
    return load_data()


@app.get("/expenses/category/{category}")
def filter_category(category: str):
    expenses = load_data()
    return [e for e in expenses if e["category"].lower() == category.lower()]


@app.get("/expenses/total")
def total():
    expenses = load_data()

    return {
        "total": sum(e["amount"] for e in expenses)
    }


@app.get("/expenses/total/{category}")
def total_category(category: str):
    expenses = load_data()

    total = sum(
        e["amount"]
        for e in expenses
        if e["category"].lower() == category.lower()
    )

    return {
        "category": category,
        "total": total
    }


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):

    expenses = load_data()

    new = [e for e in expenses if e["id"] != expense_id]

    if len(new) == len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found.")

    save_data(new)

    return {"message": "Expense deleted successfully"}