def calculate_bill(units):
    if units <= 50:
        bill = units * 20
    elif units <= 150:
        bill = (50 * 20) + ((units - 50) * 25)
    else:
        bill = (50 * 20) + (100 * 25) + ((units - 150) * 30)

    if bill >= 10000:
        remark = "High Usage"
    else:
        remark = "Normal Usage"

    return bill, remark


units = int(input("Enter units consumed: "))
bill, remark = calculate_bill(units)

print("Total Bill: KES", bill)
print("Remark:", remark)