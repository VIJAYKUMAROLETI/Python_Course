#Tuple_methods
# 1.index(ele) : it returns the first occurance index position of specified element, otherwise "ValueError"
# 2.count(ele) : it returns the total occurance of element

#inde(ele):
t = (1,2,3,4,5,6,7)
print(t.index(3))
print(t.index(4))
print(t.index(7))

#count(ele):
t = (1,2,3,4,1,5,1,7,1,8,9,1)
print(t.count(1))