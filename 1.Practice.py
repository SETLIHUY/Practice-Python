# /*===============================*\
#   Topic: Student Grade Calculator
# \*===============================*/

# Concept: Variables, Input, If / Elif / Else, Operators

print("="*10,"Student Grade Calculator","="*10)
#1.Input ឈ្មោះសិស្ស។
nameStudent = input("Enter name student: ")
#2.Input ពិន្ទុចំនួន 3 មុខវិជ្ជា។
scorePython = float(input("Enter Python score: "))
scoreCpp = float(input("Enter C++ score: "))
scoreDatabase = float(input("Enter Database score: "))
print("="*46,"\n")
# 3. ឆែកពិន្ទុភ្លាមៗ បើតិចជាង 0 ឬលើស 100 ឱ្យបង្ហាញ Invalid Score
if not (0 <= scorePython <= 100 and 0 <= scoreCpp <= 100 and 0 <= scoreDatabase <= 100):
    print("Invalid Score! Please enter scores between 0 and 100.")
    exit()
#4.Calculate Total Score។
totalScore = scorePython + scoreCpp + scoreDatabase
#5.Calculate Average Score។
averageScore = totalScore / 3
#6.កំណត់ Grade តាមពិន្ទុមធ្យម៖
if averageScore >= 90:
    grade = "A"
elif averageScore >= 80:
    grade = "B"
elif averageScore >= 70:
    grade = "C"
elif averageScore >= 60:
    grade = "D"
elif averageScore >= 50:
    grade = "E"
else:
    grade = "F"
#7.បើ Average >= 50 បង្ហាញ Pass and Average < 50 បង្ហាញ Fail
if averageScore >= 50:
    status = "Pass"
else:
    status = "Fail"

#8.Display Result
print("="*15,"STUDENT RESULT","="*15)
print(f"Name: {nameStudent}")
print(f"Total Score: {totalScore:.2f}")
print(f"Average: {averageScore:.2f}")
print(f"Grade: {grade}")
print(f"Status: {status}")
print("="*46)