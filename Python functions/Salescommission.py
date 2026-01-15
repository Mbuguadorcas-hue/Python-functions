def sales_commission(sales):
    if sales>=100000:
        commission_rate=sales*0.10
        Remark="Excellent sales"
    elif sales> 50000:
        commission_rate=sales*0.07
        Remark="Good sales"
    else:
        commission_rate=sales*0.05
        Remark="Needs improvement"
        return commission_rate,Remark
    Sales_amount=int(input("Enter sales amount: "))
    commission_rate,Remark= sales_commission(Sales_amount)
    print(sales_commission(sales))
    print("Remarks:",Remark)