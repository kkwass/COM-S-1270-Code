# Karlee Wasson   9-25-25
# COM S 1270 1
# 


import math
def sqrtIter(x, iterations):
    square_root = ((math.sqrt(x)) / iterations)
    print(square_root)
    return square_root

def main():
    x = int(input("Please Enter an integer: "))
    iterations = int(input("Please enter an iteration: " ))

    square_root = ((math.sqrt(x)) / iterations)

    print(f"The square root of {x} is: {square_root}")
    

if __name__ == "__main__":
    main()