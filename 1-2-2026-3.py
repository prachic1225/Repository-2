import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register():
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open("users.txt", "a") as f:
        f.write(username + "," + hash_password(password) + "\n")

    print("✅ Registration successful!")

def login():
    username = input("Enter username: ")
    password = hash_password(input("Enter password: "))

    try:
        with open("users.txt", "r") as f:
            for line in f:
                u, p = line.strip().split(",")
                if u == username and p == password:
                    print("🎉 Login successful!")
                    return
        print("❌ Invalid credentials")
    except FileNotFoundError:
        print("❌ No users registered yet")

while True:
    print("\n1. Register\n2. Login\n3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        break
