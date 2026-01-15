def calculate_net_salary(basic,allowances):
    gross_salary=basic+allowances
    paye=gross_salary*0.10
    nhif=1500
    nssf=1000
    total_deductions=paye+nhif+nssf
    net_salary=gross_salary-total_deductions
    if net_salary>=80000:
        Remark="High income earner"
    elif net_salary>=40000:
        Remark="Middle income earner"
    else:
        Remark="Low income earner"
    return net_salary,Remark
Basic_salary=float(input("Enter basic salary: "))
Allowances=float(input("Enter allowances: "))
net_salary,Remark= calculate_net_salary(Basic_salary,Allowances)
print("Net salary: Kes",net_salary)
print("Remark:",Remark)

