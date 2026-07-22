def check_age():
    try:
        # Ask user for input
        user_input = input("Enter your age: ")
        
        # Convert input to an integer (raises ValueError if it's not a valid whole number)
        age = int(user_input)
        
        # Check if the age is negative or unrealistically 0
        if age <= 0:
            raise ValueError("Age must be a positive number.")
            
    except ValueError as e:
        # Handle invalid inputs (letters, special characters, decimals, negative numbers)
        print("Invalid input! Please enter a valid positive whole number for age.")
    else:
        # If the input is valid, check if it's even or odd
        print(f"Age entered: {age}")
        if age % 2 == 0:
            print("The age is EVEN.")
        else:
            print("The age is ODD.")

# Run the program
check_age()