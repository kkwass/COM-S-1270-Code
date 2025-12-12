# Karlee Wasson   12-9-25
# COM S 1270
# Solves fizzbuzz problem (two ways)


def fizzBuzzModulus(n):
    output = []

    for i in range(1, n + 1):
        result = ""
        if i % 3 == 0:
            result += "Fizz"
        if i % 5 == 0:
            result += "Buzz"
        if i % 7 == 0:
            result += "Bazz"
        if result == "":
            result = str(i)

        output.append(result)
    return output

def fizzBuzzDict(n):
    output = []
    rules = {3: "Fizz", 5: "Buzz", 7: "Bazz"}

    for i in range(1, n + 1):
        result = ""
        for key in rules:
            if i % key == 0:
                result += rules[key]
        if result == "":
            result = str(i)

        output.append(result)
    return output

def main():
    n = int(input("Enter an integer: "))
    mod_result = fizzBuzzModulus(n)
    print()
    print("fizzBuzzModulus result:")
    print(mod_result)

    dict_result = fizzBuzzDict(n)
    print()
    print("fizzBuzzDict result:")
    print(dict_result)

if __name__ == "__main__":
    main()
