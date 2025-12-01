import uuid
import d1
import pas
import cal
import file_ops

if __name__ == "__main__":
    while True:
        print("\n==========================================")
        print("      MULTI-UTILITY TOOLKIT (MAIN MENU)   ")
        print("==========================================")
        print("1. Date and Time Operations (d1)")
        print("2. Math Operations (cal)")
        print("3. Random Data Generator (pas)")
        print("4. Generate Unique Identifier (UUID)") 
        print("5. File Operations (file_ops)")   
        print("6. Explore Modules attributes (dir())")
        print("7. Exit")

        try:
            choice = int(input("\nEnter your choice (1-7): "))
        except ValueError:
            print("Invalid input! Please enter a number between 1 and 7.")
            continue

        if choice == 1:
            while True:
                print("\n--- Date and Time Operations (d1) ---")
                print("1. Get Current Date and Time")
                print("2. Calculate Time Difference")
                print("3. Format Date and Time")
                print("4. Countdown Timer")
                print("5. Back to Main Menu")

                try:
                    d1_choice = int(input("Enter choice (1-5): "))
                except ValueError:
                    print("Please enter a number.")
                    continue

                if d1_choice == 1:
                    d1.get_current_datetime()
                elif d1_choice == 2:
                    d1.calculate_time_difference()
                elif d1_choice == 3:
                    d1.format_datetime()
                elif d1_choice == 4:
                    d1.countdown_timer()
                elif d1_choice == 5:
                    break
                else:
                    print("Invalid choice.")

        elif choice == 2:
            while True:
                print("\n--- Math Operations (cal) ---")
                print("1. Calculate Factorial")
                print("2. Calculate Compound Interest")
                print("3. Calculate Area of Circle")
                print("4. Back to Main Menu")

                try:
                    cal_choice = int(input("Enter choice (1-4): "))
                except ValueError:
                    print("Please enter a number.")
                    continue

                if cal_choice == 1:
                    cal.cal_factorial()
                elif cal_choice == 2:
                    cal.compound_interest()
                elif cal_choice == 3:
                    cal.area_of_circle()
                elif cal_choice == 4:
                    break
                else:
                    print("Invalid choice.")
        elif choice == 3:
            while True:
                print("\n--- Random Data Generator (pas) ---")
                print("1. Generate Random Number")
                print("2. Generate Random List / Pick Item")
                print("3. Create Random Password")
                print("4. Generate Random OTP")
                print("5. Back to Main Menu")
                try:
                    pas_choice = int(input("Enter choice (1-5): "))
                except ValueError:
                    print("Please enter a number.")
                    continue

                if pas_choice == 1:
                    pas.generate_random_number()
                elif pas_choice == 2:
                    pas.generate_random_list()
                elif pas_choice == 3:
                    pas.create_random_password()
                elif pas_choice == 4:
                    pas.otp_generator()
                elif pas_choice == 5:
                    break
                else:
                    print("Invalid choice.")

        elif choice == 4:
            unique_id = uuid.uuid4()
            print(f"\n>>> Generated Unique ID: {unique_id}")

        elif choice == 5:
            while True:
                print("\n--- File Operations (file_ops) ---")
                print("1. Create File")
                print("2. Write to File (Overwrite)")
                print("3. Read File")
                print("4. Append to File")
                print("5. Back to Main Menu")

                try:
                    file_choice = int(input("Enter choice (1-5): "))
                except ValueError:
                    print("Please enter a number.")
                    continue

                if file_choice == 1:
                    file_ops.create_file()
                elif file_choice == 2:
                    file_ops.write_to_file()
                elif file_choice == 3:
                    file_ops.read_file()
                elif file_choice == 4:
                    file_ops.append_to_file()
                elif file_choice == 5:
                    break
                else:
                    print("Invalid choice.")

        elif choice == 6:
            print("\nModule Attributes:")
            print(dir())

        elif choice == 7:
            print("\nExiting Multi-Utility Toolkit. Goodbye!")
            break
            
        else:
            print(">>> Invalid choice. Please try again.")