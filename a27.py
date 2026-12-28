def greet_customer():
    print("hello everyone! welcome to the lemonade stall")
greet_customer
price_per_cup= float(input( "enter price per cup"))
cups_sold=float(input("enter the no.of cups sold"))
def calculate_total(price,cups):
    total=price*cups
    return total
total_cost=calculate_total(price_per_cup,cups_sold)
rounded_total=round(total_cost,2)
print("total cost:",rounded_total)

amount_paid=int(input("enter the amount paid by the customer"))
def calculating_change(paid,total):
    change=paid-total
    return change
change_due=calculating_change(amount_paid,rounded_total)
rounded_change=round(change_due,2)
def thank_you(cups):
    print("thank you!")
print("")
print("=======the lemonade stall recipt=========")
print("amount paid:",rounded_total) 
print("change due:",rounded_change)   