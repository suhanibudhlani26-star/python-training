A=[1,2,2,1]
B=[2,2]
c=[]
for i in B:
    if i in A and i not in c:
        c.append(i)
print(c)




A=[0,1,0,3,12]
for i in A:
    if i==0:
        A.remove(i)
        A.remove(i)
print(A)


A=[1,2,3]
B=[2,3,4]
C=[3,4,5]
for i in A:
    if i in B and i in C:
        print(i)



a=[1,1,0,1,1,1,0,1,1,1,1]
count=0
for i in a:
    if a[i]==[i+1]:
        count=count+i
print(count)


A=[1,2,3,4,5]
k=2
k=k % len(A)
B=A[-k:] + A[:-k]
print(B)


a=[1,2,3,4,5,6,7,8,9]
a[:-2]=10,20,30,40,50,60   #increament by 2
print(a)    
#no size for 60

a=[1,2,3,4,5]
print(a[3:0:-1])
#index no. 3 to 1 in reverse 


def func(value, values): #[44,2,3]
    var =  1
    values[0]=44
t=3
v=[1,2,3]
func(t,v)
print(t,v[0])
#list will take the address not the values


arr = [[1,2,3,4],
       [4,5,6,7],
       [8,9,10,11],
       [12,13,14,15]]
for i in range(0,4):
    print(arr[i].pop())


def f(i, values = []):
    values.append(i)
    print(values)
f(1)
f(2)
f(3)


arr=[1,2,3,4,5,6]
for i in range(1,6):
    arr[i-1]=arr[i]
for i in range(0,6):
    print(arr[i],end=" ")


a={(1,2):1,(2,3):2,(4,5):3}
print(a[4,5])



fruit ={}
def addone(index):
    if index in fruit:
        fruit[index]+=1
    else:
        fruit[index]=1
addone('Apple')
addone('Banana')
addone('apple')
print(len(fruit))


arr={}  #{1:2,'1':2}
arr[1]=1
arr['1']=2
arr[1]+=1
print(arr)
sum=0
for k in arr:
    sum+= arr[k]
print(sum)


my_dict={} #{1:4,'1':2}
my_dict[1]=1
my_dict['1']=2
my_dict[1.0]=4
print(my_dict)

sum = 0
for k in my_dict:
    sum+=my_dict[k]
print(sum)


my_dict={}
my_dict[(1,2,4)]=8
my_dict[(4,2,1)]=10
my_dict[(1,2)]=12
sum=0
for k in my_dict:
    sum+= my_dict[k]
print(sum)
print(my_dict)


dict={'c':97,'a':96,'b':98}
for _ in sorted(dict):
     print(dict[_])


#id function is used to return the address
var=23
pi=3.14
name='smith'
status=True
print(id(var))
print(id(pi))
print(id(name))
print(id(status))


math=50
chem=50
phy=50
english=60
print(id(math))
print(id(chem))
print(id(phy))
print(id(english))


print(int(3.14))
#print(int(10+5j))
print(float(True))  #=1
print(int(False)) #=0
#print(int("4.22"))
print(int("4"))
print(float("2"))
#we can not convert complex value to int
#we can not convert floating value string to int
#can't convert string name to int


print(complex(3))
print(complex(12.5))
print(complex(True))
print(complex(False))
print(complex("5"))
print(complex("5.6"))
#print(complex("smith"))-----------> error
print(complex(5,-3))
print(complex(True,False))


#for boolean
print(bool(0))
print(bool(15))
print(bool(3.14))
print(bool(0.0))
print(bool(1+2j))
print(bool(0+0j))
print(bool(-1))
print(bool(False))
print(bool(True))
print(bool())


#1.rstrip()===>To remove spaces at right hand side
#2.lstrip()===>To remove spaces at left hand side
#3.strip()===>To remove spaces both sides
programming=input("Enter your programming Name:")
p_name=programming.strip()
if p_name=='Python':
    print(p_name)
elif p_name=='Java':
    print(p_name)
elif p_name=="Cpp":
    print(p_name)
else:
    print("Wrong programming name")


x=['A','B','C']
y=['A','B','C']
z=[1,2,3,4]
print(x==y)
print(x==z)
print(x!=z)


#BODMAS
a=50
b=30
c=20
d=10
print((a+b)*c/d)
print((a-b)*(c/d))
print(a+(b*c)/d)


for i in range(1,11):
    print(i*2,' ',i*3,' ',i*4,' ',i*5,' ',i*6,' ',i*7,' ',i*8,' ',i*9,' ',i*10)
    print("-----------------------------------------------------")
for i in range(1,11):
    print(i*11,' ',i*12,' ',i*13,' ',i*14,' ',i*15,' ',i*16,' ',i*17,' ',i*18,' ',i*19,' ',i*20)


for i in range(1,11,2):
    print(i)

a=int(input("Enter s1 marks"))
b=int(input("Enter s2 marks"))
c=int(input("Enter s3 marks"))
sum=a+b+c
percentage=sum/300*100
print("Total marks=",sum)
print("percentage=",percentage)
gender=input("Enter gender M/F")
if percentage>=65 and gender=='M':
    print("Candidate eligible")
else:
    print("Not eligible")