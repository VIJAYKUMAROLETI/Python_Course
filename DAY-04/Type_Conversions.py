# Type_Conversions

print("Type_Conversions")
print("-----------------------------------------")

print("1. Implicit_Type_conversion")
print()
num1 = 10
num2 = 10.15
num3 = num1 + num2
print(num3)
print(type(num1), type(num2), type(num3))
print("-----------------------------------------")

print("2. Explicit_Type_Conversion")
print()
a, b = 10, 4
c = a/b
print(c)
print(int(c))
print(int(2.9999999999999999)) #if the decimal exceeds 16 it will take and print nearest higher value
print("-----------------------------------------")

print("Integer to Another data type conversion")
print()
num = 10
print(type(num),num)
float_val = float(num)
str_val = str(num)
bool_val = bool(num)
print(float_val, type(float_val))
print(str_val, type(str_val))
print(bool_val, type(bool_val))
# print(list(num)) -- Type Error
print("-----------------------------------------")

print("Float type to int, string, boolean type conversions")
print()
val = 85.169
print(val, type(val))
int_val = int(val)
print(int_val, type(int_val))
str_val = str(val)
print(str_val, type(str_val))
bool_val = bool(val)
print(bool_val, type(bool_val))
print("-----------------------------------------")

print("String type integer value bool, list, tuple and set type conversion")
print()
s = "1214"
print(s,type(s))
print(int(s), type(int(s)))
print(float(s), type(float(s)))
print(bool(s), type(bool(s)))
print(list(s), type(list(s)))
print(tuple(s), type(tuple(s)))
print(set(s), type(set(s)))
print("-----------------------------------------")

print("String type  value to list, tuple and set type conversion")
print()
s = "Vijay"
print(s,type(s))
print(bool(s), type(bool(s)))
print(list(s), type(list(s)))
print(tuple(s), type(tuple(s)))
print(set(s), type(set(s)))
print("-----------------------------------------")

print("List type integer value to bool, string, tuple and set type conversion")
print()
l = ["Vijay"]
print(l,type(l))
print(bool(l), type(bool(l)))
print(str(l), type(str(l)))
print(tuple(l), type(tuple(l)))
print(set(l), type(set(l)))
print("-----------------------------------------")



