# Karlee Wasson   10-28-25
# COM S 1270 - 1
# Rotates a user inputed list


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


def rotateList(int_list, rot):
    if not int_list:
        return []

    rot = rot % len(int_list)
    if rot > 0:
        return int_list[-rot:] + int_list[:-rot]
    elif rot < 0:
        rot = abs(rot)
        return int_list[rot:] + int_list[:rot]
    else:
        return int_list


def main():
    int_list = get_int_list()
    print(f"\nOriginal list: {int_list}")

    try:
        rot = int(input("Enter an integer value for rot: "))
    except ValueError:
        print("Invalid input. rot must be an integer.")
        return

    rotated_list = rotateList(int_list, rot)
    print(f"Rotated list: {rotated_list}")

if __name__ == "__main__":
    main()