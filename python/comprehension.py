#list comprehension
#Existing list-la irundhu new list create panna short syntax.
numbers = [1, 2, 3, 4, 5]
squares = []
for i in numbers:
    squares.append(i * i)

print(squares)

#dictionaries comprehension

numbers = [1, 2, 3, 4, 5]
squares = {}
for i in numbers:
    squares[i] = i * i
print(squares)


numbers = [1, 2, 3, 4]
squares = {i: i*i for i in numbers}
print(squares)

#syntax => {key: value for item in iterable}

#set =>{}
#dictionary=>{}
#list=>[]