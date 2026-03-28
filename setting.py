# setting.py
# Settings module - Change Name, Password, Signup Data, Freeze/Delete Account

import json

class Setting:
    def __init__(self):
        self.settingdata = {}

    def verify_user(self):
        print("\n" + "=" * 55)
        print("              SETTINGS VERIFICATION")
        print("=" * 55)

        name = input("Enter your name: ").strip()

        try:
            with open("Balance.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if name == data.get("Account Holder"):
                            print("✅ Verification successful.")
                            return name
        except FileNotFoundError:
            print("❌ Balance file not found. Please setup your bank account first.")
            return False
        except Exception as e:
            print(f"Error: {e}")
            return False

        print("❌ You are not verified. Please check your name or setup your account.")
        return False

    def setup_setting(self, verifed_name):
        print("\n" + "=" * 55)
        print("              INITIALIZING SETTINGS")
        print("=" * 55)
        try:
            with open("Settingdata.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if data.get("Name") == verifed_name:
                            print("✅ Settings already configured.")
                            return True
        except FileNotFoundError:
            pass  # File doesn't exist yet, we'll create it below
        except Exception:
            pass

        # Create new settings entry
        name = verifed_name
        name_change = 0
        PIN_change = 0

        self.settingdata = {
            "Name": name,
            "Name_change_limit": name_change,
            "Password_change_limit": PIN_change
        }

        with open("Settingdata.json", "a", encoding='utf-8') as file:
            file.write(json.dumps(self.settingdata))
            file.write("\n")

        print("✅ Settings initialized successfully.")
        return True

    def change_name(self):
        print("\n" + "=" * 55)
        print("                 CHANGE NAME")
        print("=" * 55)
        print("Note: You can change your name up to 3 times only.\n")

        try:
            enter_name = input("Enter your current (old) name: ").strip()
            new_name = None
            status_flag = False
            save_data = []

            with open("Settingdata.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if enter_name == data.get("Name"):
                            if data["Name_change_limit"] < 3:
                                new_name = input("Enter your new name: ").strip()
                                data["Name"] = new_name
                                data["Name_change_limit"] += 1
                                status_flag = True
                                print("✅ Name updated in settings.")
                            else:
                                print("❌ You have reached the maximum limit (3) for name changes.")
                        save_data.append(data)

            if not status_flag:
                print("❌ Name not found or limit reached.")
                return False

            # Update Settingdata.json
            with open("Settingdata.json", "w", encoding='utf-8') as file:
                for user in save_data:
                    file.write(json.dumps(user))
                    file.write("\n")

            # Update all other files with new name
            self._update_name_in_all_files(enter_name, new_name)
            print("✅ Your name has been successfully updated across all records.")
            return True

        except Exception as e:
            print(f"❌ Error while changing name: {e}")
            return False

    def _update_name_in_all_files(self, old_name, new_name):
        """Helper method to update name in all JSON files"""
        files_to_update = ["Balance.json", "bankdata.json", "Autofill_Accounts_data.json", "Security.json"]

        for filename in files_to_update:
            try:
                data_list = []
                with open(filename, "r", encoding='utf-8') as file:
                    for line in file:
                        if line.strip():
                            data = json.loads(line)
                            if filename == "Balance.json" and data.get("Account Holder") == old_name:
                                data["Account Holder"] = new_name
                            elif data.get("Name") == old_name:
                                data["Name"] = new_name
                            data_list.append(data)

                with open(filename, "w", encoding='utf-8') as file:
                    for data in data_list:
                        file.write(json.dumps(data))
                        file.write("\n")
            except FileNotFoundError:
                continue  # Skip if file doesn't exist yet
            except Exception:
                continue

    def change_pasword(self):
        print("\n" + "=" * 55)
        print("               CHANGE PIN")
        print("=" * 55)
        print("Note: You can change your PIN up to 3 times only.\n")

        try:
            name = input("Enter your name: ").strip()
            old_pin = input("Enter your current PIN: ").strip()
            status_flag = False
            data_save = []
            balance_save = []

            with open("Settingdata.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if data.get("Name") == name:
                            new_pin = input("Enter new 4-digit PIN: ").strip()
                            if len(new_pin) == 4 and new_pin.isdigit():
                                if data["Password_change_limit"] < 3:
                                    data["Password_change_limit"] += 1
                                    status_flag = True
                                    print("✅ PIN updated in settings.")
                                else:
                                    print("❌ You have reached the maximum limit for PIN changes.")
                            else:
                                print("❌ PIN must be exactly 4 digits.")
                        data_save.append(data)

            if not status_flag:
                return False

            # Update Settingdata.json
            with open("Settingdata.json", "w", encoding='utf-8') as file:
                for user in data_save:
                    file.write(json.dumps(user))
                    file.write("\n")

            # Update PIN in Balance.json
            with open("Balance.json", "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if data.get("PIN") == old_pin:
                            data["PIN"] = new_pin
                            status_flag = True
                        balance_save.append(data)

            if status_flag:
                with open("Balance.json", "w", encoding='utf-8') as file:
                    for user in balance_save:
                        file.write(json.dumps(user))
                        file.write("\n")
                print("✅ Your PIN has been changed successfully.")
                return True
            else:
                print("❌ Old PIN does not match.")
                return False

        except Exception as e:
            print(f"❌ Error while changing PIN: {e}")
            return False

    def singup_change(self):
        print("\n" + "=" * 55)
        print("           CHANGE SIGNUP INFORMATION")
        print("=" * 55)

        try:
            choice = input("What would you like to change?\n"
                           "[1] Name\n"
                           "[2] Password\n"
                           "[3] Email\n"
                           "Enter your choice (1-3): ").strip()

            signup_save = []
            status_flag = False

            if choice == "1":
                older_name = input("Enter your current name: ").strip()
                with open("signupinfo.json", "r", encoding='utf-8') as file:
                    for line in file:
                        if line.strip():
                            data = json.loads(line)
                            if data.get("Name") == older_name:
                                new_name = input("Enter new name: ").strip()
                                data["Name"] = new_name
                                status_flag = True
                                print("✅ Name updated in signup record.")
                            signup_save.append(data)

            elif choice == "2":
                older_password = input("Enter your current password: ").strip()
                with open("signupinfo.json", "r", encoding='utf-8') as file:
                    for line in file:
                        if line.strip():
                            data = json.loads(line)
                            if data.get("Password") == older_password:
                                new_password = input("Enter new password: ").strip()
                                if len(new_password) >= 8:
                                    special_chars = ["@", "$", "!"]
                                    if any(ch in special_chars for ch in new_password):
                                        data["Password"] = new_password
                                        status_flag = True
                                        print("✅ Password updated successfully.")
                                    else:
                                        print("❌ Password must contain at least one of @, !, $")
                                else:
                                    print("❌ Password must be at least 8 characters.")
                            signup_save.append(data)

            elif choice == "3":
                older_email = input("Enter your current email: ").strip()
                with open("signupinfo.json", "r", encoding='utf-8') as file:
                    for line in file:
                        if line.strip():
                            data = json.loads(line)
                            if data.get("Email") == older_email:
                                new_email = input("Enter new email: ").strip()
                                data["Email"] = new_email
                                status_flag = True
                                print("✅ Email updated successfully.")
                            signup_save.append(data)

            if status_flag:
                with open("signupinfo.json", "w", encoding='utf-8') as file:
                    for user in signup_save:
                        file.write(json.dumps(user))
                        file.write("\n")
                return True
            else:
                print("❌ Update failed. Please check your input.")
                return False

        except Exception as e:
            print(f"❌ Error while updating signup data: {e}")
            return False

    def freeze_account(self):
        print("\n" + "=" * 60)
        print("               DELETE ACCOUNT")
        print("=" * 60)
        print("⚠️  WARNING: This action is PERMANENT.")
        print("You will lose access to all transactions, balance, and history.\n")

        sure = input("Are you sure you want to permanently delete your account? [yes/no]: ").strip().lower()

        if sure != "yes":
            print("❌ Account deletion cancelled.")
            return False

        name = input("\nEnter your name to confirm deletion: ").strip()
        status_flag = False

        # Delete from Balance.json
        self._delete_from_file("Balance.json", "Account Holder", name)
        # Delete from bankdata.json
        self._delete_from_file("bankdata.json", "Name", name)
        # Delete from Autofill_Accounts_data.json
        self._delete_from_file("Autofill_Accounts_data.json", "Name", name)
        #delete from the security json data
        self._delete_from_file("Security.json","Name",name)
        #delete from setting
        self._delete_from_file("Settingdata.json","Name",name)
        #delete from signup
        self._delete_from_file("signupinfo.json","Name",name)

        print(f"✅ Account for {name} has been permanently deleted.")
        return True

    def _delete_from_file(self, filename, key_field, name):
        try:
            data_list = []
            with open(filename, "r", encoding='utf-8') as file:
                for line in file:
                    if line.strip():
                        data = json.loads(line)
                        if data.get(key_field) != name:
                            data_list.append(data)
                        else:
                            print(f"Removing record from {filename}...")

            with open(filename, "w", encoding='utf-8') as file:
                for data in data_list:
                    file.write(json.dumps(data))
                    file.write("\n")
        except FileNotFoundError:
            pass  # File may not exist
        except Exception:
            pass