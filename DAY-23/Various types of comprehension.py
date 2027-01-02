#Generators : This is a special type of functions. 
# These functions are used to generate vlues on demand

# set comprehension
print("Set Comprehension")
print({x for x in range(1,10)})
print()

# dictionary comprehension
print("Dictionary Comprehension")
print({x:x**2 for x in range(1,10)})
print()

#Tuple Comprehension
print("Tuple Comprehension")
print(tuple(x for x in range(1,10)))
print()