# history.py
# Clean Transaction History with Proper Amount Display

import json
from datetime import datetime

class History:
    def __init__(self):
        self.history_file = "history.json"

    def add_record(self, logging_name, action, amount=None, details=""):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        record = {
            "Timestamp": timestamp,
            "User": logging_name,
            "Action": action,
        }

        if amount is not None:
            if isinstance(amount, (int, float)):
                sign = "+" if "Deposit" in action or "Received" in action else "-"
                record["Amount"] = f"{sign}{amount} PKR"
            else:
                record["Amount"] = str(amount)

        if details:
            record["Details"] = details

        try:
            try:
                with open(self.history_file, "r", encoding='utf-8') as f:
                    history_list = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                history_list = []

            history_list.append(record)

            with open(self.history_file, "w", encoding='utf-8') as f:
                json.dump(history_list, f, indent=4)

        except Exception:
            pass

    def show_history(self, logging_name):
        print("\n" + "=" * 85)
        print(f"              TRANSACTION HISTORY - {logging_name.upper()}")
        print("=" * 85)

        try:
            with open(self.history_file, "r", encoding='utf-8') as f:
                history_list = json.load(f)

            user_history = [rec for rec in history_list if rec.get("User") == logging_name]

            if not user_history:
                print("No transactions found yet.")
                return

            for rec in user_history:
                print(f"🕒 {rec['Timestamp']}")
                print(f"   Action : {rec['Action']}")
                if "Amount" in rec:
                    print(f"   Amount : {rec['Amount']}")
                if "Details" in rec:
                    print(f"   Details: {rec['Details']}")
                print("-" * 80)

            print(f"Total records: {len(user_history)}")
            print("=" * 85)

        except FileNotFoundError:
            print("No history available yet.")
        except Exception:
            print("Could not read history.")