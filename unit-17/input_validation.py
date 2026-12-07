
score = float(input("Enter your score (0-100): "))

while score < 0 or score > 100:
    print("Invalid score. Please enter a score between 0 and 100.")
    score = float(input("Enter your score (0-100): "))

print("Valid score received:", score)

