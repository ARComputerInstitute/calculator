library=[]

def Admin_Panal():
    user="zexlash"
    passs=7840
    while True:
        username=input("Enter Your Username : ")
        password=int(input("Enter Your Password : "))
        
        if user==username and passs==password:
            print("Login Successfully !!")
            def menu():
                print('''>>>---Menu---<<<
                    1. View Books.
                    2. Add Books.
                    3. Borrow Books.
                    4. Exit.''')
                choice=int(input("Enter Your Choice : "))
                if choice==1:
                    view_book()
                elif choice==2:
                    add_books()
                elif choice==3:
                    borrow_books()
                elif choice==4:
                    exit()
                else:
                    print("Wrong Choice,Not Available .")
            menu()
            break
                    
        else:
            print("Invalid Username And Password !")

def add_books():
    Title=input("Enter The Title Name : ")
    Author=input("Enter The Author Name : ")
    Subject=input("Enter The Subject Of The Books : ")
    Book_Id=input("Enter The Book Id : ")

    library.append({"Title":Title,"Author":Author,"Subject":Subject,"Book_Id":Book_Id})
    print(library)
    print(f"Book '{Title}' added Successfully . ")
    exit

def borrow_books():
    Title=input("Enter The Title Name : ")
    Author=input("Enter The Author Name : ")
    Subject=input("Enter The Subject Of The Books : ")
    Book_Id=input("Enter The Book Id : ")

    print(f"Book '{Title}' Borrowed Successfully . ")
    exit

def view_book():
    print("The Total Number Of Books Are : 21435")
    exit

def exit():
    exit

        
    
Admin_Panal()

        
   
    
