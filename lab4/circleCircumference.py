# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code calculates the circumference of a circle.

# CITATION URL: https://www.geeksforgeeks.org/python/python-program-to-find-area-and-circumference-of-circle/
# CITATION Author: GeeksForGeeks
# CITATION - Date Written/ Posted: 6-23-25
# CITATION - Date Accessed: 9-17-25


def circlecircumference(radius):
    import math
    c = 2 * math.pi * radius
    print(c)
    return c

def main():
    import math
    radius = int(input("Please enter the 'radius' as an integer: "))

    circumference = circlecircumference(radius)

    print()
    print(f"Circumference of Circle: 2 * {math.pi} * {radius} = {circumference}")
    print()

if __name__ == "__main__":
    main()