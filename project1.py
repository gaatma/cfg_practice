
#using the split(), li = input("Enter elements separated by space: ").split()




#Store data in a list 

names = []
scores = []


#Ask user to input multiple student names and scores
for i in range(3):
    student_names = input("Hello, input your name: ")
    student_scores = (float(input("Please, input your scores: ")))


    names.append(student_names)

    scores.append(student_scores)
    
#Calculate: Average score, highest score, lowest score
#Analyse data

average = sum(scores) / len(scores)
highest = max(scores)
lowest = min(scores)


#Display results clearly

print("Average score:", average)
print("Highest score:", highest)
print("Lowest score:", lowest)

'''
for i in range(len(scores)):
    if scores[i] >= 50:
        print(names[i], "passed")
else:
    print(names[i], "failed")
'''
#pass/fail check using zip()
for name, score in zip(names, scores):
    if score >= 50:
        print(name, "Passed!")
    else:
        print(name, "Failed:)")    