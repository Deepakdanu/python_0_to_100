email = input("Enter an email: ").strip()

if "@" in email:
    local, domain = email.split("@", 1)
    if local and "." in domain and not domain.startswith(".") and not domain.endswith("."):
        print("valid")
    else:
        print("Not valid")
else:
    print("Not valid")
