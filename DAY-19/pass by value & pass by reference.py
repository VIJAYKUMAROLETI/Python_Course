# In python, we don't have seperate concepts like passby value or passby reference.
#But in python always arguments and parameters shares same reference.
#Based on the aarguments mutability wise it behaves like either pass by value or pass by reference

#Pass by value : immutable datatypes (i.e, int, float, string, tuple)   behaves as pass by value.
print("Pass by value")
def counter(a):

    print("Before Operation ",id(a))
    a +=1 
    print(a)
    print("After Operation ",id(a))
x = 10
counter(x)
print("Outside Function ",id(x))
print(x)
print()

#Pass by reference :mutable datatypes(i.e, list, set, dict) behaves as pass by reference.
def counter(a):
    print("Before Operation: ",id(a))
    a.append(100)
    print("After Operation: ",id(a))
x = [1,2,3]
print("Outside Function: ",id(x))
counter(x)
print("Outside after function: ",id(x))
print(x)
print()