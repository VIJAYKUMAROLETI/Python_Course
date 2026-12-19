#Tuple_Characteristics
#Ordered_Collection

t = ('vijay','kumar',22)
print(t)
print()

#indexing and slicing
t = (1,2,3,"hello")
print(t[-2])
print(t[3])
print(t[::-1])
print(t[-5:-2:-1])   #returns empty string
print()

#immutable
t = (1,2,3,'hello',[10,20,30],6,7,8)
print(t)
print(t[4])
print(t[4].append(40))
print(t)
print()

#Empty_tuple_representation
t1 = ()
t2 = tuple()
print(type(t1),type(t2))
print(t1,t2)

#Single_element_representation_in_list_and_tuple
l1 = [0]
t1 = (0)
t2 = (0, )     # we need to assign "," in tuple to tell the difference between integer and tuple
print(type(l1),type(t1),type(t2))
print(l1,t1,t2)
print()

#Tuple_packing and Tuple_unpacking

#tuple_packing
student = "vijay",22,80
print(student)
print()

#tuple_unpacking
name,age,percentage = student
print(name)
print(age)
print(percentage)