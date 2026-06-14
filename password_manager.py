import random
import string   

password = {}

try:
    with open ("passwords.txt", "r") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            password[website] = pwd
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_-+="
    password = "".join(random.choice(chars) for _ in range(8))
    return password
while True:
    print("\n -----PERSONAL PASSWORD MANAGER-----")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Generate Password") 
    print("4. Delete Password")
    print("5. Update Password")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        site = input("enter website: ")
        pwd = input("enter password: ")

        password[site] = pwd

        with open("passwords.txt", "a") as file:
            file.write(f"{site}: {pwd}\n")
        print("Saved!")


    elif choice == "2":
         if not password:
             print("No data")
         else:
             for site, pwd in password.items():
                 print(site, ":", pwd)

    elif choice == "3":
        print("Generated Password", generate_password())

    elif choice == "4":
        site = input("Enter website to delete: ")
        if site in password:
            del password[site]
            # Rewrite the file
            with open("passwords.txt", "w") as file:
                for s, p in password.items():
                    file.write(f"{s}: {p}\n")
            print("Deleted!")
        else:
            print("Website not found.")

    elif choice == "5":
        site = input("Enter website to update: ")
        if site in password:
            new_pwd = input("Enter new password: ")
            password[site] = new_pwd
            # Rewrite the file
            with open("passwords.txt", "w") as file:
                for s, p in password.items():
                    file.write(f"{s}: {p}\n")
            print("Updated!")
        else:
            print("Website not found.")

    elif choice == "6":
        print("ok bye..")
        break

    else:
        print("invalid input")
