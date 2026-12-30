class New:
    x=10
    def display(self):
        print('hello python')

obj=New()
obj.display()
print(obj.x)


class NewClass:
    def __init__(self): # type: ignore
       print("Constructor always execute first")
    def show(self):
        print('Welcome to class level programming')
obj=NewClass()
#print(obj)
obj.show()
obj1=NewClass()


# #parametrized constructor
# class Hod:
#     def __init__(self,name,mobile_no,email_id):
#         self.name = name
#         self.email=email.id
#         self.mobileno= mobile_no

#     def show(self)
#         print('name=',self.name)
#         print('age=',self.email)
#         print('rollno=',self.mobileno)
# obj=Hod('Arjun',202020,"masterjha@gmail.com")
# obj.show()

#instance variable
class New:
    def __init__(self):
        self.a=10
obj1=New()
obj2=New()
obj3=New()
obj1.a=20
obj2.a=30
print(obj1.a)
print(obj2.a)
print(obj3.a)

class New:
    a=10
    def __init__(self):
        self.name="suhani"
obj1=New()
obj2=New()
obj3=New()
New.a=50
print(obj1.a)
print(obj2.a)
print(obj3.a)


class College:
    collegename="Modern College"
    def __init__(self):
        self.studentname="suhani"
principal=College()
teacher=College()
accountant=College()
print("principal=",principal.collegename,"....",principal.studentname)
print("teacher=",teacher.collegename,"....",teacher.studentname)
print("accountant=",accountant.collegename,"....",accountant.studentname)
College.collegename="HBD"
principal.studentname="Ashish"
print("principal=",principal.collegename,"....",principal.studentname)
print("teacher=",teacher.collegename,"....",teacher.studentname)
print("accountant=",accountant.collegename,"....",accountant.studentname)


## static method===============
class Student:
    @staticmethod
    def get_personal_detail(firstname,lastname):
        print("your personal detail=",firstname,lastname)
    @staticmethod
    def contact_detail(mobile_no,rollno):
        print("your contact detail=",mobile_no,rollno)
Student.get_personal_detail("suhani","budhlani")
Student.contact_detail(5456758331,1001)



class Student:
    def __init__(self): #constructor        
        self.s_name="suhani"
        self.s_rollno = 101
    def getdata(self):
        self.s_mb = 282828282828
obj = Student()
obj.getdata()
del obj.s_mb
obj.s_branch = "CS"  #adding instance variable by using object
print(obj.__dict__)

#WAP to return multiple value at a time
def arithmetic(val1,val2):
    add=val_1 + val_2
    sub=val_1 - val_2
    mul=val_1 * val_2
    div=val_1 /val_2

    return add,sub,mul,div
val_1=int(input("Enter Value 1:"))
val_2=int(input("Enter value 2:"))
#print(arithmetic(val_1,val_2))#calling function
result=arithmetic(val_1,val_2)
print("Arithmetic result=",result)


# #POSITIONAL ARGUMENT
# def information(firstname,lastname):
#     print(firstname)
#     print(lastname)
# information('suhani','budhlani')

#KEYWORD ARGUMENT
# def information(firstname,lastname):
#     print(firstname)
#     print(lastname)
# firstname='suhani'
# lastname='budhlani'
# information(firstname,lastname)

#DEFAULT ARGUMENT
def cityName(city='nashik'):
    print(city)
cityName('Mumbai')
cityName('Pune')
cityName()

#Variable length argument
def cityNames(*name):
    print(name)
cityNames('Pune','Nagpur','Delhi','Mumbai')

#WAP to enter day name and check it is weekend or working day
day=input("Enter a day")
if day=="Saturday" and i=="Sunday" or day=='SATURDAY' or day=='sunday':
        print("weekend")
else:
        print("Working day")


#WAP for change calculation with respect to total amount
Amount=int(input("Please Enter Amount For Withdraw:"))
print("100 notes=",Amount//100)
print("50 notes=",(Amount%100)//50)
print("20 notes=",((Amount%100)%50)//20)
print("10 notes=",(((Amount%100)%50)%20)//10)
print("5 notes=",((((Amount%100)%50)%20)%10)//5)
print("2 coin=",(((((Amount%100)%50)%20)%10)%5)//2)
print("1 coin=",((((((Amount%100)%50)%20)%10)%5)%2)//1)


s="Python is a High level Programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())


#WAP to accept any one character and check that entered character is upper case,lower case,digit,special symbol and according to that display proper message







      