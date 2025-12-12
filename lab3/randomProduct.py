# Karlee Wasson   9-25-25
# COM S 1270 1
# This code will convert a script that has already been made outside of its module.

def randomproduct(a, b, c):
    import random
    res =  1
    for i in range(a):
        ran = random.randrange(b, c + 1) 
        res = res * ran
    print(res)
    return res

def main():
    import random
    a = int(input("Please enter an integer: "))
    b = int(input("Please enter an integer: "))
    c = int(input("Please enter an integer: "))

    ans = randomproduct(a, b, c)

    print(f"The answer is: {ans}")

if __name__ == "__main__":
    main()