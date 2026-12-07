
# List of student scores
scores = [85, 72, 45, 90, 38, 65]

# Initialize accumulators
total = 0
passed = 0
failed = 0

# Loop through the scores
for score in scores:
    total += score

    # Assign grades
    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 45:
        grade = "D"
    else:
        grade = "F"

    # Count passed and failed students
    if score >= 45:
        passed += 1
    else:
        failed += 1

    print("Score:", score, "Grade:", grade)

# Calculate average
average = total / len(scores)

# Print results
print("Number of students passed:", passed)
print("Number of students failed:", failed)
print("Average score:", average)

