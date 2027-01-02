marks={"ravi":70, "sita":85, "amit":60}
total_marks=0
for student, mark in marks.items():
    total_marks +=mark
    print(student,"has scored",mark,"marks")
avg_marks=total_marks/len(marks)



print(total_marks)
print(round(avg_marks,1))

