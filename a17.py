p=int(input("enter the number to do the sum"))
sum=0
for i in range (1,p+1):
    sum=sum +i
    print("sum:",sum)

# Activity 2
string=input("enter string")
string2=""
for i in string:
    string2=i+string2
print("the original string",string)
print("the reversed string",string2)

#activity 3
p=int(input("enter the number for p"))
for i in range (p,0,-1):
    print(i)