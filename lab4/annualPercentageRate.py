# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code calculates APR using the following formula in Python.

# CITATION URL: https://www.wallstreetprep.com/knowledge/apr-annual-percentage-rate/
# CITATION Author: Wall Street Prep
# CITATION - Date Written/ Posted: 1-11-24
# CITATION - Date Accessed: 9-17-25

def annualpercentagerate(interest_charges, fees, loan_amount, days_in_term):
    apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
    print(apr)
    return apr

def main():
    interest_charges = int(input("Please enter a numerical value for the 'interest charges': "))
    fees = int(input("Please enter a numerical value for the 'fees': "))
    loan_amount = int(input("Please enter a numerical value for the 'loan amonut': "))
    days_in_term = int(input("Please enter a numerical value for the 'days in the term': "))


    ans = annualpercentagerate(interest_charges, fees, loan_amount, days_in_term)
    print()
    print(f"APR: ((({interest_charges} + {fees}) / {loan_amount}) / {days_in_term}) * {100} = {ans}")
    print()

if __name__ == "__main__":
    main()