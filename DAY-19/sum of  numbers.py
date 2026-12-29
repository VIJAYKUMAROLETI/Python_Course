#sum of two  numbers
def sum_of_two_numbers(num1,num2):
    num = num1+ num2
    return num
num1,num2 = map(int,input().split())
print(sum_of_two_numbers(num1,num2))
print()

#sum of three numbers
def sum_of_three_numbers(num1,num2,num3):
    num = num1+num2+num3
    return num
num1,num2,num3 = map(int,input().split())
print(sum_of_three_numbers(num1,num2,num3))
print()

#sum of four numbers
def sum_of_four_numbers(num1,num2,num3,num4):
    num = num1+num2+num3+num4
    return num
num1,num2,num3,num4 = map(int,input().split())
print(sum_of_four_numbers(num1,num2,num3,num4))
print()


def addition(a,b,c=0,d=0):
    return a+b+c+d
w,x,y,z = 1,2,3,4
print(addition(w,x))
print(addition(w,x,y))
print(addition(w,x,y,z))
