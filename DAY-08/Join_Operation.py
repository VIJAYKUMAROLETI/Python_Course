# Join_Operation

#'sep'.join(list_of_word) : it joins all the list of words with seperator

words = ['VIJAY', 'kumar', 'Oleti']
print("".join(words))
print(" ".join(words))
print("-".join(words))
print("\n".join(words))
print()

#using split()
name = "VIJAY,kumar,Oleti"
name = name.split(',')
print("\n".join(name))
print()

#using replace
name = "VIJAY,kumar,Oleti"
print(name.replace(',','\n'))