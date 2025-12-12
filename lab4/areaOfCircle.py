# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code calculates the area of a circle based on the radius entered by a user.

# CITATION URL: https://www.w3resource.com/python-exercises/python-basic-exercise-4.php#google_vignette
# CITATION Author: w3resource
# CITATION - Date Written/ Posted: 5-17-25
# CITATION - Date Accessed: 9-17-25

def areaofcircle(radius):
    import math
    aoc = math.pi * radius ** 2
    print(aoc)
    return aoc

def main():
    import math
    radius = int(input("Please enter the 'radius': "))

    area = areaofcircle(radius)

    print()
    print(f"Area of Circle: {math.pi} * {radius} ** {2} = {area}")
    print()

if __name__ == "__main__":
    main()