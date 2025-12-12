# Karlee Wasson   9-24-25
# COM S 1270 1
# This programs runs a basic calculator that can also generate you a lucky number for fun!

import random

def main():
    print("Lucky Calculator!")
    print()
    print("By: Karlee Wasson")
    print("[COM S 1270 1]")
    print()

    print("Which function of the calculator would you like to use?")
    print()

    function = input("[c]alculator, [l]ucky number, [q]uit: ")
    print()

    if (function == 'c'): 
        operator = input("Choose a calculation [+], [-], [*], [/], [//], [%], [**]: ")
        number1 = int(input("Please enter an integer: "))
        number2 = int(input("Please enter an integer: "))

        if (operator == '-'):
            ans = number1 - number2 
            print(f"Your calculation is: {ans}")

        if (operator == '+'):
            ans = number1 + number2 
            print(f"Your calculation is: {ans}")

        if (operator == '*'):
            ans = number1 * number2 
            print(f"Your calculation is: {ans}")

        if (operator == '/'):
            if number2 == 0:
                print("ERROR: Cannot divide by zero")
                errorAns = number1 / 1
                print(f"Your calculation is: {errorAns}")
            else: 
                ans = number1 / number2 
                print(f"Your calculation is: {ans}")       

        if (operator == '//'):
            if number2 == 0:
                print("ERROR: Cannot divide by zero")
                errorAns = number1 // 1
                print(f"Your calculation is: {errorAns}")
            else: 
                ans = number1 // number2 
                print(f"Your calculation is: {ans}")

        if (operator == '%'):
            ans = number1 % number2 
            print(f"Your calculation is: {ans}")

        if (operator == '**'):
            ans = number1 ** number2 
            print(f"Your calculation is: {ans}")
        else:
            pass


    if (function == 'l'):
        print("Welcome to the Lucky Number Generator!")
        print()
        a = int(input("Please enter an integer: "))
        b = int(input("Please enter an integer: "))

        if a < b:
            c = random.randrange(a, b + 1)
            print(f"Your lucky number is {c}!")
        if a > b:
            d = random.randrange(a, b, -1)
            print(f"Your lucky number is {d}!")

    if (function == 'q'):
        print("Goodbye!")
        print()

if __name__ == "__main__":
     main()