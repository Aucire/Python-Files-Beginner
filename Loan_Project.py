High_income = True
Good_credit = True
if High_income and Good_credit:
    print("Youre Eligible for a 30% Discount.")
    Total = 0.3*1000000
else:
    if High_income:       
        print("You have a bad credit and is only eligible for 20 percent discount")
        Total = 0.2*1000000
    elif Good_credit:
        print("You have a Low Income and is only eligible for 15 percent discount")
        Total = 0.15*1000000
    else:
        print("You have both Low income and Bad credit and is only eligible for 15 percent discount")
        Total = 0.1*1000000

print(f"Your Total Payble amount will be {1000000-Total} due to a {Total} discount.")

