# Sub String index finding

#index(sub_str) : it returns the first occurance sub_string index position if exists, otherwise, '''ValueError'''
#find(sub_str) : it returns the first occurance sub_string index position if exists, otherwise, -1

s = "The sky is blue and ocean is BLUE"
print(s.index('e'))
print(s.index('is'))
print(s.index('b'))
print()

s = "The sky is blue and ocean is BLUE"
print(s.find('e'))
print(s.find('is'))
print(s.find('b'))
print(s.find('z'))
print()

s = "The sky is blue and ocean is blue"
print(s.index('e',5))  #it starts checking from 5th position
print(s.find('is',9))  #it starts checking from 8th position
print(s.index('e',-1)) #it starts checking from end of string