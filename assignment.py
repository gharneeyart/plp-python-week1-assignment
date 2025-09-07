# Simple Calculator Assignment
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
operator = input("Enter an operator (+, -, *, /): ")

# Combine the inputs into an expression like "10 + 5"
expression = num1 + " " + operator + " " + num2

# Evaluate the expression and print the result
result = eval(expression)

print(f"{num1} {operator} {num2} = {result}")
