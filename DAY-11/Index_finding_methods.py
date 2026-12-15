# Index_Finding_Methods
# index(ele) : it returns the index of first occurance element, Otherwise " ValueError "

l = [10,20,30,40,20]
ind = l.index(20)
print(ind)
print(l.index(10))
print(l.index(20))
print(l.index(20,3))       #it starts checking from third position
print(l.index(20,-1))

#print(l.index(100))    ---- it returns "ValueError"