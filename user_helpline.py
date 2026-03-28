import json
from datetime import datetime
class Helpline:
    def __init__(self):
        self.helpline_data={}
        self.today=datetime.now().strftime("%Y/%m/%d")
    def write_comlaint(self):
        enter_name=input("Enter your name here: ")
        enter_email=input("Enter your email here: ")
        with open("signupinfo.json","r",encoding='utf-8') as file:
            for line in file:
                data=json.loads(line)
                if enter_name==data.get("Name") and enter_email==data.get("Email"):
                    print("Your account is verifed in the compalint setup")
                    write_responce=input("Write your comlaint here : ")
        self.helpline_data={
            "Name":enter_name,
            "Email":enter_email,
            "Complaint":write_responce,
            "Date":self.today
        }
        with open("Helpline.json","a",encoding='utf-8') as file:
            file.write(json.dumps(self.helpline_data))
            file.write("\n")
        print("Your compalint is send to the bank we will resolve your complain as soon as possible '\n' "
              "The company can't responce to your query now but we will add the system as soon as possible '\n' "
              "in which the company will responce to you individully")
        return True