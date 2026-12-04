correct_pin = "1234"
attempts_left = 3

while attempts_left > 0:
    entered_pin = input("Enter ATM PIN: ")

    if entered_pin == correct_pin:
        print("Login Successful")
        break
    else:
        attempts_left -= 1
        print("Incorrect PIN")
        if attempts_left > 0:
            print(f"Attempts left: {attempts_left}")
else:
    print("Account Temporarily Locked")
