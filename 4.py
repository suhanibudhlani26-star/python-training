#FIND MAXIMUM AND MINIMUM ELEMENTS
# arr=[5,3,9,2,8]
# maximum=max(arr)
# minimum=min(arr)
# print("Maximum element:",maximum)
# print("Minimum element:",minimum)

#FIND MAXIMUM AND MINIMUM ELEMENTS
array=[5,3,9,2,8]
max=min=array[0]
for i in range(0,len(array)-1):
    if array[i]>max:
        max=array[i]
    if array[i]<min:
        min=array[i]
print(max)
print(min)

#second largest element
arr=[7,3,9,2,8]
arr.sort()
print(arr)
print(arr[-2])

#Remove Duplicates from unsorted array
arr=[3,2,3,1,2,4]
arr1=[]
for i in arr:
    if i not in arr1:
      arr1.append(i)
print(arr1)


# #COUNT NEGATIVE AND POSITIVE NUMBER IN A LIST
# a=[3,-2,7,-1,0,5,-4]
# count=0
# for i in a:
#     if i>0:
#         count+=1
#     else:
#         count-=1



#PATTERN
# for i in range(1,4):#===> Row's
#     for j in range(1,4):#===>Col's
#         print(i,end=" ")
#     print()

# n=int(input("Enter the number of rows:")) #n=5
# for i in range(1,n+1):  #i=1 , n=6
#     for j in range(1,n+1): #j=1
#         print(i,end=" ")
#     print()


# n=int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(chr(64+i),end=" ")
#     print()

# n=int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(chr(96+i),end=" ")
#     print()

# n=int(input("Enter the number of rows:")) #5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(n+1-i,end=" ")
#     print()

# n=int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,1+i):
#         print("*",end=" ")
#     print()

# n=int(input("Enter number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print(chr(65+n-i),end=" ")
#     print()

# n=int(input("Enter number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#        print(chr(64+i),end=" ")
#     print()

# n=int(input("Enter number of rows:"))
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     for j in range(1,i+1):
#         print(i,end=" ")
#     print()


#Single level inheritance
class College: #parent class
    def college_name(self):
        print("Modern College")

class Student(College):#child class
    def student_info(self):
        print("Name: Suhani Budhlani")
        print("Branch: IT")

obj = Student()
obj.college_name()
obj.student_info()

#FIND ALL DUPLICATES IN A LIST
#WRITE A FUNCTION TO FIND ALL ELEMENT THAT APPEAR MORE THAN ONCE IN A LIST
# a=[4,3,2,7,8,2,1,5,5]
# arr1=[]
# for i in a:
#     if i not in arr1:
#       arr1.()
# print(arr1)


#Multilevel inheritance
class College: #first class first-level
    def college_name(self):
        print("Modern College")
class Student(College):  #second class second-level
    def student_info(self):
        print("Name: Suhani Budhlani")
        print("Branch:IT")
class Exam(Student): #child class
    def subject(self):
        print("Subject1: Design Engineering")
        print("Subject2: Math")
        print("Subject3: C-Language")
obj=Exam()
obj.college_name()
obj.student_info()
obj.subject()


#Multiple inheritance
# class SubjMarks: #class-1
#     math=int(input("Enter paper marks of math:"))
#     DE=int(input("Enter paper marks of design engineering:"))
#     C=int(input("Enter paper marks of C language:"))
#     english=int(input("Enter paper marks of english language:"))

# class PractMarks: #class
#     cpract=int(input("Enter practicals marks of c language:"))

# class Result(SubjMarks,PractMarks):  #child class
#     #print("if student pass in both = subject and practical paper then pass")
#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.C>=40 and self.english>=40 and self.cpract>=20:
#             print("pass")
#         else:
#             print("fail")
# obj=Result()
# obj.total()

# n=int(input("Enter value of N:"))
# arr=[]
# for i in range(n):
#     var=int(input())
#     arr.append(var)
# print(arr)
# sum=0

# for i in range(len(arr)):
#     if arr[i-1] in arr:
#         sum+=abs(arr[i]-arr[i-1])
# print(sum)    

# import datetime
# date=datetime.datetime.now()
# print("It's now:{:%d/%m/%Y %H:%M:%S}".format(date))

# val=[1,2,3,5,5,5,1,2,4,4,6,6,6]
# print(val.index(1))
# print(val.index(2))
# print(val.index(3))
# print(val.index(4))
# print(val.index(5))
# print(val.index(6))

# s=[i*i for i in range(1,11)]
# print(s)

# val=[2**i for i in range(1,6)]
# print(val)

# val2=[i for i in s if i%2==0]
# print(val2)

#dictionary comprehension
squares={x:x*x for x in range(1,6)}
print(squares)

doubles={x:2*x for x in range(1,6)}
print(doubles)

#single line
# a,b=[int(x) for x in input("Enter 2 numbers:").split()]
# print("Product is:",a*b)

# a,b,c=[float(x) for x in input("Enter 3 float numbers:").split(',')]
# print("The Sum is:",a+b+c)

#replacing a string with another string:
#s.replace(oldstring,newstring)
#inside s, every occurence of oldstring will be replaced with newstring
s=""
s1=s.replace("difficult","easy")
print(s1)
#all occurences will be replaced
s="ababababababab"
s1=s.replace("a","b")
print(s1)