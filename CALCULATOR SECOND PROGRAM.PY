print("\t\t\t\t\t\t CALCULATOR")
print('''
      enter 1 for addition
      enter 2 for subtraction
      enter 3 for division
      enter 4 for multiply''' )
q=int(input("Enter your number :  "))
print(f"enter your number{q} choice")
if q==1:
    number_one=int(input("enter your 1 choice"))
    number_two=int(input("enter your 2"))
    print(f"addtion{number_one+number_two}")
elif q==2:
    number_one=int(input("enter your choice"))
    number_two=int(input("enter your 2"))
    print(f"subtraction{number_one-number_two}")
elif q==3:
    number_one=int(input("enter your choice"))
    number_two=int(input("enter your 2"))
    print(f"division{number_one/number_two}")
elif q==4:
    number_one=int(input("enter your choice"))
    number_two=int(input("enter your 2"))
    print(f"Multiply{number_one*number_two}")
else:
    print("Plz Again Enter Your Number")