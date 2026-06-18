import os
import csv
import string
import secrets
import logging

# -----------------------------
# Password Generator
# -----------------------------
logging.basicConfig(level=logging.INFO)

def generate_password(length, chars=None):
    if not isinstance(length, int):
        raise TypeError("length must be an int")
    if length < 1 or length > 1024:
        raise ValueError("length must be between 1 and 1024")
    if chars is None:
        chars = string.ascii_letters + string.digits + string.punctuation
    if not chars:
        raise ValueError("character set must not be empty")
    try:
        return ''.join(secrets.choice(chars) for _ in range(length))
    except Exception as e:
        logging.exception("Secure random generation failed")
        raise RuntimeError("Password generation failed") from e


def generate_passwords():
    try:
        count_input = input("Number of passwords: ")
        length_input = input("Characters per password: ")
        count = int(count_input)
        length = int(length_input)
    except ValueError:
        logging.error("Invalid integer input for count/length: %s, %s", locals().get('count_input'), locals().get('length_input'))
        print("Please enter valid integers for number of passwords and length.")
        return

    if count <= 0 or count > 1000:
        print("Please enter a count between 1 and 1000.")
        return
    if length < 4 or length > 128:
        print("Please enter a length between 4 and 128.")
        return

    print("\nGenerated Passwords:")
    try:
        for _ in range(count):
            pwd = generate_password(length)
            print(pwd)
    except RuntimeError:
        print("Unexpected error generating passwords. Try again later.")


# -----------------------------
# Current Working Directory
# -----------------------------
def show_cwd():
    print("Your Current Working Directory:", os.getcwd())


# -----------------------------
# CSV File Handling
# -----------------------------
def csv_handler():
    filename = input("Enter CSV filename: ")

    if os.path.exists(filename):
        print("File exists")
    else:
        print("File does not exist. Creating file")

    if not os.path.exists(filename):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "age", "gender"])

    name = input("Enter name: ")
    age = input("Enter age: ")
    gender = input("Enter gender: ")

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, age, gender])

    print("Information successfully written to the CSV file.")


# -----------------------------
# Main Menu
# -----------------------------
def main():
    print("1. Password Generator")
    print("2. Show Current Directory")
    print("3. CSV Handler")

    choice = input("Select option: ")

    if choice == "1":
        generate_passwords()
    elif choice == "2":
        show_cwd()
    elif choice == "3":
        csv_handler()
    else:
        print("Invalid option")


if __name__ == "__main__":
    main()
