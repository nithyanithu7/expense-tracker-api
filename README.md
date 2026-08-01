# Expense Tracker API

A REST API built with FastAPI to manage personal expenses. Data is stored in a local JSON file.

## Features

- Add Expense
- View All Expenses
- Filter Expenses by Category
- Calculate Total Expenses
- Calculate Total Expenses by Category
- Delete Expense

## Endpoints

- GET /
- POST /expenses
- GET /expenses
- GET /expenses/category/{category}
- GET /expenses/total
- GET /expenses/total/{category}
- DELETE /expenses/{expense_id}

## Installation

```bash
pip install -r requirements.txt
```

## Start Server

```bash
python -m uvicorn src.main:app --reload
```

## Run Tests

```bash
pytest
```

## API Documentation

After starting the server, open:

```text
http://127.0.0.1:8000/docs
```

## Example Request

POST /expenses

```json
{
  "id": 1,
  "title": "Lunch",
  "amount": 250,
  "category": "Food",
  "date": "2026-08-01"
}
```

## Example Response

```json
{
  "id": 1,
  "title": "Lunch",
  "amount": 250,
  "category": "Food",
  "date": "2026-08-01"
}
```

## Project Structure

```text
expense-tracker-api/
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── storage.py
│   └── expenses.json
│
└── tests/
    ├── __init__.py
    └── test_api.py
```