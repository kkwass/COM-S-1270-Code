# Karlee Wasson   10-8-25
# COM S 1270 - 1
# Prints numbers to the users input in a pyramid shape. 


def numberpyramid(num):
    rows = num

    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end = " ")
        print('')


def main():
    num = int(input("Enter a number: "))
    numberpyramid(num)

if __name__ == '__main__':
    main()