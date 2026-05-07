# ATM PIN Checker
name = (input("Enter your name: "))
pin = input("Enter your pin number: ") .strip() .lower()
if name == "shahariar" and pin == "370275":
    print("Login Successful")

else:
    print("Wrong Name or PIN Number")