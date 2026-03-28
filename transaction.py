# transaction.py
# Transaction handling - Deposit, Withdraw, Transfer, Toll Tax, PIN setup

import json

class Transaction:
    def __init__(self):
        self.__balance = 0
        self.balancedata = {}

    def verify_user(self):
        print("\n" + "=" * 55)
        print("              ACCOUNT VERIFICATION")
        print("=" * 55)
        print("Please verify your account details to continue.\n")

        name = input("Enter your name: ").strip()
        bank_no = input("Enter your Bank No: ").strip()
        account_type = input("Enter your Account Type: ").strip()

        try:
            with open("Autofill_Accounts_data.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if (name == data.get("Name") and 
                            bank_no == str(data.get("Bank No")) and 
                            account_type == data.get("Account Type")):
                            print("✅ Verification successful!")
                            return name
        except FileNotFoundError:
            print("❌ Account data file not found. Please setup your bank account first.")
            return False
        except Exception as e:
            print(f"Error during verification: {e}")
            return False

        print("❌ Verification failed. Please check your details.")
        return False

    def is_pinaccept(self):
        print("\n" + "=" * 55)
        print("              PIN CREATION")
        print("=" * 55)
        print("Create a 4-digit PIN for your account.")
        print("⚠️  Do not share this PIN with anyone.\n")

        self.userpin = input("Enter your 4-digit PIN: ").strip()

        if len(self.userpin) == 4 and self.userpin.isdigit():
            print("✅ Your PIN has been created successfully.")
            print("Important: Keep this PIN safe and private.")
            return True
        else:
            print("❌ Invalid PIN. It must be exactly 4 digits (0-9 only).")
            return False

    def setup_bankaccount(self, verifed_name):
        print("\n" + "=" * 55)
        print("           BANK ACCOUNT SETUP")
        print("=" * 55)

        try:
            with open("Autofill_Accounts_data.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if data.get("Name") == verifed_name:
                            Card_holder = data.get("Name")
                            pincode = self.userpin
                            bank_no = data.get("Bank No")
                            balance = self.__balance
                            break
                else:
                    print("❌ Your account data not found.")
                    return False

            self.balancedata = {
                "Account Holder": Card_holder,
                "PIN": pincode,
                "Bank No": bank_no,
                "Balance": balance
            }

            with open("Balance.json", "a", encoding='utf-8') as file:
                file.write(json.dumps(self.balancedata))
                file.write("\n")

            print("✅ Bank account setup completed successfully!")
            print("You can now perform all banking operations.")
            return True

        except FileNotFoundError:
            print("❌ Account data not found. Please complete account creation first.")
            return False
        except Exception as e:
            print(f"❌ Error during account setup: {e}")
            return False

    def deposit(self):
        print("\n" + "=" * 55)
        print("                   DEPOSIT MONEY")
        print("=" * 55)

        try:
            enter_pin = input("Enter your PIN to proceed: ").strip()
            status_flag = False
            data_save = []
            enter_name=input("Enter your name")
            with open("Balance.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if enter_pin == data.get("PIN") and data.get("Account Holder")==enter_name:
                            print("✅ PIN verified.")
                            status_flag = True
                            enter_amount = int(input("Enter amount to deposit: "))
                            data["Balance"] += enter_amount
                            print(f"✅ Deposit successful! New Balance: {data['Balance']}")
                        data_save.append(data)

            if not status_flag:
                print("❌ Wrong PIN entered.")
                return "wrong PIN"

            # Save updated data
            with open("Balance.json", "w", encoding='utf-8') as file:
                for user in data_save:
                    file.write(json.dumps(user))
                    file.write("\n")
            return True

        except FileNotFoundError:
            print("❌ Balance file not found. Please setup your bank account first.")
            return False
        except ValueError:
            print("❌ Please enter a valid amount (numbers only).")
            return False
        except Exception as e:
            print(f"❌ Error during deposit: {e}")
            return False

    def withdraw(self):
        print("\n" + "=" * 55)
        print("                  WITHDRAW MONEY")
        print("=" * 55)

        try:
            enter_pin = input("Enter your PIN: ").strip()
            enter_name=input("Enter your name here: ")
            status_flag = False
            data_save = []

            with open("Balance.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if enter_pin == data.get("PIN") and data.get("Account Holder")==enter_name:
                            print("✅ PIN verified.")
                            status_flag = True
                            enter_amount = int(input("Enter amount to withdraw: "))
                            if enter_amount > data["Balance"]:
                                print(f"❌ Insufficient balance! Current Balance: {data['Balance']}")
                            else:
                                data["Balance"] -= enter_amount
                                print(f"✅ Withdrawal successful! Remaining Balance: {data['Balance']}")
                        data_save.append(data)

            if not status_flag:
                print("❌ Wrong PIN entered.")
                return "wrong PIN"

            with open("Balance.json", "w", encoding='utf-8') as file:
                for user in data_save:
                    file.write(json.dumps(user))
                    file.write("\n")
            return True

        except FileNotFoundError:
            print("❌ Balance file not found.")
            return False
        except ValueError:
            print("❌ Please enter a valid amount.")
            return False
        except Exception as e:
            print(f"❌ Error during withdrawal: {e}")
            return False

    def toll_tax(self):
        print("\n" + "=" * 55)
        print("                 PAY TOLL FEE")
        print("=" * 55)
        print("Toll fee amount: 160 PKR\n")

        try:
            user_pin = input("Enter your PIN to confirm payment: ").strip()
            enter_name=input("Enter your name here: ")
            status_flag = False
            save_data = []

            with open("Balance.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if user_pin == data.get("PIN") and data.get("Account Holder")==enter_name:
                            status_flag = True
                            if data["Balance"]<160:
                                print("insufficent amount to pay toll fee")
                                return False
                            else:
                                data["Balance"]-=160
                                print(f"{160} PKR is deducted from account and added to the motereway toll fee")
                        save_data.append(data)

            if not status_flag:
                print("❌ Wrong PIN entered.")
                return "wrong PIN"

            with open("Balance.json", "w", encoding='utf-8') as file:
                for user in save_data:
                    file.write(json.dumps(user))
                    file.write("\n")
            return True

        except FileNotFoundError:
            print("❌ Balance file not found.")
            return False
        except Exception as e:
            print(f"❌ Error during toll payment: {e}")
            return False

    def transfor_money(self):
        print("\n" + "=" * 55)
        print("                 TRANSFER MONEY")
        print("=" * 55)
        print("Please enter correct details for transfer.\n")

        try:
            pin = input("Enter your PIN: ").strip()
            reciver = input("Enter receiver's full name: ").strip()
            amount = int(input("Enter amount to transfer: "))

            save_funddata = []
            sender_found = False
            reciver_found = False
            sender_name = ""

            with open("Balance.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if pin == data.get("PIN"):
                            sender_found = True
                            sender_name = data["Account Holder"]
                            if data["Balance"] >= amount:
                                data["Balance"] -= amount
                            else:
                                print("❌ Insufficient balance to complete transfer.")
                                return False
                        if data.get("Account Holder") == reciver:
                            data["Balance"] += amount
                            reciver_found = True
                        save_funddata.append(data)

            if not sender_found:
                print("❌ Wrong PIN entered.")
                return "wrong PIN"

            if not reciver_found:
                print("❌ Receiver not found in our system.")
                return False

            if sender_found and reciver_found:
                with open("Balance.json", "w", encoding='utf-8') as file:
                    for user in save_funddata:
                        file.write(json.dumps(user))
                        file.write("\n")
                print(f"✅ Transfer of {amount} successful from {sender_name} to {reciver}!")
                return True

        except FileNotFoundError:
            print("❌ Balance file not found.")
            return False
        except ValueError:
            print("❌ Please enter a valid amount.")
            return False
        except Exception as e:
            print(f"❌ Error during transfer: {e}")
            return False
    def connect_salary(self):
        try:
            salary_save=[]
            status_flag=False
            enter_pin=input("Enter your PIN here: ")
            enter_name=input("Enter your name here: ")
            print("\n" + "=" * 55)
            print("                 SALARY RECIVING")
            print("=" * 55)
            print("For salary our advace option is comming soon.\n")
            with open("Balance.json","r",encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data=json.loads(line)
                        if enter_pin == data.get("PIN") and data.get("Account Holder")==enter_name:
                            status_flag=True
                            salary=int(input("Enter your salary to  get directly: "))
                            data["Balance"]+=salary
                        salary_save.append(data)
            if not status_flag:
                print("Your PIN is wrong")
                return "wrong PIN"
            with open("Balance.json","w",encoding='utf-8') as file:
                for user in salary_save:
                    file.write(json.dumps(user))
                    file.write("\n")
            print(f"Your salary is recived through your account {enter_name} Amount : {salary}")
            return True
        except FileNotFoundError:
            print("Your data is not found")
            return False
        except Exception as e:
            print(f"An error is found in the salary reciving {e}")
            return False

