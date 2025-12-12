# Karlee Wasson   10-8-25
# COM S 1270 - 1
# Printing a Multiplication Table from user input.


def multiplicationtable(lowNum, highNum):
    for i in range(lowNum, highNum + 1):
        for j in range(1, 11):
            print(repr(i).rjust(2), repr(i * j). rjust(3), end = ' ')
        print(repr(i).rjust(2), repr(i * i). rjust(3), end = ' ')
        print(repr(lowNum * i).rjust(4))



def main():
    lowNum = int(input("Enter a beginning number: "))
    highNum = int(input("Enter a high number: "))
    multiplicationtable(lowNum, highNum)

if __name__ == "__main__":
    main()