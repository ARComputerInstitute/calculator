a=int(input("Enter A Current Hour :  "))

if(a>=0 and a<=6):
    print("It Is A Sleeping Time.")
elif(a>=6 and a<=8):
    print("It Is A Get Up And Ready Time For School.")
elif(a>=8 and a<=14):
    print("It Is A School Time.")
elif(a>=14 and a<=18):
    print("It Is A Lunch And Break Time.")
elif(a>=18 and a<=20):
    print("It Is A Learning Time.")
elif(a>=20 and a<=21):
    print("It IS A Dinner Time")
elif(a>=21):
    print("It Is A Learning And Then Sleeping time.")
elif(a>=24):
    print("It IS Not A Time.")
else:
    print("It IS Not a Time. ") 
    
    
    

