# Built in functions

# 1. map(function,iterable): The map function apply functionality on every element in iterable

#find the square of a number in list of elements
#lst = list(map(int,input().split()))
lst = [1,2,3,4,5]
square = lambda x : x ** 2
res= map(square,lst)
print(res)    # returns the map object
print(lst)
print(list(res))
print()

# check whether the number is even or odd,print 1 for odd and 0 for even
#lst = list(map(int,input().split()))
lst = [1,2,3,4,5]
even_odd = lambda n : 0 if n %2 ==0 else 1
res = map(even_odd,lst)
print(lst)
print(list(res))
print()

#       or

def func(n):
    return n %2
lst = [1,2,3,4,5]
#lst = list(map(int,input().split()))
res = map(func,lst)
print(lst)
print(res)
print(list(res))
print()


#2.fliter(func,iterable): the filter function is used to filter the iterables which returns non-none values after applying functionality

# find the even number from list of numbers
lst = [1,2,3,4,5]
#lst = list(map(int,input().split()))
res = list(filter(lambda x : x if x %2 == 0 else None, lst))
print(lst)
print(res)
print()

#Sorted(reverse = False) : It returns the new list of elements with sorted order
lst = [3,6,9,1,20,50,60,18,10,33]
l = sorted(lst)
print(lst)
print(l)
print()

#sorted(reverse = Fasle)
lst = [3,6,9,1,20,50,60,18,10,33]
print(lst)
lst.sort(reverse = True)
print(lst)
print()


#3 . enumerate():
t = 1,2,3,4,5,6
for index ,val in enumerate(t):
    print(index,"->",val)
print()


#4. number conversion function
#below function returns as string datatype
n = 14
print(bin(n))
print(bin(n)[2:])
print(oct(n))
print(oct(n)[2:])
print(hex(n))
print(hex(n)[2:])