#in python method overloading is not possible
#if we are trying to declare multiple methods with same name and different number of arguments the python will always consider only last method
# class Arithmetic:
#     def add(self,a):
#         print(a)
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)
# obj=Arithmetic()
# obj.add(10)
# obj.add(10,20)
# obj.add(10,20,30)  #showing error coz it will only consider last method

#constructor overloading
# class Arithmetic:
#     def __init__(self):
#         print("There is no argument")
#     def __init__(self,a):
#         print("passing one argument")
#     def __init__(self,a,b):
#         print("passing two arguments")
# obj=Arithmetic()
# obj=Arithmetic(10)
# obj=Arithmetic(10,20)

# class Deposit:
#     def __init__(self,cash):
#         self.cash = cash
# d1=Deposit(1000)# d1 will create seperate memory
# d2=Deposit(2000)# d2 will create seperate memory
# print(d1+d2)

#magic method available for every operator to overload any operator
# we have to override that method in our class.the __Add__ method is a magic method which gets called when we add two numbers
### using the + operator
# class Deposit:
#     def __init__(self,cash):
#         self.cash=cash
#     def __add__(self,other):
#         return self.cash+other.cash
# d1=Deposit(1000)
# d2= Deposit(2000)
# print("Total cash dep
# deposit amount=",d1+d2)


# print('Subject Marks:')
# phy = 50
# chem = 60
# math = 70
# print("physics={} chemistry={} Math={}".format(phy,chem,math))
# print("physics={0} chemistry={1} Math={2}".format(phy,chem,math))
# print("physics={x} chemistry={y} Math={z}".format(x=phy,y=chem,z=math))
# total=phy+chem+math
# print("Total Marks",f"{total}")
# print("Roll No.=","7".zfill(4))


# def customers(ProductTypes,numK,prices):
#     count=0
#     for i in range(ProductTypes):
#         for j in range(i+1,ProductTypes):
#             diff=abs(prices[i]-prices[j])
#             if diff==numK:
#                 count=count+1
                
#     return count
# print(customers(5,2,[1,3,5,7,9]))


# class Rbi:
#     def homeLoan_ROI(self):
#         print("Home Loan rate of interest=7.5%")
#     def carLoan(self):
#         print("Car loan rate of interest=8%")
# class Sbi(Rbi):
#     def homeLoan_ROI(self):
#         print("Home loan rate of interest=6.5%")
# obj= Sbi()
# obj.homeLoan_ROI()
# obj.carLoan()

# USING SUPER METHOD we can access parent class in child class
class Rbi:
    def homeLoan_ROI(self):
        print("Home Loan rate of interest=7.5%")
    def carLoan(self):
        print("Car loan rate of interest=8%")
class Sbi(Rbi):
    def homeLoan_ROI(self):
        print("Home loan rate of interest=6.5%")
        super().homeLoan_ROI()
obj= Sbi()
obj.homeLoan_ROI()
obj.carLoan()


#CONSTRUCTOR OVERRIDING( CHILD CLASS CONSTRUCTOR OVERRIDES PARENT CLASS CONSTRUCTOR)
# class Father:
#     def __init__(self):
#         print("Father:= I am already at breakfast table")
# class Child(Father):
#     def __init__(self):
#         print("Child:= I will be late for breakfast")
# obj=Child()


# class Father:
#     def __init__(self):
#         print("Father:= I am already at breakfast table")
# class Child(Father):
#     def __init__(self):
#         print("Child:= I will be late for breakfast")
#         super().__init__()
# obj=Child()


# for i in range(1,6):
#     for j in range(5,0,-1):
#         if i==0:
#            i.reverse()
           
#     print(i)
    
# for i,j in zip(range(1,6),range(5,0,-1)):
#     if i==3 and j==3:
#         continue
#     print(i," ",j)


#ABSTRACTION
# from abc import ABC, abstractmethod
# class Help4code(ABC):
#     @abstractmethod
#     def training(self):
#         pass
#     @abstractmethod
#     def placement(self):
#         pass

# class Ashish(Help4code):
#     def training(self):
#         print('C,C++,Java')
#     def placement(self):
#         print("Java Placement")

# class Ankush(Help4code):
#     def training(self):
#         print("Python | Django")
#     def placement(self):
#         print("Python placement students")

# class Prashant(Help4code):
#     def training(self):
#         print("Machine learning")
#     def placement(self):
#         print("Data Science placement")

# class Riya(Help4code):
#     def training(self):
#         print("Python")
#     def placement(self):
#         print("Python placement")
        

# obj1=Ashish()
# obj1.training()
# obj1.placement()

# obj2=Riya()
# obj2.training()
# obj2.placement()

# obj3=Prashant()
# obj3.training()
# obj3.placement()

# FORWARD AND BACKWARD DIRECTION (IMP)
# s="Learning Python is very easy !!!"
# n= len(s)
# print(n)
# i=0
# print("Forward direction")
# while i<n:
#     print(s[i],end=' ')
#     i +=1
# print("Backward direction")
# i=-1
# while i>=-n:
#     print(s[i],end=' ')
#     i=i-1


#Write a program to accept student name and marks from keyboard and creates a dictionary. Also display student marks by taking student name as input?

# n= int(input("Enter the number of students:"))
# d={}
# for i in range(n):
#     name=input("Enter Student Name:")
#     marks=input("Enter Student Marks:")
#     d[name]=marks
# while True:
#     name=input("Enter student name to get Marks:")
#     marks=d.get(name,-1)
#     if marks==-1:
#         print("Student not found")
#     else:
#         print("The Marks of",name,"are",marks)
#     option=input("Do you want to find another student marks[Yes|No]")
#     if option=="No":
#         break
# print("Thanks for using our application")



# To check  which character is at even and odd position

# s=input("Enter some String:")
# i=0
# print("Characters at even position:")
# while i<len(s):
#     print(s[i],end=',')
#     i=i+2
# print()
# print("Characters at odd position:")
# i=1
# while i<len(s):
#     print(s[i],end=',')
#     i=i+2

n=[[100,198,333,323],
   [122,232,221,111],
   [223,565,245,764]]
p=[]
for i in range(3):
    j=0
    max=n[i][j]
    for j in range(4):
        c_max=n[i][j]
        if max < c_max:
            max=c_max
    p.append(max)
print(p)