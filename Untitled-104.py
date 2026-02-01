n= int (input("Enter number of employees: "))
total_bonus=0
for i in range(1,n+1):
    salary= float(input(f"enter the salary of the employee {i}: "))
    years= int(input(f"enter the years of service of employee {i}: "))
    if years>=10:
        bonus=salary*0.20
    elif years >=5:
        bonus=salary*0.10   
    else:
        bonus=salary*0.05
        print(f"the bonus of employee {i} is: {bonus:.2f }")
    total_bonus += bonus
print(f"the total bonus to be paid to all employees is: {total_bonus:.2f }")
