from getpass import getpass


def validate_username():
    while True:
        username = input("Enter a username: ")
        if len(username) < 6:
            print("Your username must have at least 6 characters.")
        elif len(username) > 12:
            print("Your username must have at most 12 characters.")
        elif not username.isalpha():
            print("Your username must contain only letters.")
        else:
            return username


def validate_pin():
    while True:
        pin = getpass("Enter a PIN code: ")
        if not pin.isascii() or not pin.isdecimal():
            print("Your PIN code must contain only digits 0–9.")
        elif not 4 <= len(pin) <= 6:
            print("Your PIN code must contain 4 to 6 digits.")
        elif len(set(pin)) == 1:
            print("Your PIN code must contain at least two different digits.")
        else:
            return pin
