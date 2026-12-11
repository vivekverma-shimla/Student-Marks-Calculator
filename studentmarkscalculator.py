name=input("Enter Student Name:")
english=int(input("Enter English Marks:"))
python=int(input("Enter Python Marks:"))
maths=int(input("Enter Maths Marks:"))
physics=int(input("Enter Physics Marks:"))
science=int(input("Enter Science Marks:"))
totalmarks = english+python+maths+physics+science
percentage= totalmarks /500*500
if percentage >=90:
    grade="A+"
if percentage >=80:
    grade="A"
if percentage >=70:
    grade="B" 
if percentage >=60:
    grade="C"
if percentage >= 40:
    grade="D"
else:
    grade="F"

if (english >= 33 and python >= 33 and 
    maths >= 33 and physics >= 33 and science >=33 and
    science >= 33):
    result="PASS"
else:
    result="FAIL"
print("final result")
print("Student name:", name)
print("Total marks:", totalmarks,"/500")
print("Percentage:", percentage, "%")
print("Grade:", grade)
print("Result:", result)