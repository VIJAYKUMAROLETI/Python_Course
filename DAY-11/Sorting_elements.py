# Sorting_elements
#  1.sort(reverse = False) : sort the elements in ascending order
#  2.sort(reverse = True) : sort the elements in descending order

l = [1, 10, 100, 2, 5, 50 ,25, 8, 9.5]
l.sort()
print(l)
print()

#sort(reverse = False)
l = [1, 10, 100, 2, 5, 50 ,25, 8, 9.5]
l.sort(reverse = False)
print(l)

#sort(reverse = True)
l = [1, 10, 100, 2, 5, 50 ,25, 8, 9.5]
l.sort(reverse = True)
print(l)
print()

l = ["v","i","j","a","y"]
l.sort()
print(l)
l.sort(reverse=True)
print(l)
print()

#checking strings
l = ["vijay","kumar","22","VIJAY","KUMAR"]
l.sort()
print(l)    #it sorts based ascii value
l.sort(reverse =True)
print(l)