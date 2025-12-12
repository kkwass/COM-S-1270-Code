# Karlee Wasson   10-02-25
# COM S 1270 1
# Play a game called NIM, with Python!


import random

def main():
    print("NIMGRAB!")
    print("By: Karlee Wasson ")
    print("COM S 1270 1 ")
    print()
    running = True
    while running:
        start = input("Would you like to [P]lay, read the [R]ules, or [Q]uit?: ")
        print()

        if (start == 'P'):
            vs = input("Would you like to play vs. [h]uman or [c]omputer?: ")
            if (vs == 'h'):
                n = random.randint(20, 25)
                while True:
                    print(f'{n:2}', '|' * n)
                    v = int(input("Player 1 Turn!: "))
                    if not 1 <= v <= min(3, n):
                        continue

                    n -= v
                    if n == 0:
                        print()
                        print("Player 1 took the last item(s), Player 1 Lost")
                        print()
                        break

                    print(f'{n:2}', '|' * n)
                    v = int(input("Player 2 Turn!: "))
                    if not 1 <= v <= min(3, n):
                        continue

                    n -= v
                    if n == 0:
                        print()
                        print("Player 2 took the last item(s), Player 2 Lost")
                        print()
                        break

            if (vs == 'c'):
                n = random.randint(20, 25)
                while True:
                    print(f'{n:2}', '|' * n)
                    v = int(input("Your Turn!: "))
                    if not 1 <= v <= min(3, n):
                        continue

                    n -= v
                    if n == 0:
                        print()
                        print("You took the last item(s), You Lost")
                        print()
                        break
                    

                    print (f'{n:2}', '|' * n)
                    v = n % 4 or random.randint(1, min(3, n))
                    print("Computer Turn:", v)
                    n -= v
                    if n == 0:
                        print()
                        print("Computer took the last item(s), You Won")
                        print()
                        break
                

        if (start == 'R'):
            print("Objective:")
            print("You must take 1-3 number of items from the row.")
            print("The goal is to avoid being the player who has to take the last item!")
            print()
            running = True

        if (start == 'Q'):
            print()
            print("Goodbye.")
            print()
            break

    
if __name__ == '__main__':
    main()