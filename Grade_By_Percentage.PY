print("Grade A = 90% - 100%")
print("Grade B = 70% - 90%")
print("Grade C = 60% - 70%")
print("Grade D = 45% - 60%")
print("Grade E = 33% - 45%")
print("Grade F = 0% - 33%")
a=int(input("Write Your Percentage For To Know Your Grade : "))
if(a<=100 and a>90):
    print("Grade A")
elif(a<=90 and a>70):
    print("Grade B")
elif(a<=70 and a>60):
    print("Grade B")
elif(a<=60 and a>45):
    print("Grade D")
elif(a<=45 and a>33):
    print("Grade E")
elif(a<=33 and a>0):
    print("Grade F")
elif(a<0):
    print("Non-Possible Percentage.")
elif(a>100):
    print("Non-Possible Percentage.")
else:
    print("Done.")
