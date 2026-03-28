import json
class Bank_account:
    def __init__(self):
        self.auto_full_accounts_data={}
        self.accounts=["Self Account","Business Account","Current Account","Student Accounts"]
        self.manual_data={}
    def account_varification(self):
        self.choice=input("Enter your account type: ")
        if self.choice in self.accounts:
            print("Your choice is found in our system")
            return True
        else:
            print("Your choice of account creation is not found in the system please try letter")
            return False
    def user_varification(self):
        name=input("Enter your name : ")
        password=input("Enter your password here: ")
        found=False
        #lets varify through the json store data
        with open("signupinfo.json","r",encoding='utf-8') as file :
            for line in file:
                data=json.loads(line)
                if name==data.get("Name") and password==data.get("Password"):
                    found=True
                    break
        if found:
            print ("You are varified with us")
            return name
        else:
            print("Your are not varifed yet please check the signup and the login info")
            return False
    def account_creation(self,verified_name):
        account_checking_status=False
        try:
            account_type=self.choice
            new_choice=input("1-->Autofill with us 2--> New registeration")
            if new_choice=="1":
                    with open("bankdata.json","r",encoding='utf-8') as file:
                        for line in file:
                            data=json.loads(line)
                            if data.get("Name")==verified_name:
                                name=data.get("Name")
                                Bank_no=data.get("Bank No")
                                registration_date=data.get("Issueing Date")
                                break
                    self.auto_fill_accounts_data={
                        "Name":name,
                        "Bank No":Bank_no,
                        "Registration Date":registration_date,
                        "Account Type":self.choice
                    }
                    with open("Autofill_Accounts_data.json","a",encoding='utf-8') as file:
                        file.write(json.dumps(self.auto_fill_accounts_data))
                        file.write("\n")
                    return True
            elif new_choice=="2":
                print("Ok fill your data in accurate form")
                name=input("Enter your name here: ")
                bank_no=int(input("Enter your number: "))
                registration_date=input("Enter your registration data in [%Y/%m/%d]")
                account_type=self.choice
                self.manual_data={
                    "Name":name,
                    "Bank No":bank_no,
                    "Registration Date":registration_date,
                    "Account Type":account_type
                }
                print ("Lets verify your data in the bank info")
                with open ("bankdata.json","r",encoding='utf-8') as file:
                    for line in file:
                        data=json.loads(line)
                        if (self.manual_data["Name"]==data.get("Name")
                            and self.manual_data["Bank No"]==data.get("Bank No")):
                            account_checking_status=True
            if account_checking_status:
                with open("Autofill_Accounts_data.json","a",encoding='utf-8') as file:
                    file.write(json.dumps(self.manual_data))
                    file.write("\n")
                return True
            else:
                print("No data found with you name plase make your self register first")
                return False
                
        except FileNotFoundError:
            print("Your data is not found in the sytem")
            return False
        except Exception as e:
            print(f"We have an error in the system {e}")
            return False
#main engine of the system to check the essenstial system but we can do more with that
