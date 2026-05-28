print("Welcome to your Login page.")
name = input("Enter you username(Should be more than 5chrs); ")
password = input("Enter your password(Should be 4 chars); ")
chrname = int(len(name))
chrpass = int(len(password))
if chrname >= 5 and chrpass == 4:
    print("Login is succesful")
else:
    if chrname < 5:
        print("The username is shorter than required Len.")
    elif chrpass != 4:
        print("The Password entered has incorrect sysntax")
    else:
        print("Both The username and Password are incorrect.")