# Karlee Wasson   10-28-25
# COM S 1270 - 1
# Takes user input as strings in a list, and checks if it is a palindrome list.


def stringList():
    user_list = []
    while True:
        user_input = input("Enter a string ('*' to stop): ")
        if user_input == '*':
            break
        user_list.append(user_input)
    return user_list

def palindromeList(lst):
    length = len(lst)
    for i in range(length // 2):
        if lst[i] != lst[length - 1 - i]:
            return False
    return True

def main():
    palList = stringList()
    result = palindromeList(palList)
    print("palList:", result)

if __name__ == "__main__":
    main()