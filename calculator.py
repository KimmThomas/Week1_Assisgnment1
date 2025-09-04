number_1 = float(input("Enter your first number: "))
number_2 = float(input("Enter your second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    result = number_1 + number_2
    print(f"{number_1} + {number_2} = {result}")
elif operator == "-":
    result = number_1 - number_2
    print(f"{number_1} - {number_2} = {result}")
elif operator == "*":
    result = number_1 * number_2
    print(f"{number_1} * {number_2} = {result}")
elif operator == "/":
    if number_2 != 0:
        result = number_1 / number_2
        print(f"{number_1} / {number_2} = {result}")
    else:
        print("Error: Division by 0 is ot allowed")
else:
    print("Invalid operator, please use one of +, -, *, /")
# This is a simple calculator program that takes two numbers and an operator as input
# and performs the corresponding arithmetic operation.
