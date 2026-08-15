score  = {
    "id1" :{"Name": "Victor", "Math":90, "science": 96, "Swahili": 85,},
    "id2" :{"Name": "Jane", "Math":40, "science": 50, "Swahili": 30,},
    "id3": {"Name": "Emily", "Math":96, "science": 72, "Swahili": 85,},
    "id4" :{"Name": "Clyde", "Math":50, "science": 86, "Swahili": 79}
}

for scores in score.values():
    total = scores["Math"] + scores["science"] + scores["Swahili"]
    average = total / 3
    print("The total score for student " + scores["Name"] + " are", total,"and the avarage score is ", average)

top_student  = max(score.items())
bottom_student = min(score.items())

print("The top student is", top_student)
print("The bottom student is", bottom_student)


print("")
print("===================================Final report=========================================")
print("The top student:  ",  top_student)
print("The bottom student: ", bottom_student)
student = input("Enter student Id here to get their scores: ")
print(score.get(student, "Student not found"))
print("==========================================================================================")