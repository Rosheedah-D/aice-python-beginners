# Dictionary project. Assessing values by key.
student = {
        "name" : "Rosheedah Dhikrullah",
        "age" : 21,
        "favourite food" : "Pounded yam",
        "religion" : "Islam",
        "nationality" : "Nigerian"
        }
print(student["name"])
print(student["favourite food"])
print(student["religion"])
print(f"{student["name"]} is a {student["nationality"]}")
print(student.get("gpa"))

