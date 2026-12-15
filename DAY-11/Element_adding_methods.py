### List_Methods
#    Elements Adding methods
#    1.append(ele) : it adds element at end of list
#    2.insert(pos, ele) : it adds element at specific position, from that position 



l = [1,2,3,4]
print(l)
print()

# append() operation
l.append(5)
print(l)
l.append([6,7,8])
print(l)
print()

#insert operation
l = [1,2,3,4]
print(l)
l.insert(0,0)
print(l)
l.insert(10,5)
print(l)
l.insert(9,6)
print(l)
print()

#extend operation
l = ['a','b','c']
l.extend(['d','e','f'])
print(l)