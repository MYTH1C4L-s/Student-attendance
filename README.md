#This will calculate the student attendance and everyone below 80% will get flagged and be highlighted red with the other highlighted green

red = "\033[91m"
green = "\033[92m"
reset = "\033[0m"

name1 = input("Enter the first student's name: ")
while name1 == "":
    print("Name cannot be empty")
    name1 = input("Enter the first student's name: ")

att1 = -1
while att1 <0:
    value = input("Enter the attendance for " + name1 + ": ")

    test = value.replace(".", "", 1)
    if value == "" or value == "." or not test.isdigit():
        print("Invalid please write numbers: ")
    else:
        num = float(value)
        if num > 100:
             print("Invalid, the number must be under 100")
        elif num < 0:
            print("Invlaid, the number must be 0 or more")
        else:
                att1 = num

name2 = input("Enter the second student's name: ")
while name1 == "":
    print("Name cannot be empty")
    name1 = input("Enter the second student's name: ")

att2 = -1
while att2 < 0:
    value = input("Enter the attendance for " + name2 + ": ")

    test = value.replace(".", "", 1)
    if value == "" or value == "." or not test.isdigit():
            print("Invalid please write numbers")
    else:
        num = float(value)
        if num > 100:
            print("invalud, must be under 100")
        elif num < 0:
            print("Invalid, the number must be 0 or mire")
        else:
            att2 = num

print("Attendance for both students")

if att1 < 80:
    print(name1 + ":", red + str(att1) + "% FLAGGED" + reset)
else:
    print(name1 + ":", green + str(att1) + "%" + reset)

if att2 < 80:
  print(name2 + ":", red + str(att2) + "% FLAGGED" + reset)
else:
    print(name2 + ":", green + str(att2) + "%" + reset)