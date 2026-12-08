marks = int(input("Enter your marks = "))
if marks >=80 and  marks <= 100:
    print("A grade")
elif marks >= 65 and marks<=79:
    print("B grade")
elif marks >= 50 and marks <= 64:
    print("C grade")
elif marks >= 36 and marks <= 49:
    print("D grade")
elif marks <= 35:
    print("F grade")
else:
    print("Invalid marks")