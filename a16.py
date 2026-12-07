print("welcome to ride builder")
print("choose your option 1:\n car,2:\n bike")
choice=int(input("choose\n1 or \n2"))
if choice ==1:
    car_type=int(input("choose 1:\n lamborgini or 2:\n ferrari"))
    if car_type==1:
        print("you picked lamborgini !")
        print("it is very fast")
    else :
        print("you picked ferrari")
        print("it is good to go with family")
elif choice ==2:
    bike_type=int(input("choose 1:\n scooty or 2:\n bullet"))
    if bike_type==1:
        print("you picked scooty")
        print("it is good to go on short rides")
    else :
        print("you picked bullet bike")
        print("it is very fast")
else:
    print("invalid choice enter correct choice")