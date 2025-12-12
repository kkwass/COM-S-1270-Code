# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code calculates resistance using Ohm's law in Python.

# CITATION URL: https://www.geeksforgeeks.org/physics/how-to-calculate-the-resistance-using-ohms-law/
# CITATION Author: GeeksForGeeks
# CITATION - Date Written/ Posted: 6-23-25
# CITATION - Date Accessed: 9-17-25

def calculateresistance(voltage, current):
    r = voltage / current
    print(r)
    return r

def main():
    voltage = int(input("Please enter a value for the 'voltage': "))
    current = int(input("Please enter a value for the 'current': "))

    resistance = calculateresistance(voltage, current)

    print()
    print(f"Resistance: {voltage} / {current} = {resistance}")
    print()

if __name__ == "__main__":
    main()