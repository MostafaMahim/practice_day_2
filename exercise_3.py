monday_students = {"Ali", "Sara", "Omar", "Nour", "Ziad"}
tuesday_students = {"Sara", "Ziad", "Maya", "Omar", "Lena"}

# 1. Which students attended BOTH days?
# 2. Which students attended ONLY Monday?
# 3. Which students attended ONLY Tuesday?
# 4. How many unique students attended across both days?
# 5. Create a sorted list of all unique students


print(monday_students & tuesday_students)
print(monday_students-tuesday_students)
print(tuesday_students-monday_students)

unique_students = monday_students | tuesday_students

print(f"unique students attended across both days {len(unique_students)}")

