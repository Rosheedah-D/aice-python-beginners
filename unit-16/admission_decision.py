name = input("Full name: ").strip().title()
age = int(input("Age: "))
gpa = float(input("Previous GPA (0.00-4.00): "))
has_laptop = input("Do you own a laptop? (yes/no): ").strip().title()
age_eligible = age >= 18
gpa_eligible = gpa >= 2.5
has_device = has_laptop == "yes"
if not age_eligible:
    decision = "DECLINED"
    reason = "Applicant must be at least 18 years old"
elif not gpa_eligible:
    decision = "DECLINiED"
    reason = "Minimum GPA of 2.5 required"
elif gpa >= 3.5 and age_eligible:
    decision = "ADMITTED - SCHOLARSHIP TRACK"
    reason = "Exceptional academic record."
elif gpa >= 2.5 and has_device and age_eligible:
    decision = "ADMITTED - STANDARD TRACK"
    reason = "Meets all standard entry requirements."
else:
    decision = "WAITLISTED"
    reason = "Further review required"
print(f"DECISION : {decision}")
print(f"REASON : {reason}")

