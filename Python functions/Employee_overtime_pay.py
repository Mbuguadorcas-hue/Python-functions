def calculate_pay(hours, rate):
    if hours <= 40:
        total_pay = hours * rate
        remark = "Normal Hours"
    else:
        overtime = hours - 40
        total_pay = (40 * rate) + (overtime * rate * 1.5)
        remark = "Overtime Applied"

    return total_pay, remark


hours = float(input("Enter hours worked: "))
rate = float(input("Enter hourly rate: "))

pay, remark = calculate_pay(hours, rate)

print("Total Pay: KES", pay)
print("Remark:", remark)