print(" \t\tCalaculator")
print('''
 Enter 1 for Additions 
 Enter 2 for subtraction
 Enter 3 for Multiply
 Enter 4 for Division  ''')
q=float(input("Enter your Choice  : "))
print(f"You choose {q} ......")

if (q==1):
    print('''
          Enter 1 for additons 2 digit
          Enter 2 for additons 3 digit
          Enter 3 for additons 4 digit''')
    add=int(input("Enter Number choice : "))
    if add==1:
        Number_One=float(input("Enter First Number :"))
        Number_two=float(input("Enter Second Number :"))
        print(f"Your choice is Addition\n the sum of {Number_One}+{Number_two}={Number_One+Number_two}")
    elif add==2:
        Number_One=float(input("Enter First Number :"))
        Number_two=float(input("Enter Second Number :"))
        Number_three=float(input("Enter third number :"))
        print(f"Your choice is Addition\n the sum of {Number_One}+{Number_two}+{Number_three}={Number_three+Number_One+Number_two}")
    elif add==3:
        Number_One=float(input("Enter First Number :"))
        Number_two=float(input("Enter Second Number :"))
        Number_three=float(input("Enter third number :"))
        Number_four= float(input("Enter four number :"))
        print(f"Your choice is Addition\n the sum of {Number_One}+{Number_two}+{Number_three}+{Number_four}={Number_three+Number_One+Number_two+Number_four}")
    else:
        print("Wrong Selection")

elif (q==2):
    print('''
          Enter 1 for subtraction 2 digit
          Enter 2 for subtraction 3 digit
          Enter 3 for subtraction 4 digit''')
    sub=int(input("Enter Number choice : "))
    Number_One=float(input("Enter First Number :"))
    Number_two=float(input("Enter Second Number :"))
    print(f"Your choice is Subtraction\n the sub of {Number_One}-{Number_two}={Number_One-Number_two}")
elif (q==3):
    Number_One=float(input("Enter First Number :"))
    Number_two=float(input("Enter Second Number :"))
    print(f"Your choice is Multiply\n the Multiply of {Number_One}*{Number_two}={Number_One*Number_two}")
elif (q==4):
    Number_One=float(input("Enter First Number :"))
    Number_two=float(input("Enter Second Number :"))
    print(f"Your choice is Division\n the Division of {Number_One}/{Number_two}={Number_One/Number_two}")
else:
    print("Choice is wrong plz again run your program")