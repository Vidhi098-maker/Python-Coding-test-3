grades_book = {}
subjects_offered = set()
GRADE_BOUNDS = (("A",80),("B",60),("C",40))

n = int(input("Enter number of students: "))
for i in range(n):
    name = input("Enter student name: ")

    subj = input("Enter student's favourite subject: ")
    subjects_offered.add(subj)

    raw_scores = input("Enter last 3 test scores each with a space: ").split()
    marks_list = list(map(lambda x: float(x),raw_scores))


    grades_book[name] = marks_list

averages = {}
for name, marks in grades_book.items():
    averages[name] = round(sum(marks)/len(marks),2)

class_avg = round(sum(averages.values())/len(averages))
print("Student averages: ", averages)
print("Class average: ", class_avg)

top_student = max(averages,key=averages.get)
print("Top scorer: ",top_student,"with",averages[top_student])

bottom_student = min(averages,key=averages.get)
print("Worst scorer: ",bottom_student, "with",averages[bottom_student])

honor_roll = list(filter(lambda name: averages[name] >= 80,averages))
print("Honour roll: ",honor_roll)
print("Unique subejcts: ",subjects_offered)