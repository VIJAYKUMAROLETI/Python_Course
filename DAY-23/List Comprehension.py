# Syntax : [exp for iterator in iterable if condition]

# print 1 to n numbers in list without list comprehension
print("1 to n numbers in list without list comprehension")
n = 10
l =[]
for i in range(1,n+1):
    l.append(i)
print(l)
print()

#print 1 to n numbers in list with list comprehension
print("1 to n numbers in list with list comprehension")
n = int(input())
res = [i for i in range(1,n+1)]
print(res)
print()

# print single dice Combinations
print("print single dice Combinations")
n = 6
l= [i for i in range(1,n+1)]
print(l)
#      or
res = [x for x in range(1,7)]
print(res)
print()

#print first n even numbers
print("first n even numbers")
n = int(input())
res = [x for x in range(2*n) if x %2==0]
print(res)
print()
#     or
n = 10
res = [x*2 for x in range(n)]
print(res)
print()

# print first n odd numbers
print("first n odd numbers")
n = int(input())
res = [ (x*2)+1 for x in range(n)]
print(res)
print()


#print the odd numbers in list using list comprehension
print("the odd numbers in list using list comprehension")
l = list(map(int,input().split()))
res = [x for x in l if x%2!=0]
print(res)
print()


#boolean values
if 1:
    print("hello")
else:
    print("hi")
print()

# convert all list of numbers into , 1 if number is odd, else 1
print("convert all list of numbers into , 1 if number is odd, else 1")
lst = list(map(int,input().split()))
res = [1 if x %2 else 0 for x in lst]
print(res)
print()

#two dices combination
print("Two dices combination")
res=[(x,y)for x in range(1,7)for y in range(1,7)]
print(res)
print()

# return two dice combination if any one dice face is 4
print("return two dice combination if any one dice face is 4")
res = [(x,y) for x in range(1,7) for y in range(1,7) if x==4 or y == 4]
print(res)
print()

# return two dice combination if sum of dice values is odd
print("return two dice combination if sum of dice values is odd")
res = [(x,y) for x in range(1,7) for y in range(1,7) if (x+y)%2 !=0]
print(res)
print()

# return 1 if the sum of dice is odd else 0
print("return 1 if the sum of dice is odd else 0")
res = [1 if (x+y)%2  else 0 for x in range(1,7) for y in range(1,7)]
print(res)