from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

expenses_db = []

class Expense(BaseModel):
    expenses_name: str
    expenses_type: str
    expenses_description: str
    expenses_price: float
    expenses_payment_type: str


@app.post("/addexpenses/")
def create_expenses(expense: Expense):

    
    expense_id = len(expenses_db) + 1

    new_expense = {
        "expenses_id": expense_id,
        "expenses_name": expense.expenses_name,
        "expenses_type": expense.expenses_type,
        "expenses_description": expense.expenses_description,
        "expenses_price": expense.expenses_price,
        "expenses_payment_type": expense.expenses_payment_type
    }

    expenses_db.append(new_expense)

    return {
        "msg": "Expense added successfully",
        "data": new_expense
    }


@app.get("/getexpenses")
def get_expenses():

    return {
        "msg": "Expenses data retrieved successfully",
        "data": expenses_db
    }


@app.get("/getexpensesbyid/{expenses_id}")
def get_expenses_by_id(expenses_id: int):

    for expense in expenses_db:

        if expense["expenses_id"] == expenses_id:

            return {
                "msg": "Expense data retrieved successfully",
                "data": expense
            }

    return {
        "msg": "Expense not found"
    }


@app.put("/updateexpenses/{expenses_id}")
def update_expenses(expenses_id: int, updated_expense: Expense):

    for expense in expenses_db:

        if expense["expenses_id"] == expenses_id:

            expense["expenses_name"] = updated_expense.expenses_name
            expense["expenses_type"] = updated_expense.expenses_type
            expense["expenses_description"] = updated_expense.expenses_description
            expense["expenses_price"] = updated_expense.expenses_price
            expense["expenses_payment_type"] = updated_expense.expenses_payment_type

            return {
                "msg": "Expense updated successfully",
                "data": expense
            }

    return {
        "msg": "Expense not found"
    }


@app.delete("/deleteexpenses/{expenses_id}")
def delete_expense(expenses_id: int):

    for expense in expenses_db:

        if expense["expenses_id"] == expenses_id:

            expenses_db.remove(expense)

            return {
                "msg": "Expense deleted successfully"
            }

    return {
        "msg": "Expense not found"
    }