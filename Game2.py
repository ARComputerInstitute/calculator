import random
choice=("stone","scissor","Paper")
result=["Draw","Player Win","Computer Win","draw","Computer Win","Player Win","computer Win","Draw","Pleyer Win"]
print("waterGame")
print("0:- Stone","1:- paper","2:-scissor")
p=int(input("select any One Number (0,1,2) :-"))
Computer=random.randint(0,2)
print("User Choice : ",choice[p])
print("Computer Choice : ",choice[Computer])
index=p*3+Computer
print("Result",result[index])