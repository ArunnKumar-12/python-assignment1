annual_salary=float(input("Enter your annual salary:"))
portion_saved=float(input("Enter the portion saved:"))
cost_of_house=float(input("Enter the cost of Dream house:"))
semi_raise=float(input("Enter the semi annual raise (in Decimal form):"))
monthly_salary=annual_salary/12
down_payment=0.25*cost_of_house

#initial savings
savings=0

#annual return
annual_return=0.04
months=0

while savings<down_payment:
    savings+=savings*(annual_return/12)
    savings+=monthly_salary*portion_saved
    months+=1
    if months%6==0:
        annual_salary+=annual_salary*semi_raise
        monthly_salary=annual_salary/12

print(f" Months:",months)