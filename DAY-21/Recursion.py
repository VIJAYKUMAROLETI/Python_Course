# Print 1 to n numbers
def generate(n):
    for i in range(1,n+1):
        print(i,end=" ")
generate(10)
print()

# Print n to 1
def generate(n):
    if n ==0:             # Base condition
        return
    generate(n-1)      # Recursion call block
    print(n,end=" ")
generate(10)
print()
print()

# Print n to 1
def generate(n):
    if n ==0:             # Base condition
        return
    print(n,end=" ")
    generate(n-1)      # Recursion call block
generate(10)
print()