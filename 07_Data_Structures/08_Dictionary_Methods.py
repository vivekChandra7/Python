student = {
    "name": "Vivek",
    "age": 20,
    "branch": "CSE",
    "marks": 85
} 


print(student.get("name"))   # get 
print(student.keys())
print(student.values())
print(student.items())
student.update({"age": 21})
print(" updated student :" "->" ,student)

