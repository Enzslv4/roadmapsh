import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def save(self):
        os.makedirs(DATA_DIR, exist_ok=True)
        FILE = os.path.join(DATA_DIR, f"expenses.json")
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(self.expenses, f, indent=4, ensure_ascii=False)
