# security.py
# Security module - PIN attempts, Account lock (24 hours), Daily limits

import json
from datetime import datetime

class Security:
    def __init__(self):
        self.securitydata = {}
        self.today = datetime.now().strftime("%Y/%m/%d")

    def setup_security(self, verify_name):
        print("\n" + "=" * 55)
        print("              SECURITY SETUP")
        print("=" * 55)

        try:
            with open("Security.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if data.get("Name") == verify_name:
                            print("✅ Security profile already exists.")
                            return True
        except FileNotFoundError:
            pass  # First time user - create new entry
        except Exception:
            pass

        # Create new security entry
        current_time = datetime.now()
        formatted_time = current_time.strftime("%Y/%m/%d")

        self.securitydata = {
            "Name": verify_name,
            "Daily Transaction Limit": 0,
            "Daily Withdraw Limit": 0,
            "Wrong PIN Attempt": 0,
            "Account Locked": False,
            "Last Transaction": formatted_time,
            "Account Lock Date": formatted_time
        }

        with open("Security.json", "a", encoding='utf-8') as file:
            file.write(json.dumps(self.securitydata))
            file.write("\n")

        print("✅ Security settings initialized successfully.")
        return True

    def locked_account(self, name):
        print("\n" + "=" * 55)
        print("              SECURITY ALERT")
        print("=" * 55)

        locked_save = []
        status_flag = False
        account_lock = False

        try:
            with open("Security.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if name == data.get("Name"):
                            data["Wrong PIN Attempt"] += 1
                            status_flag = True
                            if data["Wrong PIN Attempt"] >= 3:
                                data["Account Locked"] = True
                                data["Account Lock Date"] = self.today
                                account_lock = True
                                print(f"❌ Dear {name}, your account has been locked for 24 hours due to 3 wrong PIN attempts.")
                        locked_save.append(data)

            if status_flag:
                with open("Security.json", "w", encoding='utf-8') as file:
                    for user in locked_save:
                        file.write(json.dumps(user))
                        file.write("\n")

            if account_lock:
                return True
            return False

        except Exception as e:
            print(f"Error updating security: {e}")
            return False

    def Level_security_status(self, name):
        print("\n" + "=" * 55)
        print("           CHECKING ACCOUNT STATUS")
        print("=" * 55)

        LSS_save = []
        status_flag = False

        try:
            with open("Security.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if name == data.get("Name"):
                            if data["Account Locked"] == True:
                                if data["Account Lock Date"] == self.today:
                                    print("❌ Your account is currently locked for 24 hours.")
                                    print("Please try again after 24 hours from the lock date.")
                                    return False
                                else:
                                    # Unlock account if lock date is old
                                    data["Wrong PIN Attempt"] = 0
                                    data["Account Locked"] = False
                                    status_flag = True
                                    print("✅ Your account has been automatically unlocked.")
                            else:
                                status_flag = True
                        LSS_save.append(data)

            # Save any updates (e.g., unlocking)
            if status_flag:
                with open("Security.json", "w", encoding='utf-8') as file:
                    for user in LSS_save:
                        file.write(json.dumps(user))
                        file.write("\n")

            return status_flag

        except FileNotFoundError:
            print("❌ Security file not found. Please complete account setup first.")
            return False
        except Exception as e:
            print(f"Error checking security status: {e}")
            return False