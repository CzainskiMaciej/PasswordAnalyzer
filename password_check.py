def check_password(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(not c.isalnum() for c in password):
        score += 1
    return score


common_passwords = ["123456", "password", "qwerty", "admin", "letmein"]


while True:
    password = input("Wpisz hasło (lub 'q' aby wyjść): ")

    if password == "q":
        break

    if password.lower() in common_passwords:
        print("To jest bardzo popularne hasło! 0/5")
        print("-" * 20)
        continue

    result = check_password(password)
    print(f"Siła hasła: {result}/5")

    if result <= 2:
        print("Słabe hasło")
    elif result == 3:
        print("Średnie hasło")
    else:
        print("Mocne hasło")

    print("-" * 20)

