#This will calculate the student attendance and everyone below 80% will get flagged and be highlighted red with the other highlighted green
import logging

logging.basicConfig(filename="attendance.log", level=logging.INFO)

red = "\033[91m"
green = "\033[92m"
reset = "\033[0m"

names = []
more_students = "yes"

while more_students == "yes" or more_students == "y":
    student = input("Enter a student name: ")
    while student == "":
        print("The name cannot be empty, please try again")
        student = input("Enter a student name: ")

    more_students = input("Add another student? (yes/no): ")
    while more_students not in ("yes", "y", "no", "n"):
        print(("Invalid, Please type yes or no (y/n)"))
        more_students = input("Add another student? (yes/no): ")


attendances = []

for i in range(len(names)):
    att1 = -1
    while att1 < 0:
        value = input("Enter the attendance for " + names[i] + ": ")

        test = value.replace(".", "", 1)
        if value == "" or value == "." or not test.isdigit():
            print("Invalid please write numbers: ")
        else:  
            num = float(value)
            if num > 100:
                print("Invalid, the number must be under 100")
            elif num < 0:
                print("Invalid, the number must be 0 or more")
            else:
                att1 = num

#     names.append(student)
#     attendances.append(att1)

# print("\nAttendance for all the students")
# file = open("Attendance_results.txt", "w")
# file.write("Attendance for all the students\n")
# for i in range(count):
#     if attendances[i] < 80:
#         print(names[i] + ":", red + str(attendances[i]) + "% FLAGGED" + reset)
#         file.write(names[i] + ": " + str(attendances[i]) + "% Flagged\n")
#     else:
#         print(names[i] + ":", green + str(attendances[i]) + "%" + reset)
#         file.write(names[i] + ": " + str(attendances[i]) + "%\n")

# file.close()
# logging.info("saved the results for " + str(count) + " students")
# print("\nsaved to attendance_results.txt") 

