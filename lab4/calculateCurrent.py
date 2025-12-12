# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code will calculate the current using Ohm's Law.

# CITATION URL: https://www.fluke.com/en/learn/blog/electrical/what-is-ohms-law
# CITATION Author: Fluke
# CITATION - Date Written/ Posted: N/A
# CITATION - Date Accessed: 9-17-25


def caclulatecurrent(voltage, resistance):
    c = voltage / resistance
    print(c)
    return c

def main():
    voltage = int(input("Please enter a numerical value for the 'voltage': "))
    resistance = int(input("Please enter a numerical value for the 'resistance': "))

    current = caclulatecurrent(voltage, resistance)

    print()
    print(f"Current: {voltage} / {resistance} = {current}")
    print()

if __name__ == "__main__":
    main()