# User defined functions
# the user defined functions are classified into following ways based on parameters and return 
#    1. without parameters and without return
#    2. without parameters and with return
#    3. with parameters and without return
#    4. with parameters and with return


# with parameter and with return
# check whether the number is even or odd

#function defination block
def even_or_odd(num:int) -> str:
    if num%2 == 0:
        return"Even"      # return keyword is the termination point for function defination block
        print("hi")       # if return keyword is executed no statment after the return will be executed
    else:
        print("Hello")
        return"Odd"
#function calling block
res = even_or_odd(6)
print(res)
print(even_or_odd(11))
print()

#sum of two number
def sum_of_two_numbers(num1:int,num2:int)->str:
    add = num1 + num2
    return add
num1 = int(input())
num2 = int(input())
add = sum_of_two_numbers(num1,num2)
print(add)
print()
#             (or)
num1,num2 = map(int,input().split())
print(sum_of_two_numbers(num1,num2))
print()

#divison of two numbers
def divison_of_two_number(num1:int,num2:int):
    if num2 == 0:
        return "Zero divison not possible"    
    else:
        return num1/num2
num1,num2 = map(int,input().split())
num = divison_of_two_number(num1,num2)
print(num)