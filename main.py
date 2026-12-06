from validator import validate_pin, validate_username


def main():
    username = validate_username()
    validate_pin()
    print(f"Username verified: {username}")
    print("PIN code verified.")


if __name__ == "__main__":
    main()
