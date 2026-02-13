import re
class InvalidCharacter(Exception):
    def __init__(self, message):
        super().__init__(message)

def register(username, password):

    # Username length check
    if len(username) > 8:
        raise InvalidCharacter("Username must not exceed 8 characters.")

    # Username character check (only letters, numbers, underscore)
    if re.search(r"\W", username):
        raise InvalidCharacter("Username can contain only letters, numbers.")

    # Password length check
    if len(password) <= 8:
        raise InvalidCharacter("Password must be less than or equal to 8 characters long!")
    else:
        if re.search(r"[^\w\W\d]", password):
            raise InvalidCharacter("Password must contain alphanumerics and special characters!")
        else:
            print(f"Welcome {username}, feel free to explore!")

try:
    user = input("Enter username: ")
    pwd = input("Enter password: ")
    register(user, pwd)

except InvalidCharacter as e:
    print(f"Login failed: {e}")

else:
    print("Login successful!")