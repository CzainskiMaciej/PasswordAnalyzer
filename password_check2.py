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


password = input("Wpisz hasło: ")
result = check_password(password)
print(f"Siła hasła: {result}/5")
if result <= 2:
    print("Słabe hasło")
elif result == 3:
    print("Średnie hasło")
else:
    print("Mocne hasło")
