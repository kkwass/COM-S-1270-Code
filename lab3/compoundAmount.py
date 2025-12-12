# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This is a Python program for calculating the accrued amount of interest.

# CITATION URL: https://www.geeksforgeeks.org/python/python-program-for-compound-interest/
# CITATION Author: GeeksForGeeks
# CITATION - Date Written/ Posted: 6-23-25
# CITATION - Date Accessed: 9-17-25


def compoundamount(principal, rate, number_compounds, time):
    am = principal * (1 + (rate/100) / number_compounds) ** (number_compounds * time)
    print(am)
    return am

def main():
    principal = int(input("Please enter the 'principal amount': "))
    rate = int(input("Please enter the 'interest rate' as a percentage WITHOUT '%' : "))
    number_compounds = int(input("Please enter a value for the 'interest compounds': "))
    time = int(input("Please enter the 'time' in years: "))

    accrued_amount = compoundamount(principal, rate, number_compounds, time)

    print()
    print(f"Accrued Amount: {principal} * ({1} + ({rate}/{100}) / {number_compounds}) ** ({number_compounds} * {time}) = {accrued_amount}")
    print()

if __name__ == "__main__":
    main()