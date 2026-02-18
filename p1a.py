annual_salary=float(input("Enter thr annual salary:"))
portion_saved=float(input("Enter the portion saved:"))
cost_of_house=float(input("Enter the cost of house:"))
monthly_salary=annual_salary/12
down_payment=0.25*cost_of_house
savings=0
anuual_return=0.04
months=0

while savings<down_payment:
    savings+=savings*(anuual_return/12)
    savings+=monthly_salary*portion_saved
    months+=1

print(f"Months:",months)