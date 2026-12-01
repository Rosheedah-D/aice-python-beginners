
# Student Registration Form

print("===== STUDENT REGISTRATION FORM =====")

# Collect user details
name = input("Enter your full name: ").strip().title()
country = input("Enter your country: ").strip().title()
email = input("Enter your email address: ").strip().lower()
age = int(input("Enter your age: ").strip())
gpa = float(input("Enter your GPA: ").strip())

# Display registration summary
print("\n===== REGISTRATION SUMMARY =====")
print(f"Name:    {name}")
print(f"Country: {country}")
print(f"Email:   {email}")
print(f"Age:     {age} years")
print(f"GPA:     {gpa:.2f}")
print("=================================")
print("Registration completed successfully!")

