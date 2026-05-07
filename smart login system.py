# Smart Login system
# 1. User Registration
# 2. User Login

username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "shahariar" or username == "owner" and password == "shahariar0000":
    print("Login successful!")

else: 
    print("invalid username or password. Please try again.")    