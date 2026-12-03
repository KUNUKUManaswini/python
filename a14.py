print("================ swimming pool entry cheker==========================================")
age=int( input("what is your age"))
can_swim=input("can you swim 30 meeters?(yes/no):")
adult=input("is an adult with you?(yes/no): ")
print("-----entry desision--------")
print("-"*25)
if age <4:
    print("age group : toddler")
elif age <12:
    print("age group : child")
elif age <18:
    print("age  group :teen ager")
else :
    print("age group:adult")
if can_swim=="yes" and adult=="yes":
    print("you can swim in big pool!")
if age <12 or can_swim=="yes":
    print("you are not allowed to the big pool")
if not ("adult here==yes"):
    print("adult not there")
if can_swim!="yes" and can_swim!="no":
    print("error fill the form properly")
