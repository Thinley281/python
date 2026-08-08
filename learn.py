"""Description
Create a student grading system using Python that has the following functionalities:
1. Entering the Grades of a student
2. Removing a student from the system
3. Calculating the average grades of students
The user should be able to select whether he/she wants to remove a student, enter grades for a
student or find the average grades.
Also, perform the following as part of this project:
•	There should be a log-in system to allow only admin access to the grading system.
•	Make sure you use dictionaries and lists for storing student’s data.
•	Use Python functions as much as you can"""

import statistics
#admin={"admin": "admin123", "user1": "password1", "user2": "password2"}
studentdict={"sonam": [89, 90], "dorji": [78, 80], "tashi": [67, 70], "pema": [56, 60]}
def studentGrade():
    studentname=input("Enter student name: ")
    gradetoenter=input("grade to enter: ")
    if studentname in studentdict:
        print("Student found")
        studentdict[studentname].append(float(gradetoenter))
    else:
        print("Student not found")
    print(studentdict)

def removeStudent():
    studentname=input("Enter student name to remove: ")
    if studentname in studentdict:
        print("Student found")
        del studentdict[studentname]
    else:
        print("Student not found")
    print(studentdict)
def calculateAverage():
    studentname=input("Enter student name to calculate average: ")
    if studentname in studentdict:
        print("Student found")
        average=statistics.mean(studentdict[studentname])
        print(f"Average grade for {studentname} is: {average}")
    else:
        print("Student not found")

       
def main():
    print("""Welcome to the student grade management system""")
grade=input("Enter where to change ? and what you what to do? (A, B, C, D): ")

if grade=="A":
    studentGrade()
elif grade=="B":
    removeStudent()
elif grade=="C":
    calculateAverage()
elif grade=="D":
    exit()
#login=input("username:  ")
#password=input("password:  ")

#if login in admin:
 #   if admin[login]==password:
  #      print("Login successful")
   #     while True:
main() 
    #else:
     #   print("Invalid login credentials")
#else:
 #   print("Invalid login credentials")
 
