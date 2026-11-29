
# Simulating the distribution of items among groups

total_items =  fifty = 50
number_of_groups = 6

# Calculate complete shares using floor division
complete_shares = total_items // number_of_groups

# Calculate leftover items using modulus
leftover_items = total_items % number_of_groups

print("Total items:", total_items)
print("Number of groups:", number_of_groups)
print("Items per group:", complete_shares)
print("Leftover items:", leftover_items)

# Check whether the total number of items is even or odd
if total_items % 2 == 0:
    print("The total number of items is even.")
else:
    print("The total number of items is odd.")

