total_cost = 1000000
down_payment = 0.25 * total_cost
r = 0.04

raise_rate = 0.07
months = 36
tolerance = 100
salary = float(input("Enter the starting salary: "))
savings = 0
annual_salary = salary

for m in range(1, months + 1):
    savings += savings * (r / 12)
    savings += annual_salary / 12
    if m % 6 == 0:
        annual_salary += annual_salary * raise_rate

if savings < down_payment - tolerance:
    print("It is not possible to pay the down payment in three years.")
else:
    low = 0
    high = 10000
    steps = 0

    while True:
        steps += 1
        mid = (low + high) // 2
        rate = mid / 10000

        savings = 0
        annual_salary = salary

        for m in range(1, months + 1):
            savings += savings * (r / 12)
            savings += (annual_salary / 12) * rate
            if m % 6 == 0:
                annual_salary += annual_salary * raise_rate

        if abs(savings - down_payment) <= tolerance:
            print("Rate of Best savings:", round(rate, 4))
            print("Steps in bisection search:", steps)
            break
        elif savings < down_payment:
            low = mid + 1
        else:
            high = mid - 1