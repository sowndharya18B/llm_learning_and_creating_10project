#list is mutable
#allow to change,access,add,remove,count,find element

#empty list
my_list=[]

#list of integers
my_list=[1,2,3]

#list with mixed data types
my_list=[1,"Hello",3.0]
#how to access lists
fruits = ["apple", "banana", "orange"]
print(fruits)
print(fruits[0])
print(fruits[-1])

#list operations
fruits = ["apple", "banana"]
fruits.append("orange")
print(fruits)

fruits.insert(1, "mango")
print(fruits)

fruits.remove("banana")
print(fruits)

fruits.pop(0)
print(fruits)
print(fruits.pop(0))

print(len(fruits))

#other useful methods
numbers = [4, 2, 5, 1]

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)
