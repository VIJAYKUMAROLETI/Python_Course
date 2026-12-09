# Check whether the string contains vowels or not

name = input("Enter your name: ")
vowels = "aeiouAEIOU"
for i in range(name):
    if i in vowels:
        print("it contains vowels")
    else:
        print("it does not contains vowels")