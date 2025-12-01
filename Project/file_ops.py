def create_file():
    try:
        file_name = input("Enter the name of the file to create (e.g., test.txt): ")
        with open(file_name, "w") as file:
            pass 
        print(f"File '{file_name}' created successfully!")
        print("===================================")
    except IOError as e:
        print(f"Error creating file: {e}")

def write_to_file():
    try:
        file_name = input("Enter the file name to write to: ")
        content = input("Enter the content to write: ")        
        with open(file_name, "w") as file:
            file.write(content + "\n")
            
        print("Content written successfully (Previous content overwritten)!")
        print("===================================")
    except IOError as e:
        print(f"Error writing to file: {e}")

def read_file():
    try:
        file_name = input("Enter the file name to read: ")
        with open(file_name, "r") as file:
            content = file.read()
            
        print("\n--- File Content ---")
        print(content)
        print("===================================")
    except FileNotFoundError:
        print("Error: That file does not exist!")
    except IOError as e:
        print(f"Error reading file: {e}")

def append_to_file():
    try:
        file_name = input("Enter the file name to append to: ")
        content = input("Enter the content to append: ")
        with open(file_name, "a") as file:
            file.write(content + "\n")
            
        print("Content appended successfully!")
        print("===================================")
    except FileNotFoundError:
        print("Error: That file does not exist! Create it first.")
    except IOError as e:
        print(f"Error appending to file: {e}")
