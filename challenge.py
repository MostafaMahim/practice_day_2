raw_students = [
    ("Ali Hassan", 72, "morning"),
    ("Sara Ahmed", 91, "evening"),
    ("Omar Khalid", 55, "morning"),
    ("Nour Salem", 88, "evening"),
    ("Ziad Mostafa", 63, "morning"),
    ("Maya Omar", 95, "evening"),
    ("Lena Adel", 49, "morning"),
    ("Karim Nabil", 78, "evening"),
]

morning_class = []
evening_class = []

for student in raw_students:
    if student[2] == "morning":
        morning_class.append(student)
    else: 
        evening_class.append(student)

print("=" * 35)
print("        MORNING CLASS")
print("=" * 35)

counter = 0
for student_details in morning_class:
    print(f"{[counter]}{student_details[0] :<30} {student_details[1]}")
    counter +=1

print("=" * 35)
print("        EVENING CLASS")
print("=" * 35)


counter = 0
for student_details in evening_class:
    print(f"{[counter]} {student_details[0] :<30} {student_details[1]}")
    counter +=1



m_sum = 0
for student_number in morning_class:
    m_sum = m_sum+ student_number[1]


monring_result = m_sum/ len(morning_class)
print(f"Average Number is Monring class is : {monring_result :.2f}")



e_sum = 0
for student_number in evening_class:
    e_sum = e_sum+ student_number[1]

evening_result = m_sum/ len(student_number)    
print(f"Average Number is Evening class is : {evening_result :.2f}")


max_score = 0
for morning_student in morning_class:
    if morning_student[1]> max_score:
        max_score = morning_student[1]

print(f"Morning class highest mark: {max_score}")


for evening_student in evening_class:
    if evening_student[1]> max_score:
        max_score = evening_student[1]

print(f"Morning class highest mark: {max_score}")


print("#"*30)
print('Failing Studnet')
print("#"*30)


failing_score = 60
for failing_student in raw_students:
    if failing_student[1] < failing_score:
        print(f"{failing_student[0] :<30} & Score is: {failing_student[1]}")
