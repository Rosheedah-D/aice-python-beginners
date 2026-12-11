
# Create a list of dictionaries containing names and scores
cohort = [
    {"name": "Aisha", "score": 85},
    {"name": "Bola", "score": 78},
    {"name": "Chika", "score": 92},
    {"name": "David", "score": 88},
    {"name": "Esther", "score": 75}
]

# Initialize total score
total = 0

# Loop through the records to calculate the total
for person in cohort:
    total += person["score"]

# Calculate the average score
average = total / len(cohort)

# Sort a copy of the records by name
sorted_cohort = sorted(cohort, key=lambda person: person["name"])

# Print the analysis
print("Total score:", total)
print("Average score:", average)

# Print the sorted names
print("\nNames in alphabetical order:")
for person in sorted_cohort:
    print(person["name"])

