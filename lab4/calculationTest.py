# Karlee Wasson   9-25-25
# COM S 1270 1
# The code lets users choose functions and run functions inside of functions.


import myShapes
import myFinances
import myOhmsLaw
import myPhysics

def main():
    running = True
    while running: 
        print("What would you like to run?: ")
        choice = input("[S]hapes, [F]inances, [O]hms Law, [P]hysics, [Q]uit: ")
        print()

        if (choice == 'S'):
            f = (input("Which Calculation?: [aoc], [aor], [cc], [rp]: "))
            
            if f == 'aoc':
                import math
                radius = int(input("Enter the radius: "))
                aoc = myShapes.areaofcircle(radius)
                print(f"Your answer is: {aoc} ")
                return aoc
            
            if f == 'aor':
                base = int(input("Enter a value for 'base': "))
                height = int(input("Enter a value for 'height': "))
                aor = myShapes.areaofrectangle(base, height)
                print(f"Your answer is: {aor} ")
                return aor
            
            if f == 'cc':
                import math
                radius = int(input("Enter the radius: "))
                c = myShapes.circlecircumference(radius)
                print(f"Your answer is: {c} ")
                return c

            if f == 'rp':
                length = int(input("Please Enter the 'length' as an integer: "))
                width = int(input("Please enter the 'width' as an integer: " ))
                rp = myShapes.rectangleperimeter(length, width)
                print(f"Your answer is: {rp} ")
                return rp
            
        if (choice == 'F'):
            f = (input("Which function?: [apr], [ca]: "))

            if f == 'apr':
                interest_charges = int(input("Please enter a numerical value for the 'interest charges': "))
                fees = int(input("Please enter a numerical value for the 'fees': "))
                loan_amount = int(input("Please enter a numerical value for the 'loan amonut': "))
                days_in_term = int(input("Please enter a numerical value for the 'days in the term': "))
                apr = myFinances.annualpercentagerate(interest_charges, fees, loan_amount, days_in_term)
                print(f"Your answer is: {apr} ")
                return apr
            
            if f == 'ca':
                principal = int(input("Please enter the 'principal amount': "))
                rate = int(input("Please enter the 'interest rate' as a percentage WITHOUT '%' : "))
                number_compounds = int(input("Please enter a value for the 'interest compounds': "))
                time = int(input("Please enter the 'time' in years: "))
                am = myFinances.compoundamount(principal, rate, number_compounds, time)
                print(f"Your answer is: {am} ")
                return am
            
        if (choice == 'O'):
            f = ("Which calculation?: [cc], [cv], [cr]: ")

            if f == 'cc':
                voltage = int(input("Please enter a numerical value for the 'voltage': "))
                resistance = int(input("Please enter a numerical value for the 'resistance': "))
                c = myOhmsLaw.caclulatecurrent(voltage, resistance)
                print(f"Your answer is: {c} ")
                return c
            
            if f == 'cv':
                current = int(input("Please enter a numerical value for the 'current': "))
                resistance = int(input("Please enter a numerical value for the 'resistance': "))
                v = myOhmsLaw.calculatevoltage(current, resistance)
                print(f"Your answer is: {v} ")
                return v
            
            if f == 'cr':
                voltage = int(input("Please enter a value for the 'voltage': "))
                current = int(input("Please enter a value for the 'current': "))
                r = myOhmsLaw.calculateresistance(voltage, current)
                print(f"Your answer is: {r} ")
                return r
            
        if (choice == 'P'):
            f = (input("Which function?: [dst], [vat]: "))

            if f == 'dst':
                speed = int(input("Please enter 'speed' as miles per second: "))
                time = int(input("Please enter 'time' in seconds: "))
                dst = myPhysics.distancespeedtime(speed, time)
                print(f"Your answer is: {dst}: ")
                return dst
            
            if f == 'vat':
                initial_velocity = int(input("Please enter the 'initial velocity' in meters per second: "))
                acceleration = int(input("Please enter the 'acceleration' in meters per second squared: "))
                time = int(input("Please enter the 'time' in seconds: "))
                vat = myPhysics.velocityaccelerationtime(initial_velocity, acceleration)
                print(f"Your answer is: {vat}: ")
                return vat
            
        if (choice == 'Q'):
            print("Goodbye!")
            print()
            running = False
                
        else:
            print("Error, try again. ")
            print()
            running = True

if __name__ == "__main__":
    main()