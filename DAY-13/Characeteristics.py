# Dicitonary_Characteristics
# 1.ordered collection
details = {'name':'vijay','age':22,"course":'python'}
print(details)
print()

#Dicitonary key are unique
#if dicitonary contains multiple items with same , in this case the key is updated with last defined value
details = {'name':'vijay',"course":'python','age':22,"course":'java'}
print(details)
print()

# muatble data types cannot be used as keys
# details = {'name':'vijay','age':22,[1,2,24]:"course"}
# print(details)       ---- it prints error

# Access dictionary value through keys
details = {'name':'vijay','age':22,"course":'python'}
print(details['name'])
print(details['course'])
print()

details = {'name':'vijay',"course":'python','age':22,"course":'java'}
print(details['course'])
print()
# print(details['location']) -------- it raises KeyError because location does not exist in dictionary

#Checking whether it is mutable
#Update dictionary values, and item assignment
#while updating the dictionary values, if key is already exists, value will update. Otherwise it will add the new element to the dictionary
details = {'name':'vijay',"course":'python','age':22,"course":'java','name':'VIJAYKUMAR'}
details['age'] = 25
details['course'] = 'SQL'
print(details['name'])
print(details['age'])
print(details['course'])
print()

# Item assignment
details = {'name':'vijay',"course":'python','age':22,"course":'java'}
details['location'] = 'INDIA'
print(details['location'])
details['age'] += 1
print(details)