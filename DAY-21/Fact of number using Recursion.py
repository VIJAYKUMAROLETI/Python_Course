# Factorial of a number
def fact(n):
    # Base condition
    if n ==1 or n == 0:
        return 1
    return n * fact(n-1)    # Recursion call
print(fact(0))   # small problem
print(fact(5))   # big problem
print()


