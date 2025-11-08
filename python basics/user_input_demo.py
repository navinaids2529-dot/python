answer=input("is this number forty three? yes or no:")
no=int(answer)
print(no)
is_number=no==43
if is_number:
    print("ok.correct number")
else:
    print("enter the correct number")

name=input("enter your name:")
print("my name is"+name+"!")

age=int(input("enter your age:"))
print("your age will be",age+1,"next year")

price=float(input("enter your price:"))
discount=price*0.1
print("your discount will be",discount,"%")

answer=int(input("are you a student:"))
is_student=answer==1
if is_student:
    print("student is ok")
else:
    print("student is not ok")

