#Types of arguments

# 1. positional arguments : The arguments values will assigns to parameters a per the argument postion order
#function defination block
def sub(x,y):
    return x-y

#function calling block
a,b=20,5
print("positional arguments")
print(sub(a,b))
print(sub(b,a))
print()



# 2.keyword arguments : The arguments are passes along with parameter names

#function defination block
def sub(x,y):
    return x-y

#function calling block
a,b = 10,5
print("keyword argument")
print(sub(x =a, y= b))
print(sub(y =b, x= a))
print(sub(x =b, y= a))
print()



#3.Default Arguments: The default arguments are defined with same default values in function defination block
#                     those parameters values are updates with arguments values whenever arguments are passed

def addition(a,b,c=0,d=0):
    return a+b+c+d
w,x,y,z = 1,2,3,4
print("Default arguments")
print(addition(w,x))
print(addition(w,x,y))
print(addition(w,x,y,z))
print()


#4.Variable length positional arguments(*args) : if any number or value that does not defined in the function defination 
#                                          block but in the function calling those extra values are stored in *args.
def addition(a,b=0,*args):
    print("Variable length positional arguments")
    print(type(args))
    print(args)
    return a+b+sum(args)
res = addition(1,2,3,4,5)
print(res)
print()

# 5.Variable length keyword arguments

def percentage(a,b=0,*marks,**kwargs):
    print("Variable length keyword arguments")
    # print(type(marks))  ------>tuple
    # print(marks)
    # print(type(kwargs)) ------>dicitionary
    # print(kwargs)
    percent =sum(marks) / len(marks)
    kwargs['percentage'] = percent
    return kwargs
res = percentage(89,67,87,name='vijay',batch="PFS-HYD-072")
print(res)