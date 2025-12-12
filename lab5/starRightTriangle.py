# Karlee Wasson   10-8-25
# COM S 1270 - 1
# Prints a star triangle from user input.


def startriangle(num):
    rows = num

    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print("*", end = " ")
        print('')


def main():
    num = int(input("Enter a number: "))
    startriangle(num)

if __name__ == '__main__':
    main()