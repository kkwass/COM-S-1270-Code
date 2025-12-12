# Karlee Wasson   10-28-25
# COM S 1270 - 1
# Finds the minimum and maximum of user inputed numbers in a list


def get_string_list():
    str_list = []
    while True:
        user_input = input("Enter a string representing an integer or '*' to stop: ")
        if user_input == '*':
            break
        str_list.append(user_input)
    return str_list

def findMin(num_list):
    if not num_list:
        return None

    min_val = num_list[0]
    for num in num_list:
        if num < min_val:
            min_val = num
    return min_val

def findMax(num_list):
    if not num_list:
        return None

    max_val = num_list[0]
    for num in num_list:
        if num > max_val:
            max_val = num
    return max_val


def main():
    str_numbers = get_string_list()
    print(f"\nString list: {str_numbers}")

    numbers = []
    for s in str_numbers:
        try:
            numbers.append(int(s))
        except ValueError:
            print(f"Invalid input ignored: {s}")
    print(f"Integer list: {numbers}")

    if numbers:
        min_val = findMin(numbers)
        max_val = findMax(numbers)
        print(f"\nMinimum value: {min_val}")
        print(f"Maximum value: {max_val}")
    else:
        print("\nNo valid integers entered.")

if __name__ == "__main__":
    main()