# Karlee Wasson   9-25-25
# COM S 1270 1
# This code will take you on an Adventure (Story)!! 


def main():
    running = True
    while running: 
        print()
        print("Will you be our adventurer today?: [y], [n]: ")
        start = input("[Y]es, [N]o: ")
        print()
    
        if (start == 'N'):
            print("Oh, goodbye.")
            print()
            running = False
        if (start == 'Y'):
            print("Wonderful! Let us begin... ")
            print()
            print("     You find yourself awakening in an empty field.")
            print("You don't remember who you are or where you came from.")
            print("All you have on your person is a weird looking jewel and an ancient looking book.")
            print("You cannot gather any information on the objects. ")
            print("The book is in a language you cannot read.")
            print("At the moment you seem to only have two options to get help:")
            print()
            print("Head toward the direction of smoke from a supposed [camp]. ")
            print("Visit the [town] in the distance. ")
            print("Which do you choose?")
            option1 = (input(""))
            print()

            if option1 == 'town':
                print("    You chose to venture into the unknown town.")
                print("Unfortunately, after you set foot inside the gates, ")
                print("an undetectable magical signal was sent to whatever mage had cast it. ")
                print("It detected the odd gem you had with you. ")
                print("The mage found you in town, kidnapped you, ")
                print("stole your gem and book, and killed you. ")
                print("Turns out, you were supposed to be hiding those foreign items from this world. ")
                print()
                print("Game Over. - ENDING 1 ")
                print()
                print("Will you try again?")
                take2 = input("[Y]es, [N]o: ")
                if take2 == 'N':
                    running = False
                if take2 == 'Y':
                    running = True
            if option1 == 'camp':
                print("    You chose to travel the camp you suspect to be in the distance.")
                print("Once you near the edge of the camp, you hear two voices.")
                print("Do you [sneak] into the camp or [announce] your presence to the strangers?")
                camp = input("")
                if camp == 'sneak':
                    print("    You scared the strangers and they made quick work of your corpse... ")
                    print("Game Over. - ENDING 2 ")
                    print()
                    print("Will you try again?")
                    take2 = input("[Y]es, [N]o: ")
                    if take2 == 'N':
                        running = False
                    if take2 == 'Y':
                        running = True
                if camp == 'announce':
                    print("    You decide to make yourself known to the strangers. ")
                    print("They invite you to sit with them.")
                    print("You tell them about your missing memories.")
                    print("Eventually they ask about the items you have with you.")
                    print("Presenting them to the strangers, you find out that they know about them. ")
                    print("You find out that they are from another world, ")
                    print("supposedly where you would have come from.")
                    print("They offer to help you get back to your world, and you accept. ")
                    print()
                    print("Together, you travel using a map provided in the ancient book. ")
                    print("At the ending location, you end up using the jewel to return back home. ")
                    print()
                    print("Your Adventure Was Successful! - TRUE ENDING ")

                else:
                    print("ERROR, automatic loss! Restarting... ")
                    running = True

if __name__ == "__main__":
    main()