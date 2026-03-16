#Task 35

name= input("enter your name for job eligibility: ")
age=int(input("enter your age: "))
height=int(input("enter your height: "))
weight=int(input("enter your weight: "))

if (age>=18):
    if(height>=160):
        if(weight>=60):
            print(name, "congrats you are selected")
        else:
            print(name, "Sorry you are rejected")    
    else: 
        print(name, "Sorry you are rejected")
else:
    print(name, "Sorry you are rejected")

#Task36

name= input("enter your name for admission: ")
age=int(input("enter your age: "))
mark=int(input("enter your marks: "))

if(age>=17 and mark>=60):
    print(name, "Congrats, admission successful")
else:
    print(name, "Sorry, admission not successful")

#Task37

name= input("enter your name for sports selection: ")
age=int(input("enter your age: "))
height=int(input("enter your height: "))
weight=int(input("enter your weight: "))

if (age>=16):
    if(height>=50):
        if(weight>=60):
            print(name, "congrats you are selected")
        else:
            print(name, "your weight is not eligible")    
    else: 
        print(name, "Sorry your height is not eligible")
else:
    print(name, "Sorry your age is not eligible")

