# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code will calculate Ohm's law in Python.

# CITATION URL: https://jonlabelle.com/snippets/view/python/calculate-ohms-law-in-python
# CITATION Author: snippets
# CITATION - Date Written/ Posted: N/A
# CITATION - Date Accessed: 9-17-25


def calculatevoltage(current, resistance):
    v = current * resistance
    print(v)
    return v

def main():
    current = int(input("Please enter a numerical value for the 'current': "))
    resistance = int(input("Please enter a numerical value for the 'resistance': "))

    voltage = calculatevoltage(current, resistance)

    print()
    print(f"Voltage: {current} * {resistance} = {voltage}")
    print()

if __name__ == "__main__":
    main()