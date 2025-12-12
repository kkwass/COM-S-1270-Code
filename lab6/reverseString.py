# Karlee Wasson   10-15-25
# COM S 1270 - 1
# Reversing strings in different ways


# VERSION 1
def reverseStringV1(string1):
    print(string1[::-1])
#VERSION 2
def reverseStringV2(string2):
    s = string2
    for char in reversed(s):
        print(char, end= "")
#VERSION 3
def reverseStringV3(string3):
    a = ""
    for i in range(1, len(string3) + 1):
        a += string3[len(string3) - i]
    return a
#VERSION 4
def reverseStringV4(string4):
    

def main():
    string1 = input(str("Enter a string: "))
    reverseStringV1(string1)

    string2 = input(str("Enter a string: "))
    reverseStringV2(string2)
    print()

    string3 = input(str("Enter a string: "))
    reverseStringV3(string3)
    print(reverseStringV3(string3))
    
    string4 = input(str("Enter a string: "))
    reverseStringV4(string4)

if __name__ == '__main__':
    main()