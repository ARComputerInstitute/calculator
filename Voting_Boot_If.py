print("Are You Eligible For Voting.")
print("Come! Come ! And Try It .")
k=int(input("Enter Your Present Age : "))
Party_A = "Water"
Party_B = "Fire"
Party_C = "Grass"

if(k>=18):
    print("Congraculation!!!!!! You Are Eligible For Vote Criteria. ")
    print("Now Decide The Ruler For Rule The Country ")
    print(f"{Party_A},{Party_B},{Party_C}")
    x=input("Now which Type You Are Choosing : ")
    print("Thank You For Vote And GO For Your Destruction.")
    
elif(k<18):
    print("What Are you Doing!!")
    print("This Age IS Not For Voting.")
elif(k>70):
    print("Oh!! You Are Aged , Your Vote Is Not Required.")
    print("Stay Care! And Prepare For Death . You Are At Time.")
else:
    print("Sorry!!! You Are Not Eligible For Vote Criteria. ")
    print("Go And Play With Toys")
    print("You Do Not Have Right to Vote")
    
        