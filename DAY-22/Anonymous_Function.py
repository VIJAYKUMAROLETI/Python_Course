# Syntax 
# lambda args : expression

#print the square of number
s = lambda n : n*n
print(s(5))
#      or 
print(s(int(input())))
print()

# check whether the number is even or odd
n = int(input())
even_or_odd = lambda n : 'even' if n %2==0 else 'odd'
print(even_or_odd(n))
print()

# Check whether the number is positive or negative or zero
s = lambda n : 'positive' if n >0 else ('zero' if n==0  else 'negative')
print(s(int(input())))