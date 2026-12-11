
# Start with an empty list
fruits = []
print("Initial list:", fruits)

# Add four items using append()
fruits.append("Apple")
print("After adding Apple:", fruits)

fruits.append("Banana")
print("After adding Banana:", fruits)

fruits.append("Orange")
print("After adding Orange:", fruits)

fruits.append("Mango")
print("After adding Mango:", fruits)

# Insert an item at a specified position
fruits.insert(2, "Grapes")
print("After inserting Grapes:", fruits)

# Remove and print an item using pop()
removed_item = fruits.pop()
print("Removed item:", removed_item)
print("Final list:", fruits)

