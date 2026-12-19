def passed_student(names,scores):
    for i in range(len(names)):
        if scores[i] >=50:
            print(names[i], scores[i])