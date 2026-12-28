#Exercise 3 – Digital Safety Checker

password = input("Enter a password to check: ")

if len(password) >= 8 and any(c.isupper() for c in password) and any(c.islower() for c in password) and any(c.isdigit() for c in password) and any(not c.isalnum() for c in password):
    print("Password meets the basic requirements")
else:
    print("Password does not meet the requirements")