x = 10                  #Global_Scope : variables that are assigned or defined
#                                       outside the function
def outer(a):
    y = a + x           #Local_Scope : variables that are defined in the def_function
    print(a)
    print(x)
    print(y)
    print()
    def inner(b):
        z = b + x + y   #Enclosed_Scope : variables that are defined inside another function ornested function
        print(b)
        print(z)
        print()
        return z
    y = y + inner(a)
    print(y)
    return y
res = outer(x)
print(res)
print()

#defining x in global scope and trying to access in local scope
x=10
def outer(a):
    x =20      #here x is defined in the local scope so the x value is "20"
    y = a+x
    return y
res = outer(x)
print(res)
print(x) # x value = "10",it does not changes since it is in global scope


#define "x" variable in global scope but trying to update in local scope
x = 10
def outer(a):
    x += a
    return x
res = outer(x)
print(res)