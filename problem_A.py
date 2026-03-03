
students = [
    (101, [80, 75, 90]),
    (102, [60, 70, 65]),
    (103, [88, 92, 85]),
    (104, [50, 55, 60])
]

def calculate_averages(student_list):
    averages ={}

    for student_id,marks in student_list:
        avg = round(sum(marks) / len(marks),2)
        averages[student_id] = avg
    return averages
def find_topper(averages_dict):
    topper_id = max(averages_dict,key=averages_dict.get)
    return topper_id

average_dict = calculate_averages(students)
topper = find_topper(average_dict)

print("Student Averages: ",average_dict)
print("Topper ID: ",topper)
