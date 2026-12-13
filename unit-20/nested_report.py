
# Nested Dictionary Report

projects = {
    "Project A": {
        "budget": 50000,
        "duration": 6,
        "status": "Ongoing"
    },
    "Project B": {
        "budget": 75000,
        "duration": 8,
        "status": "Completed"
    },
    "Project C": {
        "budget": 60000,
        "duration": 5,
        "status": "Pending"
    }
}

total_budget = 0

for project, details in projects.items():
    print(f"{project}: Budget = {details['budget']}, "
          f"Duration = {details['duration']} months, "
          f"Status = {details['status']}")

    total_budget += details["budget"]

print(f"\nTotal Budget: {total_budget}")

