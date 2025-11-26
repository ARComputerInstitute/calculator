def big():
    print("Least Number ")
    a=int(input("Enter Number 1st : "))
    b=int(input("Enter Number 2nd : "))
    c=int(input("Enter Number 3rd : "))
    
    if(a<b and a<c):
        print(f"The Least Of {a} , {b} , {c} = {a} ")
    elif(b<a and b<c):
        print(f"The Least Of {a} , {b} , {c} = {b} ")
    elif(c<a and c<b):
        print(f"The Least Of {a} , {b} , {c} = {c} ")
    elif(a==b and b==c):
        print("All Are Equal ")
    elif(a==b and c<a and c<b):
        print(f"The Least Of {a} , {b} , {c} = {c} ")
    elif(a==b and a<c and b<c):
        print(f"The Least Of {a} , {b} , {c} = {a} and {b} ")
    elif(a==c and b<a and b<c):
        print(f"The Least Of {a} , {b} , {c} = {b} ")    
    elif(a==c and a<b and c<b):   
        print(f"The Least Of {a} , {b} , {c} = {a} and {c} ")
    elif(b==c and a<b and a<c):
        print(f"The Least Of {a} , {b} , {c} = {a} ")
    elif(b==c and b<a and c<a):
        print(f"The Least Of {a} , {b} , {c} = {b} and {c} ")
    else:
        print("All Are Equal")
big()


def cf():
    print("Celsius Into Fahrenheit. ")
    a=float(input("Enter The Degree Celsius : "))
    b=(9/5*a)+32
    print(f"The Fahrenheit of {a} Degree Celsius = {b} ")
cf()


def k(ending="ThankYou"):
    print("For 1 in 2 string with print.")
    print("a Apple ",  end="  ")
    print("b Ball ")
    print("c Cat ")
    print("d Dog ")
    print("e Egg ")
    print("f Fish ")
    print(ending)
k()
    
    
def n():
    n=int(input("Enter A Number : "))
    t=n*(n+1)//2
    print(n,t)
n()


def b():
    
    print(" * "* 3 )
    print(" * "* 2 )
    print(" * "* 1 )    
b() 


def cm():
    print("CM into Inch .")
    a=float(input("Enter A Number : " ))
    print(f"The CM is : {a}cm")
    
    k=a/2.5
    
    print(f"The inche of {a}cm is : {k} inche ")  
cm()


def remove(word):
     return [item.replace(word," ")
 for item in g if item != word]
g=["Apple","Mango","Orange","Strawberry","Pomegranate"]

print(remove("Pine"))
g=["Apple","Mango","Orange","Strawberry","Pomegranate"]
print(g)
remove("Mango")

def rep(e,v):
     g=["Apple","Mango","Orange","Strawberry","Pomegranate"]
     print(g.remove(e))
     print(g)
     print(g.append(v))
     print(g)
rep("Orange","Grapes") 


def mt():
    a=int(input("Enter A Number You Want A Table : "))
    print(f"\t \t  -- The Multiplication Table Of {a} --\n") 
    
    for i in range (1,11):
        print(f"\t \t \t  {a} * {i} = {a*i} ")  
mt() 
















