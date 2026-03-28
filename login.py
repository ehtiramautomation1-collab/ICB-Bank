# login.py
# THIS IS THE SECOND FILE for login and bank registration

import json
import random
from datetime import datetime

class Bank_setup:
    def __init__(self):
        self.registratiion_data = {}

    def login(self):
        print("\n" + "=" * 55)
        print("                    LOGIN PHASE")
        print("=" * 55)
        print("Please enter your credentials to access your account.\n")

        users = []
        try:
            with open("signupinfo.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():  # skip empty lines
                        users.append(json.loads(line))
        except FileNotFoundError:
            print("❌ No registered users found. Please create an account first.")
            return False
        except Exception as e:
            print(f"Error reading user data: {e}")
            return False

        my_try = 0
        while my_try < 3:
            try:
                name = input("Enter your name: ").strip()
                password = input("Enter your password: ").strip()

                found = False
                for data in users:
                    if name == data.get("Name"):
                        if password == data.get("Password"):
                            print(f"✅ Login successful! Welcome back, {name}.")
                            return name
                        else:
                            print("❌ Incorrect password.")
                            my_try += 1
                            found = True
                            break

                if not found:
                    print("❌ Username not found.")
                    my_try += 1

            except Exception as e:
                print(f"Error: {e}")
                my_try += 1

        print("❌ You have reached the maximum login attempts (3). Account access blocked for security.")
        return False


class Bank_registor(Bank_setup):
    def __init__(self):
        super().__init__()

    def registration(self):
        print("\n" + "=" * 55)
        print("           BANK REGISTRATION PHASE")
        print("=" * 55)
        print("Please provide your personal details for bank records.\n")

        self.name = input("Enter your full name: ").strip()
        self.father = input("Enter your father's name: ").strip()
        self.mother = input("Enter your mother's name: ").strip()
        self.account_no = random.randint(123456789, 987654321)
        self.age = input("Enter your age: ").strip()

        current_time = datetime.now()
        self.time_stamp = current_time.strftime("%Y/%m/%d")

        print(f"✅ Your generated Bank Account Number is: {self.account_no}")
        print("Please keep this number safe.\n")
        return True

    def saving_data(self):
        self.registratiion_data = {
            "Name": self.name,
            "Father Name": self.father,
            "Mother Name": self.mother,
            "Age": self.age,
            "Bank No": self.account_no,
            "Issueing Date": self.time_stamp
        }

        with open("bankdata.json", "a", encoding='utf-8') as file:
            file.write(json.dumps(self.registratiion_data))
            file.write("\n")

        print("✅ Your bank registration details have been saved successfully.")
        return True