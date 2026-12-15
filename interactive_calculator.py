"""
Interactive Calculator and Average
Calculate arithmetic expressions and the average of user-entered values.
"""
# user picks which function calculation or average they want to run loop until quit is entered
def main():
#User enters 2 num and operation to perform
    def perform_calculation():
        while True:
            try:
                # getting user input
                num1 = float(input("Please enter first number? "))
                num2 = float(input("Please enter second number? "))
                oper = input("Please enter operator (+, -, *, /): ")

                # error check for correct entry of numbers and operation
                if oper not in ("+","-","*","/"):
                    raise ValueError("INVALID OPERATOR: Please select (+, -, *, /): ")
                break
            except ValueError:
                print("INPUT INVALID: Please try again")

        #depending on the operator entered determine how to calculate the two numbers
        if oper == "+":
            result = num1 + num2
        elif oper == "-":
            result = num1 - num2
        elif oper == "*":
            result = num1 * num2
        elif oper == "/":
            if num2 == 0:
                return "Can't divide by zero" #error checking for 0 in denominator
            result = num1 / num2
        #creating specific format to be returned when printed
        return f"{num1} {oper} {num2} = {result}"

    #user enters number of values they want to enter and then calculate total and average
    def calculate_avg():
        #user input
        while True:
            try:
                num_inputs = int(input("Please input how many numbers you want to enter: "))
                if num_inputs <= 0:
                    raise ValueError
                break
            except ValueError:
                print("Please enter a positive whole number.")
        total = 0

        #Loop until the user has entered all the values
        for i in range(num_inputs):
            while True:
                try:
                    #creates message and which number in the loop you are entering
                    num = float(input(f"Enter number {i +1}: "))
                    break
                #error checking for numeric values
                except ValueError:
                    print("INVALID INPUT: Please input numeric value")
            #creating total for average calculation and printing
            total +=num
        #calculating average w/ error checking message
        if num_inputs > 0:
            average = total / num_inputs
            print(f"Total: {total}")
            print(f"Average: {average}")
        else:
            print("No numbers were entered")



    while True:
            #user input
        choice = input("Enter operation you would like to perform: calculation, average or quit: ")

            #determine which function to call and error checking
        if choice.lower() == "calculation":
            print(perform_calculation())
        elif choice.lower() == "average":
            calculate_avg()
        elif choice.lower() =="quit":
            break
        else:
            print("INVALID INPUT - Please enter calculation, average or quit")
if __name__ == "__main__":
    main()
