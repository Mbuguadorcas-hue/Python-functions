def check_savings(target, savings):
    if savings >= target:
        status = "Goal Achieved"
        remark = "Well Done"
    else:
        status = "Not Achieved"
        remark = "Keep Saving"

    return status, remark


target = float(input("Enter target savings: "))
savings = float(input("Enter current savings: "))

status, remark = check_savings(target, savings)

print("Status:", status)
print("Remark:", remark)