import random
choice=("snake","water","Gun")
result=["Draw","Computer Win","Player Win","Computer Win","Player Win","Draw","Player Win","Computer Win","Draw",]
print("Sanake Water Gun Game")
print("0:- Snake","1:- Water","2:-Gun")
p=int(input("select any One Number (0,1,2) :-"))
Computer=random.randint(0,2)
print("User Choice : ",choice[p])
print("Computer Choice : ",choice[Computer])
index=p*3+Computer
print("Result",result[index])