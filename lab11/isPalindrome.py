# Karlee Wasson   12-9-25
# COM S 1270
# Checks for palindromes (two ways)


def isPalindromeIterative(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

def isPalindromeRecursive(s):
    def helper(left, right):
        if left >= right:
            return True
        if s[left] != s[right]:
            return False
        return helper(left + 1, right - 1)
    return helper(0, len(s) - 1)

def main():
    user_input = input("Enter a string: ")

    iterative_result = isPalindromeIterative(user_input)
    print()
    print("isPalindromeIterative:", iterative_result)

    recursive_result = isPalindromeRecursive(user_input)
    print()
    print("isPalindromeRecursive:", recursive_result)

if __name__ == "__main__":
    main()
