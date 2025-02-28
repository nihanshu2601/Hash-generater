import E1,E2

#custome exception
class Invalid(Exception):
    pass


class User:
    #INITAILIZE USER WITH ID AND PASSWORD STORE IN HASHFORM
    def __init__(self,n):
        self.dict1 = {}
        for i in range(n):
            id=input("Enter your id:")
            password=input("Enter your password:")
            pass1=E1.enc1(password)
            pass2=E2.enc2(pass1)
            self.dict1.setdefault(id,pass2)
        self.dict_user={}
        self.counter=0
        self.menu()

    #login and for the manu
    def menu(self):
        print()
        print("--------Welcome to our page--------")
        if self.counter==0:
            print("for login")
            id1=input("Enter Your id :")
            password=input("Enter your password :")
            pass1=E1.enc1(password)
            pass2=E2.enc2(pass1)
            for i,j in self.dict1.items():
                if i==id1 and j==pass2:
                    self.counter=1
                    self.menu()
            try:   
                if self.counter==0:
                    raise Invalid("Invalid id pass enter")
            except Invalid as e:
                print(e)
        
        print("Enter 1 for enter new user.")
        print("Enter 2 for enter delete user.")
        print("Enter 3 for enter user password.")
        print("Enter 4 for enter user details.")
        choice=int(input("Enter your choice:"))
        if choice==1:
            self.new()
        elif choice==2:
            self.delt()
        elif choice==3:
            self.update()
        elif choice==4:
            self.display()
        else:
            print("Invalid choice")
    #add new user
    def new(self):
        id1=input("Enter Your id:")
        password=input("Enter your password:")
        pass1=E1.enc1(password)
        pass2=E2.enc2(pass1)
        self.dict_user.setdefault(id1,pass2)
        self.menu()

    #delete user
    def delt(self):
        print("Deleting user by their id")
        id1=input("Enter your id:")
        self.dict_user.pop(id1,None)
        print("sussfully deleted")

    #UPDATE THE PASSWORD
    def update(self):
        cou=0
        id=input("Enter your id: ")
        old_pass=input("Enter your old pass:")
        old_pass=E1.enc1(old_pass)
        old_pass=E2.enc2(old_pass)
        for i,j in self.dict_user.items():
            if i==id and j==old_pass:
                new_pass=input("Enter your new pass:")
                new_pass=E1.enc1(new_pass)
                new_pass=E2.enc2(new_pass)
                self.dict_user[i]=new_pass
                cou=1
        if cou==0:
            print("invalid id pass")
        self.menu()
    #DISPLAY 
    def display(self):
        print(f"admin details: {self.dict1}")
        print(f"user details: {self.dict_user}")
        self.menu()

user1=User(1)