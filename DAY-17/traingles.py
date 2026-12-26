n = int(input())
for i in range(n):
    for j in range(n):
        if i >= j:
            print("*",end = "")
        else:
            print(" ",end ="")
    print()
print()

n = int(input())
for i in range(n):
    for j in range(n):
        if i<=j :
            print("*",end = "")
        else:
            print(" ",end ="")
    print()
print()


n = int(input())
for i in range(n):
    for j in range(n):
        if i +j >= n -1:
            print("*",end = "")
        else:
            print(" ",end ="")
    print()
print()

n = int(input())
for i in range(n):
    for j in range(n):
        if i +j<= n -1:
            print("*",end = "")
        else:
            print(" ",end ="")
    print()
print()