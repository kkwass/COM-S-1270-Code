# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code calculates the perimeter of a rectangle.

# CITATION URL: https://medium.com/@techwithjulles/python-calculates-and-displays-the-area-and-perimeter-of-a-rectangle-fc9577f6a9bc
# CITATION Author: TechWithJulles
# CITATION - Date Written/ Posted: 3-14-23
# CITATION - Date Accessed: 9-17-25

def rectangleperimeter(length, width):
    rp = 2 * (length + width)
    print(rp)
    return rp

def main():
    length = int(input("Please Enter the 'length' as an integer: "))
    width = int(input("Please enter the 'width' as an integer: " ))

    perimeter = rectangleperimeter(length, width)
    print()
    print(f"Perimeter of Rectangle: {2} * ({length} + {width}) = {perimeter}")
    print()

if __name__ == "__main__":
    main()