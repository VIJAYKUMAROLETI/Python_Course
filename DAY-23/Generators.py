#Generators : This is a special type of functions. 
# These functions are used to generate vlues on demand
#Synatx def generator_name(parameters_list):
#       #block code
#               yield exp
#               yield exp
#       obj = generator_name(arguments)
#       print(next(obj)) 
def generate_values(n):
    n = n+1
    yield n
    n =n+2
    yield n
    n =n+3
    yield n
obj = generate_values(10)
print(obj)
print(next(obj))
print(next(obj))
print(next(obj))