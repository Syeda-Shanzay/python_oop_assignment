class InvalidAgeError(Exception):
    def __init__(self, message="Age must be 18 or older"):
        super().__init__(message)

def check_age(age):
    if age < 18:
        raise InvalidAgeError()
    else:
        print("Age is valid")

# Example usage
if __name__ == "__main__":
    try:
        check_age(16)
    except InvalidAgeError as e:
        print("Error:", e)