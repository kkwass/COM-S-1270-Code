# Karlee Wasson   9-11-25
# COM S 1270 1
# Lab Week 2 - This code will calculate the area of a rectangle.

# CITATION URL: https://www.educative.io/answers/how-to-find-area-of-a-rectangle-in-python
# CITATION Author: Educative, INC
# CITATION - Date Written/ Posted: N/A
# CITATION - Date Accessed: 9-11-25


def areaofrectangle(base, height): 
    aor = base * height
    print(aor)
    return aor

def main():
    base = int(input("Enter a value for 'base': "))
    height = int(input("Enter a value for 'height': "))

    area = areaofrectangle(base, height)
    print()
    print(f"Area of Rectangle: {base} * {height} = {area}")
    print()

if __name__ == "__main__":
    main()