# item adding method
# update({new_dict}) : the old_dictionary items updates with new dictionary items
details = {'name':'Vijay', 'age':22 , 'course':'python'}
details.update({'location':'INDIA',"course":'DSA'})
print(details)
print()

#  item removing methods
#   1.pop(key) : it returns the value and remove the specified key item
#   2.popitem() : it returns and removes last item
#   3.clear() : it removes the all items from dictionary

# pop(key)
details = {'name':'Vijay', 'age':22 , 'course':'python'}
print(details)
print(details.pop('name'))
print(details)
print()

# popitem()
details = {'name':'Vijay', 'age':22 , 'course':'python'}
print(details)
print(details.popitem())
print(details)
print()

#clear()
details = {'name':'Vijay', 'age':22 , 'course':'python'}
print(details)
print(details.clear())
print(details)