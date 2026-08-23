<<<<<<< HEAD
student={}

while True:
    print("\n1.add student")
    print("2.view student")
    print("3.check the result")  
    print("4.exit")

    choice=input("enter your choice:")

#this section means you are adding student and their marks
    if choice =="1":
        name=input("enter student name: ")
        marks=int(input(" and also mention their marks here: "))
        student[name]=marks
        print("student and it marks are succefull added!")

#this section is for the view the student and marks 
    elif choice == "2":
        if not student:

            print("not such student here")
        else:
            for name , marks in student.items():
                print (f"{name} and this his {marks}")


    #now this code is for the check the result 

    elif choice =="3":
        name = input("enter name :")
        if name in student:
            marks = student[name]
            if marks>=40:
                print("pass")
            else:
                print("fail")
        else:
            print("student not found!!")

    elif choice =="4":
        print("exiting....")
        break
    else:
        print ("you are trying wrong no. check please")




=======
student={}

while True:
    print("\n1.add student")
    print("2.view student")
    print("3.check the result")  
    print("4.exit")

    choice=input("enter your choice:")

#this section means you are adding student and their marks
    if choice =="1":
        name=input("enter student name: ")
        marks=int(input(" and also mention their marks here: "))
        student[name]=marks
        print("student and it marks are succefull added!")

#this section is for the view the student and marks 
    elif choice == "2":
        if not student:

            print("not such student here")
        else:
            for name , marks in student.items():
                print (f"{name} and this his {marks}")


    #now this code is for the check the result 

    elif choice =="3":
        name = input("enter name :")
        if name in student:
            marks = student[name]
            if marks>=40:
                print("pass")
            else:
                print("fail")
        else:
            print("student not found!!")

    elif choice =="4":
        print("exiting....")
        break
    else:
        print ("you are trying wrong no. check please")




>>>>>>> b6894c3 (add main file)
