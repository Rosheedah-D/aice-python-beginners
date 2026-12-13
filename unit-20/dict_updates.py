# Creating a dictionary
student = {
        "name" : "Rosheedah Dhikrullah",
        "role" : "Managing director"
        
}
print(f"Before: {student}")

# Adding new keys
student["Organization type"] = "Pharmaceutical company"
student["country"] = "Nigerian"

# Updating an existing key
student["organization type"] = "Pharmaceuticals"
print(f"After: {student}")

# Removing keys by .pop()
Nationality = student.pop("country")
print(f"Nationality removed: {Nationality}")
print(f"Student : {student}")

# Using in to check whether a key exists
if "gpa" in student:
    print(f"GPA: {student["gpa"]}")
else:
    print("GPA not recorded.")


