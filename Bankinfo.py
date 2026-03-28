# account_setup.py
# THIS IS THE FIRST FILE for sign up
import json

class Useraccountsetup:
    def __init__(self):
        self.userinfo = {}

    def sign_up(self):
        print("\n" + "=" * 55)
        print("               REGISTRATION PHASE")
        print("=" * 55)
        print("Please create your basic account information.\n")

        try:
            self.name = input("Enter your full name: ").strip()
            print("Your mail must have these three mail provider [@email.com, @gmail.com,@yahoomail.com]")
            self.email = input("Enter your email address: ").strip()
            
            print("\n⚠️  Important: Bank data is sensitive.")
            print("Your password must contain at least one special character: @, !, or $")
            print("Password must be at least 8 characters long.\n")
            
            self.password = input("Enter your password: ").strip()
            return True
            
        except Exception as x:
            print(f"An unexpected error occurred: {x}")
            return False
    def verify_email(self):
        email_cantain= ["@email.com","@gmail.com","@yahoomail.com"]
        is_email=(provider in self.email for provider in email_cantain)
        if is_email:
            print("Your email is correct")
            return True
        else:
            print("your email is not correct please add a correct mail provider")
            return False
    def verify_password(self):
        special_chars = ["@", "$", "!"]
        
        if len(self.password) >= 8:
            is_special = any(ch in special_chars for ch in self.password)
            if is_special:
                print("✅ Password is strong and accepted.")
                return True
            else:
                print("❌ Your password is too weak. It must contain at least one of these: @, !, $")
                return False
        else:
            print("❌ Your password is too short. Minimum length is 8 characters.")
            return False
    def save_singup_info(self):
        self.userinfo = {
            "Name": self.name,
            "Email": self.email,
            "Password": self.password
        }
        
        with open("signupinfo.json", "a", encoding='utf-8') as file:
            file.write(json.dumps(self.userinfo))
            file.write("\n")
        
        print("✅ Your signup information has been saved successfully.")
        return True