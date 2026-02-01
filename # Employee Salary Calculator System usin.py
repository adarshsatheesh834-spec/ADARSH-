# Employee Salary Calculator System using Functions

# Function to input employee details
def input_employee_details():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    basic_salary = float(input("Enter Basic Salary: "))
    hra = float(input("Enter HRA: "))
    da = float(input("Enter DA: "))
    ta = float(input("Enter TA: "))
    
    return emp_id, name, basic_salary, hra, da, ta


# Function to calculate gross salary
def calculate_gross_salary(basic, hra, da, ta):
    gross_salary = basic + hra + da + ta
    return gross_salary


# Function to calculate deductions
def calculate_deductions(gross_salary):
    pf = gross_salary * 0.12     # 12% PF
    tax = gross_salary * 0.10  # 10% Tax
    total_deduction = pf + tax
    return pf, tax, total_deduction


# Function to display final salary
def display_salary(emp_id, name, basic, hra, da, ta, gross, pf, tax, total_deduction, net_salary):
    print("\n========== Employee Salary Slip ==========")
    print(f"Employee ID     : {emp_id}")
    print(f"Employee Name   : {name}")
    print("------------------------------------------")
    print(f"Basic Salary    : ₹{basic}")
    print(f"HRA             : ₹{hra}")
    print(f"DA              : ₹{da}")
    print(f"TA              : ₹{ta}")
    print("------------------------------------------")
    print(f"Gross Salary    : ₹{gross}")
    print(f"PF Deduction    : ₹{pf}")
    print(f"Tax Deduction   : ₹{tax}")
    print(f"Total Deduction : ₹{total_deduction}")
    print("------------------------------------------")
    print(f"Net Salary      : ₹{net_salary}")
    print("===========================================")


# Main function
def main():
    emp_id, name, basic, hra, da, ta = input_employee_details()
    
    gross = calculate_gross_salary(basic, hra, da, ta)
    
    pf, tax, total_deduction = calculate_deductions(gross)
    
    net_salary = gross - total_deduction
    
    display_salary(emp_id, name, basic, hra, da, ta, gross, pf, tax, total_deduction, net_salary)


# Program execution starts here
main()