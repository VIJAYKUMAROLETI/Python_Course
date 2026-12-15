# Built-in_Functions
# 1.len() : lenght of list
# 2.min() : minimum value in list
# 3.max() : maximum value in list
# 4.sum() : sum of elements in list

l = [1,10,100,20,25,15]
print(len(l))
print(min(l))
print(max(l))
print(sum(l))
print()

#finding maximum element
l = [1,2,4,5,3,8]
print(max(l))
print(min(l))
print()

#finding second maximum element
l.sort(reverse = False)
print(l)
second_max = l[len(l)-2]
second_min = l[1]
print(second_max)
print(second_min)