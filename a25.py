print("=================right Angle TRIANGLE=======================")
n= int(input("enter how many rows ?"))
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print("")



print("=================Flyods taiangle=======================")
number=1
n= int(input("enter how many rows ?"))
for i in range(n):
    for j in range(i+1):
        print(number,end=" ")
        number=number+1
    print("")

print("=========dimond pattern===============")
row_size=int(input("enter row size"))
if row_size%2==0:
    half_dimond_row=int(row_size/2)
else:
    half_dimond_row=int(row_size/2)+1
space=half_dimond_row-1

for i in range(1,half_dimond_row+1):
   for j in range(i,space+1):
       print(end=" ")
   space=space-1
   num=1
   for j in range(2*i-1):
       print(end=str(num))
       num=num+1
   print("")
space=1
for i in range(1,half_dimond_row):
   for j in range(i,space+1):
       print(end=" ")
   space=space-1
   num=1
   for j in range(1,2*(half_dimond_row-i)):
       print(end=str(num))
       num=num+1
   print("")


