exam_results = [
    {"student_name": "Анна", "score": 91},
    {"student_name": "Богдан", "score": 58},
    {"student_name": "Вікторія", "score": 75},
    {"student_name": "Григорій", "score": 45}
]
passing_score = 60

#Варіант 1
for student in exam_results:
    if student["score"] >= passing_score:
        student["passed"] = True
    else:
        student["passed"] = False

#Варіант 2
for student in exam_results:
    student["passed"] = student["score"] >= passing_score
print(exam_results)