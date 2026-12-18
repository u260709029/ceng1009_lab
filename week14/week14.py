# infile = open('studentdata.txt', 'r')
#
# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = values[1:]
#     total = 0
#     for score in scores:
#         total += int(score)
#     average = total / len(scores)
#     print(name,"average:", average,"\n","max:", max(scores),"min:", min(scores))
#
# infile.close()

# import turtle
# wn = turtle.Screen()
# alex = turtle.Turtle()
# mystery = open("mystery.txt","r")
# for line in mystery:
#     line = line.split()
#     if line[0] == "UP":
#         alex.penup()
#     elif line[0] == "DOWN":
#         alex.pendown()
#     else:
#         alex.goto(int(line[0]),int(line[1]))
# wn.exitonclick()

# numW = open("numW.txt","w")
# for i in range(5):
#     num = input("Enter a number:")
#     numW.write(num)
#     numW.write("\n")
# numW.close()
# numW = open("numW.txt","r")
# sum = 0
# for line in numW:
#     line = line.split()
#     sum += int(line[0])
# print("The sum is:",sum)

# def howManyPython(file):
#     pythonNum = 0
#     alphabet = "abcdefghijklmnopqrstuvwxyz"
#     for line in file:
#         line = line.split()
#         for word in line:
#             word = word.lower()
#             newWord = ""
#             for letter in word:
#                 if letter in alphabet:
#                     newWord += letter
#             if newWord == "python":
#                 pythonNum += 1
#     return pythonNum
# python = open("python_text.txt", "r")
# num = howManyPython(python)
# print("There are", num, "words of python")
# python.close()

# students = open('students.txt', 'r')
# students_list = []
# for line in students:
#     line = line.split()
#     students_list.append(line[0])
# students.close()
# students_list.sort()
# sortedStudents = open('sorted_students.txt', 'w')
# for student in students_list:
#     sortedStudents.write(student)
#     sortedStudents.write('\n')
# sortedStudents.close()

# def remove_blank_lines(source,destination):
#     for line in source:
#         if line.strip():
#             destination.write(line)
# messy = open("messy.txt","r")
# organized = open("organized.txt","w")
# remove_blank_lines(messy,organized)
# messy.close()
# organized.close()

def filter_even(filename):
    for line in filename:
        line = line.split()
        for i in line:
            if int(i) % 2 == 0:
                print(i)
values = open("values.txt","r")
filter_even(values)
values.close()
