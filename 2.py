name="suhani"
print(name[:])
print(name[1:])
print(name[:-1])
print(name[0:6:2])#increament by 2
print(name[:4])#suha
print(name[-2])


#q2
name="hello"
for i in name: #i=0
    print(i,end="")

#to remove duplicate characters
a = "hello"
newname=" "
for i in a:
    if i not in newname:
       newname+=i
print(newname)

#reverse through loop
name="suhani"
N=len(name)
#for(inti,condition.inc/dec)
for i in range(N-1,-1,-1): 
    print(name[i],end="")

#palindrome
Name="Apple"
if Name==Name[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


#vowels and consonants
myname= "suhani"
count=0
consenent=0
data=['a','e','i','o','u']
for i in myname:
    if i in data:
     count=count+1
else:
    consenent+=1
print("Count of vowels",count)
print("count of consenents",consenent)


v=['a','e','i','o','u']
w=input("Enter the word where we will search the vowels:")
found=[]
for i in w:
    if i in v:
        if i not in found:
            found.append(i)
print('Found vowels=',found)
print('Unique vowels',len(found),'from the given word=',w)



message=input()
count=0
for ch in message:
    if not ch.isalnum():
        count=count+1
print(count)
    




    