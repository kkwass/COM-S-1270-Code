# Karlee Wasson   9-25-25
# COM S 1270 1
# Figure out leap years!


def findLeapYear(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True
    else: 
        return False
    
def main():
    year = int(input("Enter a year as an integer: "))
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print(f"{year} is a leap year!")
        return True
    else: 
        print(f"{year} is not a leap year.")
        return False
    
if __name__ == '__main__':
    main()