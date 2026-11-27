print("Assign multiple values to multiple variables")
print("---------------------------------------------")
num1,num2,num3=10,20,30
print("number1 value =",num1)
print("number2 value =",num2)
print("number3 value =",num3)
print("All variable references are :","num1 =",id(num1),"num2 =",id(num2),"num3 =",id(num3))
print("------------------------------------------")


print("Assign single value to multiple variables")
print("------------------------------------------")
num1,num2,num3 = 10,10,10
print("number1 value =",num1)
print("number2 value =",num2)
print("number3 value =",num3)
print("All variable references are :","num1 =",id(num1),"num2 =",id(num2),"num3 =",id(num3))
print("------------------------------------------")


print("if value is more than 255")
print("------------------------------------------")
num1,num2,num3=257,257,257
print("number1 value =",num1)
print("number2 value =",num2)
print("number3 value =",num3)
print("All variable references are :","num1 =",id(num1),"num2 =",id(num2),"num3 =",id(num3))
print("------------------------------------------")


print("swapping of two numbers")
print("------------------------------------------")
a,b=10,20
print("Before swapping:")
print("a = ",a,id(a),"b =",b,id(b))
print("After Swapping:")
a,b=b,a
print("a = ",a,id(a),"b =",b,id(b))
