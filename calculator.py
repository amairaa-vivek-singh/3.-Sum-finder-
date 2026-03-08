a=int(input("Enter first number :"))
b=int(input("Enter second number :"))
print("press 1 for addition \n press 2 for substraction \n press 3 to multiplly\n press 4 for division")
while True :
    choice=int(input("Enter your choice "))
    add=a+b
    sub=a-b
    mul=a*b
    div=a/b
    if (choice== 1):
        print("addition = ",add)
    elif (choice == 2):
        print("substraction = ",sub)
    elif (choice == 3):
        print("Multipliication =",mul)
    elif (choice == 4):
        print("division =",div)
    else:
        print("enter a valid option") 
    next_calculation = input("Let's do next calculaion? (yes/no):")
    if(next_calculation == "no"):
        break