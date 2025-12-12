# Karlee Wasson   10-8-25
# COM S 1270 - 1
# 


def sameNumberTriangle(num):
    for i in range(1, num + 1): 
        for j in range(i): 
            print(i, end=" ")
        print()

def main():
    num = int(input("Please enter a number: "))
    sameNumberTriangle(num)

if __name__ == "__main__":
    main()