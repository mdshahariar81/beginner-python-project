# Smart admin/owner finder

name = (input("Enter your name: "))
idnum = (input("Enter your id: "))
if name == "admin" and idnum == "0000":
    print("Access Granted")
else:
    print("Access Denied, You are fake")
