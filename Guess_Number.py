import random
print("Welcome to the float")
print("Think any number between (): ")
secret_number=random.randint(1,100)
attempts=1
while True:
    guess=int(input("Enter your guess: "))
    attempts+=1
    if guess<secret_number:
       print("Entered number is too low")
    elif guess>secret_number:
       print("Entered number is too high");
    else:
       print(f"Congratulation you win !!! {attempts} attempts")
       break
       
    

       


