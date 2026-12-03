Money = int(input())
pen_cost =  7
pencil_cost = 2
total_pens = Money // pen_cost
print("total pens can be bought = ",total_pens)
remaining_amount = Money % pen_cost
print("after purchase remaining amount = ",remaining_amount)
total_pencils = remaining_amount // pencil_cost
print("total pencils can be bought with remaining amount  = ",total_pencils)
remaining_balance = remaining_amount % pencil_cost
print("remaining balance",remaining_balance)
