numbers = {10, 20, 10, 30, 20}
print(numbers) #set allow unique values

#sets operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
a.add(7)
a.remove(2)
print(a)