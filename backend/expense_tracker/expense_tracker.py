import json
import os
from datetime import datetime as dt
import random

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE = os.path.join(DATA_DIR, "expenses.json")

class ExpenseFileError(Exception):
    """Raised when the JSON file exists but can't be used."""

class ExpenseTracker:
    def __init__(self):
        self.expenses = self.load()

    def load(self):
            if not os.path.exists(FILE):
                return []
            try:
                with open(FILE, encoding="utf-8") as f:
                    content = f.read().strip()
            except OSError as e:
                raise ExpenseFileError(f"could not read {FILE} ({e})") from e
            if not content:
                return []
            try:
                data = json.loads(content)
            except json.JSONDecodeError as e:
                raise ExpenseFileError(f"{FILE} is not valid JSON") from e
            if not isinstance(data, list):
                raise ExpenseFileError(f"{FILE} must contain a list of expenses.")
    
            return data

    def save(self):
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(self.expenses, f, indent=4, ensure_ascii=False)

    def add(self, description, amount):
        id = random.randint(10000, 99999)
        current_date = dt.now().strftime("%d/%m/%Y")
        expense = {
            "id": id,
            "date": current_date,
            "description": description,
            "amount": amount
        }
        self.expenses.append(expense)
        self.save()

    def list(self):
        for expense in self.expenses:
            print("-------------------------")
            print(f"Despesa ID {expense['id']}:\n- {expense['description']} ({expense['date']})\n- Valor: {expense['amount']}")
        print("-------------------------")

    def delete(self, id):
        for expense in self.expenses:
            if id == expense["id"]:
                self.expenses.remove(expense)
                self.save()
                print("Despesa apagada com sucesso.")
                return
        print("ID não encontrado, tente novamente com outro ID.")

    def update(self, id, description=None, amount=None):
        for expense in self.expenses:
            if id == expense["id"]:
                if description is not None:
                    expense["description"] = description
                if amount is not None:
                    expense["amount"] = amount
                self.save()
                print("Despesa atualizada com sucesso.")
                return
        print("ID não encontrado, tente novamente com outro ID.")

    def summary(self, month=None):
        total = 0
        if month is None:
            for expense in self.expenses:
                requested_month = int(expense["date"].split("/")[1])
                expense_year = int(expense["date"].split("/")[2])
                if expense_year == dt.now().year:
                    total += expense["amount"]
            print(f"Despesas totais:\n    {total:.2f} reais.")
            return
        for expense in self.expenses:
            requested_month = int(expense["date"].split("/")[1])
            expense_year = int(expense["date"].split("/")[2])
            if expense_year == dt.now().year:
                if month == requested_month:
                    total += expense["amount"]
        print(f"Despesas para o mes {month}:\n    {total:.2f} reais.")
