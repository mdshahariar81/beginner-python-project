# VIP Enter Checker
vip_members = ["shahariar", "abir", "sujoy", "sabbir", "rari", "tanvir"]
name = input("Enter Your Name: ").lower()
age = int(input("Enter your age: "))
if age >= 18 and name in vip_members:
    print("Welcome VIP Member")
elif age >= 18:
    print("Entry Allowed.")
else:
    print("Entry Denied. You are not a VIP member and you are underage.")