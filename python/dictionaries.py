#store datas in key value pair
student = {
    "name": "Sowndharya",
    "age": 21,
    "department": "IT",
    "cgpa": 8.39
}

print(student["name"])
print(student["age"])
print(student["cgpa"])

#Dictionary operations
student["city"] = "Erode"
student["age"] = 22
print(student.keys())
print(student.values())
print(student.items())
student.pop("city")
print(student)