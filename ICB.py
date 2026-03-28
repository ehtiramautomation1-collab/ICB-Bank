# main.py
# Main Engine / Entry Point of the ICB Banking System

from Bankinfo import Useraccountsetup
from login import Bank_setup, Bank_registor
from account_setup import Bank_account
from dashboard import Dashboard

class ICB:
    def __init__(self):
        self.user_accounts = Useraccountsetup()
        self.bank_setup = Bank_setup()
        self.bank_registor = Bank_registor()
        self.dashboard = Dashboard()
        self.account_setup = Bank_account()
     
    def main(self):
        while True:
            try:
                print("\n" + "═" * 60)
                print(" " * 20 + "WELCOME TO ICB BANK")
                print(" " * 18 + "Your Trusted Banking Partner")
                print("═" * 60)
                print("\n[1] --> Create New Account")
                print("[2] --> Login to Existing Account")
                print("[3] --> Exit")
                print("─" * 60)

                choice = input("Enter your choice (1-3): ").strip()

                if choice == "1":
                    print("\n" + "─" * 60)
                    print("               ACCOUNT REGISTRATION")
                    print("─" * 60)
                    print("Step 1: Create your basic account\n")

                    create_account = self.user_accounts.sign_up()
                    if create_account:
                        verify_email=self.user_accounts.verify_email()
                        if verify_email:
                            verify_password = self.user_accounts.verify_password()
                            if verify_password:
                                self.user_accounts.save_singup_info()

                                print("\nStep 2: Bank Registration")
                                self.bank_registor.registration()
                                saving_data = self.bank_registor.saving_data()

                                if saving_data:
                                    print("\nStep 3: Account Type Selection")
                                    account_verification = self.account_setup.account_varification()
                                    if account_verification:
                                        user_verification = self.account_setup.user_varification()
                                        if user_verification:
                                            self.account_setup.account_creation(user_verification)
                                            print("\n🎉 Registration Completed Successfully!")
                                            print("You can now login with your credentials.")
                                        else:
                                            print("❌ Access denied. Please check your information.")
                                    else:
                                        print("❌ Access denied. Please check your information.")
                                else:
                                    print("❌ Data could not be saved.")
                            else:
                                print("❌ Password verification failed.")
                        else:
                            print("❌ Registration failed.")

                elif choice == "2":
                    print("\n" + "─" * 60)
                    print("                     LOGIN")
                    print("─" * 60)

                    login = self.bank_setup.login()
                    if login:
                        print("\n✅ Login successful! Opening your dashboard...")
                        self.dashboard.run(login)
                    else:
                        print("❌ Login failed. Please try again.")

                elif choice == "3":
                    print("\n" + "═" * 60)
                    print("Thank you for using ICB Bank!")
                    print("We hope to serve you again soon.")
                    print("═" * 60)
                    break

                else:
                    print("❌ Invalid choice! Please enter 1, 2, or 3.")

            except Exception as e:
                print(f"❌ An unexpected error occurred: {e}")
                print("Please try again.")

# ====================== START THE APPLICATION ======================
if __name__ == "__main__":
    print("Starting ICB Banking System...\n")
    main_app = ICB()
    main_app.main()