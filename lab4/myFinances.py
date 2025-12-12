# Karlee Wasson   9-25-25
# COM S 1270 1
# 


def annualpercentagerate(interest_charges, fees, loan_amount, days_in_term):
    apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
    print(apr)
    return apr

def compoundamount(principal, rate, number_compounds, time):
    am = principal * (1 + (rate/100) / number_compounds) ** (number_compounds * time)
    print(am)
    return am