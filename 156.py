def calculate(bill_amount,tip_per):
    total=bill_amount*(1+0.1*tip_per)
    total=round(total,2)
    print(f" please pay$ {total}")
calculate(156,90)

# part 2
print("=========2 activity===========")
def cube(number):
    return number*number*number
def by_three(number):
    if number%3==0:
        return cube(number)
    else:
        return False
n=int(input("enter the number"))
print(by_three(n))

#part3
print("=====activity 3======")
def factorial(x):
    if x==1 or x==0:
        return 1
    else:
        return x*factorial(x-1)
n=int(input("enter n"))
print(factorial(n))