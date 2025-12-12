# Karlee Wasson   12-9-25
# COM S 1270
# Reverses strings (two ways)


def reverseIterative(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str  
    return reversed_str

def reverseRecursive(s):
    if len(s) <= 1:
        return s
    return s[-1] + reverseRecursive(s[:-1])

def main():
    user_input = input("Enter a string: ")

    iterative_output = reverseIterative(user_input)
    print()
    print("reverseIterative:", iterative_output)

    recursive_output = reverseRecursive(user_input)
    print()
    print("reverseRecursive:", recursive_output)

if __name__ == "__main__":
    main()