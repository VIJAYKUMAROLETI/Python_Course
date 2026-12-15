### Element_removing_methods
#    1.remove(ele) : it removes the first occurance of specified element from list, otherwise "ValueError"
#    2.pop(pos) : it removes and return the specified position element from list, otherwise by default it removes last element.

#remove()_operation
l = [1,2,3,4,5,1]
l.remove(5)
print(l)
l.remove(1)
print(l)
# l.remove(10) ---- it raises value error, becuase 10 value is not in the list
l.remove(1)
print(l)
print()

#pop()_operation
l = [1,2,3,4,5]
l.pop()
print(l)
print(l.pop(0),l)
print(l.pop(0),l)
print()

#checking negative indexing
l = [1,2,3,4]
print(l.pop(-1),l) # ---it exactly removes last element

# l.pop(10) ---- it raises index error , beacuse list size is 5.

# l = []
# l.pop()   ---- it raises index error cause of empty list
# print(l)