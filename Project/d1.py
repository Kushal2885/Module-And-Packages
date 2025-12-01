import time
from datetime import datetime

def get_current_datetime():
    now = datetime.now()
    print(f"Current Date and Time: {now.strftime('%d-%m-%Y %H:%M:%S')}")
    return now

def calculate_time_difference():
    try:
        now = datetime.now()
        past_input = input("Enter past date and time (DD/MM/YYYY HH:MM:SS): ")
        
        past_datetime = datetime.strptime(past_input, "%d/%m/%Y %H:%M:%S")
        diff = now - past_datetime
        print(f"Time Difference: {diff}")
        print(f"(That is roughly {diff.days} days ago)")
        
    except ValueError:
        print("Invalid format! Please use DD/MM/YYYY HH:MM:SS (e.g., 25/12/2023 18:30:00)")

def format_datetime():
    try:
        dt_input = input("Enter date and time to format (DD/MM/YYYY HH:MM:SS): ")
        dt_obj = datetime.strptime(dt_input, "%d/%m/%Y %H:%M:%S")
    
        print(dt_obj.strftime('%d/%m/%Y %H:%M:%S'))
        
    except ValueError:
        print("Invalid format! Please use DD/MM/YYYY HH:MM:SS")

def countdown_timer():
    try:
        countdown_time = int(input("Enter countdown time in seconds: "))
        
        for i in range(countdown_time, 0, -1):
            print(f"Countdown: {i} seconds remaining") 
            time.sleep(1)
            
        print("\nCountdown finished!")
    except ValueError:
        print("Please enter a valid integer for seconds.")
