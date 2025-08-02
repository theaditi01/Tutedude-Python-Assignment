#input from user
num1 = float(input("Enter the first number:"))
num2 = float(input("Enter the second number:"))

#performing operations
addition = num1 + num2
substraction = num1 - num2
multiplication = num1 * num2

#handling division by 0
if num2 != 0:
    division = num1 / num2
else:
    division = "undefined (division by 0)"

#display result
print("\nAddition:", addition)
print("Substraction:", substraction)
print("Multiplication:", multiplication)
print("Division:", division)

#pause to see output
input("Press Enter to exit...")
