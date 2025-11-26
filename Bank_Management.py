name=input("Enter Your Name : ")
def authentication():
    while True:
        l=10000
        pinn=9999
        pin=int(input("Enter Your Pin : "))
        if pin==pinn:
            print("Correct! Password.")            
            print(" \nChoose 1 For Deposit. \nChoose 2 For withdraw. \nChoose 3 For Check Balance.")
            j=int(input("Enter Any Of These Number For Proceed : "))  
            if j==1:
                print("You Entered 1:")
                b=int(input("Enter Amount You Want To Deposit : "))
                print("You Deposited {b} Rupees")
                print(f"Now, Your Bank Balance is {b+l} Rupees.")  
            elif j==2:
                print("You Entered 2:")
                b=int(input("Enter Amount You Want To Withdraw : "))
                print(f"You Withdraw {b} Rupees")
                print(f"Now, Your Bank Balance is {l-b} Rupees.")  
            elif j==3:
                print("You Entered 3:")
                print("Your Bank Balance is 10,000 Rupees.")
                break
                exit
            else:
                print("This Is Not Our Criteria.")
                break 
        else:
             print("Incorrct! Password. Try Again.")
    else:
        exit

            
             
authentication()
