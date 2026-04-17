import copy

students = {
    "Alice": {
        "age": 14,
        "grades": {
            "math": 85,
            "english": 78,
            "science": 92
        }
    },
    "Bob": {
        "age": 15,
        "grades": {
            "math": 90,
            "english": 88,
            "science": 75
        }
    },
    "Charlie": {
        "age": 14,
        "grades": {
            "math": 70,
            "english": 80,
            "science": 65
        }
    }
}

students["Alice"]["grades"]["history"] = 88
students["Bob"]["grades"]["history"] = 76
students["Charlie"]["grades"]["history"] = 90

students["Bob"]["grades"]["science"] = 82

student_with_highest_average_score = ""
highest_average_score = 0

CUTOFF_MARK = 70

for key, value in students.items(): # 0(n**2)
    sum_of_grade = 0;
    count = 1;

    for grade in value["grades"].values():
        sum_of_grade += grade
        count += 1;
    
    average_score = sum_of_grade / count;

    if average_score > highest_average_score:
        student_with_highest_average_score = key
        highest_average_score = average_score

    print(f"{key} average score: {average_score}")


# Remove any subject less than 70

old_students = copy.deepcopy(students)

for key, value in old_students.items():
    for course, grade in value["grades"].items():
        if grade < CUTOFF_MARK:
            students[key]["grades"].pop(course)

print(students)

# print(f"Student with highest average score is : {student_with_highest_average_score}")
