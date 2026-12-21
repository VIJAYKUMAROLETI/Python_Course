## Dictionary_methods

# 1. for accessing values
    # get(key,default) : it returns the values if key exists. Otherwise, it returns default values

# 2. get keys, values, items
    # keys() : it returns the list of dictionry values
    # values() : it returns the list of dictionary values
    # items() : it returns the list of tuple key-value pairs

# get(key, default)
details = {'name':'Vijay', 'age':22 , 'course':'python'}
print(details)
print(details.get('name'))
print(details.get('course','java'))   # here python already assigned to course so it returns python, if python is nott present it returns java
print(details.get('course1','java'))
print(details.get('location'))
print(details.get('location','INDIA'))
print()

# key()
details = {'name':'Vijay', 'age':22 , 'course':'python'}
print(details.keys())

#values()
print(details.values())

#items()
print(details.items())
print()

# in dictionary referece can be shared
details = {'name':'Vijay', 'age':22 , 'course':'python'}
print(details)
keys = details.keys()
values = details.values()
items = details.items()
details['location'] = 'INDIA'
print(keys)
print(values)
print(items)
print(details)
print()

# item adding method
# update(new_dict) : the old_dictionary items updates with new dictionary items
details = {'name':'Vijay', 'age':22 , 'course':'python'}
details.update({'location':'INDIA',"course":'DSA'})
print(details)