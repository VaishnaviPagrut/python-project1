def checkResult(name, marks):
    if marks >= 90:
        print(name, "is pass", marks)
    elif marks >=60:
        print(name, "is average", marks)
    else:
        print(name, "is fail", marks)

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter your name: ")
    m1 = int(input("Enter marks of subject 1: "))
    m2 = int(input("Enter marks of subject 2:"))
    m3 = int(input("Enter marks of subject 3: "))

    avg = (m1 + m2 + m3) / 3
    checkResult(name , avg)