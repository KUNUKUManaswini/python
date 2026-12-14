total_chores=5
original_chhhores=total_chores
print("you have {original_chores}chores to finish today!\n")
complete_count=0
chore_num=1
while chore_num<=total_chores:
    if chore_num==1: next_chore=" make your bed"
    elif chore_num==2: next_chore=" do your home work"
    elif chore_num==3: next_chore="pack your bag"
    elif chore_num==4: next_chore=" make your break fast"
    else: next_chore=" wash the dishes"
    answer=input("are you done with every chore?(yes/no)")
    if answer=="yes":
      complete_count+=1
      chore_num+=1
      print("well done you have completed all the chores!")
    else:
       print("finish the chores fastly")
       print("chores remainig:",total_chores-complete_count)

print("-----------infinet loop---------------")
tv=0
sc=0
while tv<=0:
   print("this condition never changes so it would run forever")
   sc+=1
if sc==3:
   print("stopping here")


    


    

