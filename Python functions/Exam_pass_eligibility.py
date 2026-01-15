def check_result(m1, m2, m3):
    average = (m1 + m2 + m3) / 3

    if average >= 50:
        result = "Pass"
        remark = "Eligible for Promotion"
    else:
        result = "Fail"
        remark = "Repeat Required"

    return average, result, remark


m1 = int(input("Enter mark 1: "))
m2 = int(input("Enter mark 2: "))
m3 = int(input("Enter mark 3: "))

average, result, remark = check_result(m1, m2, m3)

print("Average:", average)
print("Result:", result)
print("Remark:", remark)