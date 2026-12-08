#This will calculate the student attendance and everyone below 80% will get flagged and be highlighted red with the other highlighted green

red = "\033[91m"
green = "\033[92m"
reset = "\033[0m"

# name1 = input("Enter the first student's name: ")
# while name1 == "":
#     print("Name cannot be empty")
#     name1 = input("Enter the first student's name: ")

count = 0
while count < 1 or count > 31:
    student_count = input("How many students are there (1-31): ")
    if not student_count.isdigit():
        print("Invalid, Please write numbers")
    else:
        num_count = int(student_count)
        if num_count < 1:
            print("Invalid, There must be at least 1 student")
        elif num_count >31:
            print("Invalid, There must be less than 100 students")
        else:
            count = num_count

for i in range(count):
    student = input("Enter the name for the student " + str(i + 1) + ": ")
    while student == "":
        print("Name cannot be empty, Please try again")
        student = input("Enter the name for the student " + str(i + 1) + ": ")

# att1 = -1
# while att1 <0:
#     value = input("Enter the attendance for " + name1 + ": ")

#     test = value.replace(".", "", 1)
#     if value == "" or value == "." or not test.isdigit():
#         print("Invalid please write numbers: ")
#     else:
#         num = float(value)
#         if num > 100:
#              print("Invalid, the number must be under 100")
#         elif num < 0:
#             print("Invlaid, the number must be 0 or more")
#         else:
#                 att1 = num

# name2 = input("Enter the second student's name: ")
# while name1 == "":
#     print("Name cannot be empty")
#     name1 = input("Enter the second student's name: ")

# att2 = -1
# while att2 < 0:
#     value = input("Enter the attendance for " + name2 + ": ")

#     test = value.replace(".", "", 1)
#     if value == "" or value == "." or not test.isdigit():
#             print("Invalid please write numbers")
#     else:
#         num = float(value)
#         if num > 100:
#             print("invalud, must be under 100")
#         elif num < 0:
#             print("Invalid, the number must be 0 or more")
#         else:
#             att2 = num

# print("Attendance for both students")

# if att1 < 80:
#     print(name1 + ":", red + str(att1) + "% FLAGGED" + reset)
# else:
#     print(name1 + ":", green + str(att1) + "%" + reset)

# if att2 < 80:
#   print(name2 + ":", red + str(att2) + "% FLAGGED" + reset)
# else:
#     print(name2 + ":", green + str(att2) + "%" + reset)