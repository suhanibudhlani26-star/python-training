#stack using list
# import sys
# class Stack:
#     def __init__(self,data):
#         self.stackSize = data
#         self.myStack=[]

#     def isFull(self):
#         if self.stackSize == len(self.myStack):
#             return True
#         else:
#             return False

#     def isEmpty(self):
#         if self.myStack==[]:
#             return True
#         else:
#             return False

#     def push(self,value):
#         if self.isFull():
#             print("Stack is Full")
#         else:
#             self.myStack.append(value)
            

#     def display(self):
#         if self.isEmpty():
#             print('Stack is empty')
#         else:
#             print(self.myStack)

#     def pop(self):
#         if self.isEmpty():
#             print("stack is empty")
#         else:
#             print(self.myStack.pop())

#     def peek(self):
#         if self.isEmpty():
#             print("stack is empty")
#         else:
#             print("Top element=",self.myStack[-1])

#     def deleteStack(self):
#         self.myStack = None
#         print("Stack 7deleted")

# size=int(input("Enter the size of stack:"))
# obj=Stack(size)
# while True:
#     print("1.Push")
#     print("2.Pop")
#     print("3.Peek")
#     print("4.isEmpty")
#     print("5.isFull")
#     print("6.Delete Stack")
#     print("7.Display") #----------not an operation
#     print("8.Exit")    #----------not an operation
#     choice = int(input("Enter your choice :"))
#     if choice==1:
#         value = int(input("Enter value to push in stack:"))
#         obj.push(value)

#     elif choice==2:
#         obj.pop()

#     elif choice==3:
#         obj.peek()

#     elif choice==4:
#         print(obj.isEmpty())

#     elif choice==5:
#         print(obj.isFull())

#     elif choice==6:
#         obj.deleteStack()

#     elif choice==7:
#         obj.display()

#     else:
#         sys.exit()


#Wipro 29th jan
n=input()
count=0
for i in n:
    if count>1:
        count+=1
if count==0:
    print(-1)
else:
    print(count)
            
