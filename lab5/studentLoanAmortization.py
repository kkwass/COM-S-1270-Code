# Karlee Wasson   10-8-25
# COM S 1270 1
# Calculates student loam amortization from user input. 


def studentLoanAmortization(principal, yearlyInterestRate, years):
    monthlyRate = yearlyInterestRate / 12
    months = years * 12

    monthlyPayment = (principal * monthlyRate) / (1 - (1 + monthlyRate) ** - months)

    print(f"\n{'Period':<8}{'Total Payment Due':<20}{'Computed Interest':<20}{'Principal Due':<20}{'Principal Balance':<20}")
    balance = principal

    for period in range(1, months + 1):
        interest = balance * monthlyRate
        principal_due = monthlyPayment - interest
        balance -= principal_due
        if balance < 0:
            balance = 0
        print(f"{period:<8}{monthlyPayment:<20.2f}{interest:<20.2f}{principal_due:<20.2f}{balance:<20.2f}")

def main():
    principal = float(input("Please enter the principal: "))
    yearlyInterestRate = float(input("Please enter the yearly interest (as decimal, e.g. 0.05 for 5%): "))
    years = int(input("Please enter the number of years: "))   

    studentLoanAmortization(principal, yearlyInterestRate, years)

if __name__ == "__main__":
    main()