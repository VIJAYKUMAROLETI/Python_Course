#removing extra white spaces in string

# methods:
# strip() -- it removes the leading and lagging white space to the string
# l.strip() -- it removes the leading white space to the string
# r.strip() -- it removes the lagging white space to the string

s  = "     VIJAY      "
print(s)
print(s.strip())
print(s.lstrip())
print(s.rstrip())
print()

s  = "@@@@@@@@@@@@@@@@@@VIJAY@@@@@@@@@@@@@@@@@@@@"
print(s)
print(s.strip('@'))
print(s.lstrip('@'))
print(s.rstrip('@'))
print()

s  = "@@ @@@ VIJAY  @@@ @@"
print(s)
print(s.strip('@'))
print(s.lstrip('@'))
print(s.rstrip('@'))