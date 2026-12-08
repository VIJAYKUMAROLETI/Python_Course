# Find the Greater Number
# Read two numbers and display the greater one. If they are equal, display Both numbers are equal.
# Test Case 1
# Input: First: 45, Second: 28
# Output: 45 is greater
# Test Case 2
# Input: First: 30, Second: 30
# Output: Both numbers are equal

num1 = int(input("First number = "))
num2 = int(input("Second number = "))
if num1 > num2:
    print(f"{num1} is greater")
elif num2 > num1:
    print(f"{num2} is greater")
else:
    print("Both are equal")