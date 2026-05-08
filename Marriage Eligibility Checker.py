# Marriage Eligibility Checker
username = input("Enter your username: ")
age = int(input("Enter your age: "))
gender = input("Enter your gender (M/F): ")
if age >= 18:
    if gender == "M":
        print(f"{username}, your are eligible for marriage.")
    elif gender == "F":
        print(f"{username}, your are eligible for marriage.")
    else:
        print("Invalid gender input.")
else:
    print(f"{username}, your are not eligible for marriage.")