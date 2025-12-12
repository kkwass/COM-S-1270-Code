# Karlee Wasson   10-28-25
# COM S 1270 - 1
# Reverses a user inputed list according to anoter inputed number


def get_int_list():
    int_list = []
    while True:
        user_input = input("Enter an integer or '*' to stop: ")
        if user_input == '*':
            break
        try:
            value = int(user_input)
            int_list.append(value)
        except ValueError:
            print("Invalid input. Please enter an integer or '*'.")
    return int_list

def endNum(int_list, num):
    non_num_list = [x for x in int_list if x != num]
    num_list = [x for x in int_list if x == num]
    return non_num_list + num_list

def main():
    int_list = get_int_list()
    print(f"\nOriginal list: {int_list}")

    try:
        num = int(input("Enter an integer value for num: "))
    except ValueError:
        print("Invalid input. num must be an integer.")
        return

    new_list = endNum(int_list, num)
    print(f"Modified list: {new_list}")

if __name__ == "__main__":
    main()