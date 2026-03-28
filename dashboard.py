# dashboard.py
# Main Dashboard with Improved History

from transaction import Transaction
from setting import Setting
from security import Security
from user_helpline import Helpline
from history import History

class Dashboard:
    def __init__(self):
        self.logging_name = ""
        self.transaction = Transaction()
        self.setting = Setting()
        self.security = Security()
        self.helpline=Helpline()
        self.history = History()

    def run(self, logging_name):
        self.logging_name = logging_name

        print("\n" + "=" * 60)
        print(f"     WELCOME TO YOUR PERSONAL BANKING DASHBOARD")
        print("=" * 60)
        print(f"Logged in as: {logging_name}\n")

        self.setting.setup_setting(logging_name)
        self.security.setup_security(logging_name)

        while True:
            try:
                check_account_status = self.security.Level_security_status(logging_name)

                if not check_account_status:
                    print("\n" + "=" * 60)
                    print("                  ACCOUNT LOCKED")
                    print("=" * 60)
                    print("Your account is blocked for 24 hours please try later.")
                    print(f"{logging_name} has been logged out due to account lock.")
                    print("=" * 60)
                    break

                print("\n" + "=" * 60)
                print("                    MAIN MENU")
                print("=" * 60)
                print(f"Welcome back, {logging_name}!")
                print("\n[1] Setup Bank Account")
                print("[2] Deposit Money")
                print("[3] Withdraw Money")
                print("[4] Transfer Money")
                print("[5] Pay Toll Fee")
                print("[6] Settings")
                print("[7] View History")
                print("[8] Add salary")
                print("[9]--> Write complaint")
                print("[10] Logout")
                print("-" * 60)

                choice = input("You select: ").strip()

                if choice == "1":
                    print("\n--- Setup Bank Account ---")
                    create_pin = self.transaction.is_pinaccept()
                    if create_pin:
                        if self.transaction.setup_bankaccount(logging_name):
                            print("✅ Account setup successful!")
                            self.history.add_record(logging_name, "Bank Account Setup", details="PIN created")

                elif choice == "2":
                    print("\n" + "-" * 50)
                    print("                    DEPOSIT MONEY")
                    print("-" * 50)
                    
                    # We will improve this later to capture actual amount
                    result = self.transaction.deposit()
                    if result == "wrong PIN":
                        self.security.locked_account(logging_name)
                        print("❌ Wrong PIN attempt recorded.")
                    elif result is True:
                        self.history.add_record(logging_name, "Deposit Money", amount="Success")
                        print("✅ Deposit recorded in history.")

                elif choice == "3":
                    result = self.transaction.withdraw()
                    if result == "wrong PIN":
                        self.security.locked_account(logging_name)
                    elif result is True:
                        self.history.add_record(logging_name, "Withdraw Money", amount="Success")

                elif choice == "4":
                    print("\n--- Transfer Money ---")
                    result = self.transaction.transfor_money()
                    if result == "wrong PIN":
                        self.security.locked_account(logging_name)
                    elif result is True:
                        self.history.add_record(logging_name, "Money Transfer", amount="Success")

                elif choice == "5":
                    result = self.transaction.toll_tax()
                    if result == "wrong PIN":
                        self.security.locked_account(logging_name)
                    elif result is True:
                        self.history.add_record(logging_name, "Toll Fee Payment", amount=160)

                elif choice == "6":
                    print("\n--- Settings ---")
                    print("[1] Change Name  [2] Change PIN  [3] Signup Info  [4] Delete Account  [5] Back")
                    sc = input("Select: ").strip()
                    if sc == "1":
                        if self.setting.change_name():
                            self.history.add_record(logging_name, "Name Changed")
                    elif sc == "2":
                        if self.setting.change_pasword():
                            self.history.add_record(logging_name, "PIN Changed")
                    elif sc == "3":
                        if self.setting.singup_change():
                            self.history.add_record(logging_name, "Signup Info Updated")
                    elif sc == "4":
                        sure = input("Delete account permanently? (yes/no): ").strip().lower()
                        if sure == "yes":
                            if self.setting.freeze_account():
                                self.history.add_record(logging_name, "Account Deleted")
                                break

                elif choice == "7":
                    self.history.show_history(logging_name)
                elif choice=="8":
                    add_salary=self.transaction.connect_salary()
                    if add_salary=="wrong PIN":
                        self.security.locked_account(logging_name)
                        print("wrong PIN attempt added")
                elif choice=="9":
                    write_comp=self.helpline.write_comlaint()
                    if write_comp:
                        print("Deleverd successful your complaint 🎉")
                    else:
                        print("Not deleverd please check the error")
                elif choice == "10":
                    print(f"\nThank you, {logging_name}! Logged out successfully.")
                    break

                else:
                    print("Invalid choice!")
            except Exception as e:
                print(f"Error: {e}")