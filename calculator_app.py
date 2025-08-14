# IMPORTING ASCII ART TO DISPLAY CALCULATOR UI HEADER
from calculator_art import art

# DEFINING THE MAIN FUNCTION TO WRAP THE WHOLE PROGRAM LOGIC
def main():
    # DISPLAY ASCII ART
    print(art)

    # MATH OPERATION FUNCTIONS
    def add(n1, n2):
        return n1 + n2

    def subtract(n1, n2):
        return n1 - n2

    def multiply(n1, n2):
        return n1 * n2

    def divide(n1, n2):
        # CHECK IF USER IS TRYING TO DIVIDE BY ZERO
        if n2 == 0:
            return "Error: Cannot divide by zero!"
        return n1 / n2

    # DICTIONARY LINKING OPERATOR SYMBOLS TO FUNCTIONS
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }

    # FUNCTION TO GET VALID NUMERIC INPUT FROM USER
    def get_number(prompt):
        while True:
            try:
                # STRIP SPACES AND CONVERT TO FLOAT
                return float(input(prompt).strip()) 
            except ValueError:
                # IF NOT A VALID NUMBER, PROMPT AGAIN
                print("Not valid input. Please enter a number.")

    # GET FIRST NUMBER
    n1 = get_number("Enter your first number: ")
    # GET SECOND NUMBER
    n2 = get_number("Enter your second number: ")

    # FUNCTION TO GET OPERATOR AND PERFORM CALCULATION
    def calculation(n1,n2):
        while True:
            # GET OPERATOR FROM USER AND STRIP SPACES
            operator = input("Please select what you want to do: \n + \n - \n * \n / \n").strip()
            # CHECK OPERATOR AND RETURN RESULT USING FUNCTION FROM DICTIONARY
            if operator == "+":
                return operations["+"](n1,n2)
            elif operator == "-":
                return operations["-"](n1,n2)
            elif operator == "*":
                return operations["*"](n1,n2)
            elif operator == "/":
                return operations["/"](n1,n2)
            else:
                # INVALID OPERATOR, ASK AGAIN
                print("Please select the right operation: \n + \n - \n * \n /")

    # PERFORM INITIAL CALCULATION
    result = calculation(n1,n2)

    # LOOP TO CONTINUE CALCULATING BASED ON USER CHOICE
    while True:
        # ASK IF USER WANTS TO CONTINUE
        new_calculaton = input("Do you want to continue calculating? Type Y or N\n").lower().strip()
        # IF NO, SHOW RESULT AND EXIT
        if new_calculaton == "n":
            print(result)
            print("Thank you for using the calculator!")
            break
        # IF YES, USE PREVIOUS RESULT AS FIRST NUMBER AND GET NEW INPUTS
        elif new_calculaton =="y":
            n1 = result
            n2 = get_number("Enter your second number: ")
            result = calculation(n1,n2)
            print(result)

# CALL MAIN FUNCTION TO START PROGRAM
main()