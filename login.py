# Login page of project

print("Welcome to the login page")

username = input("Enter your usrename: ")
password = input("Enter your password: ")

#check if the username and password are correct 
if username == "admin" and password == "password":
    print("Login successfull")
else:
    print("Login failed. PLease try again.")