n = int(input())
for i in range(n):
    for j in range(n-i-1):   #to print spaces
        print(" ",end = " ")
    for k in range(2*i+1):
        print("*",end = " ")
    print()
print()


# reverse pattern
for i in range(n-1,-1,-1):
    for j in range(n-i-1):   #to print spaces
        print(" ",end = " ")
    for k in range(2*i+1):
        print("*",end = " ")
    print()
print()


#diamond pattern
for i in range(n):
    for j in range(n-i):   #to print spaces
        print(" ",end = " ")
    for k in range(2*i+1):
        print("*",end = " ")
    print()
for i in range(n-2,-1,-1):
    for j in range(n-i):   #to print spaces
        print(" ",end = " ")
    for k in range(2*i+1):
        print("*",end = " ")
    print()
print()