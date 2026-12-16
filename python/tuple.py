#collection of multiple elements stored in a single variable
#immutable, which means we cannot change its elements after creating it
#does not allowed to change,add,remove elements and allow duplicate values
#for example:
fruits=("apple","banana","orange")
fruits[0]="mango"
print(fruits) #=> TypeError: 'tuple' object does not support item assignment

student = ("Sowndharya", 21, 8.39)

print(student)
print(student[0])
print(student[1])
print(len(student))

student = ("Sowndharya", 21)

print(student.count(21))  #counts how many times the value 21 appears
print(student.index("Sowndharya"))   