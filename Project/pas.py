import random
import string

def generate_random_number():
    try:
        length = int(input("Enter the length of the random number: "))
        digits = "0123456789"
        result = "".join(random.choice(digits) for _ in range(length))
        
        print(f"Generated Number: {result}")
    except ValueError:
        print("Please enter a valid integer for length.")

def generate_random_list():
    print("Pick a random item from your own list")
    try:
            user_input = input("Enter items separated by commas (e.g. apple,banana,cherry): ")
            items = user_input.split(',')
            items = [item.strip() for item in items if item.strip()]
            
            if items:
                print(f"Randomly Selected: {random.choice(items)}")
            else:
                print("List is empty.")
    except ValueError:
        print("Invalid input.")

def create_random_password():
    try:
        length = int(input("Enter desired password length: "))
        chars = string.ascii_letters + string.digits + string.punctuation
        
        password = "".join(random.choice(chars) for _ in range(length))
        print(f"Generated Password: {password}")
    except ValueError:
        print("Please enter a valid integer.")

def otp_generator():
    try:
        length = int(input("Enter OTP length (usually 4 or 6): "))
        digits = "0123456789"
        
        otp = "".join(random.choice(digits) for _ in range(length))
        print(f"Generated OTP: {otp}")
    except ValueError:
        print("Please enter a valid integer.")
