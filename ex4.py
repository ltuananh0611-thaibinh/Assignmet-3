correct_username = "tuananh"
correct_password = "0611"

attempts = 0

while attempts < 5:
    username = input("Username: ")
    password = input("Password: ")

    if username == correct_username and password == correct_password:
        print("Welcome")
        break
    else:
        attempts += 1

if attempts == 5:
    print("Access denied")
