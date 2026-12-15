# Count_Frequence_of_Element
# count(ele) : it returns the total occurances of element in list. Returns " 0 " when the value is not present in the list

l = [1,2,3,4,1,5,2,6,1]
print(l.count(1))
print(l.count(2))
print(l.count(6))
print(l.count(100))          # returns " 0 " , 100 is not in list
print(l.count("a"))