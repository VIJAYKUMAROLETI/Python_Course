print("Logical_Operators") # used to combine multiple conditions and returns boolean value as result
print("------------------")

a = 20
b = 10

print("a > b and a!=b is ",a > b and a!=b) #Two conditions needed to satisfy
print("a < b or a==b is ",a < b or a==b)  #any one condition needed to satisfy
print("a < b not a==b is ",not(a > b and a!=b or a < b)) #"not" it totally reverse the condition
