# Karlee Wasson   11-4-25
# COM S 1270 1
# Prints the dictionary and a new sentence where each word is replaced with the random mapping.


import random

def create_word_swap_dict(words):
    unique_words = set(words)
    word_swap = {}
    for word in unique_words:
        word_swap[word] = random.choice(words)
    return word_swap

def swap_words(words, swap_dict):
    swapped_sentence = [swap_dict[word] for word in words]
    return " ".join(swapped_sentence)

def main():
    sentence = input("Enter a complete sentence: ")
    words = sentence.split()
    word_swap_dict = create_word_swap_dict(words)
    print("\nWord Swap Dictionary:")
    print(word_swap_dict)

    new_sentence = swap_words(words, word_swap_dict)
    print("\nSwapped Sentence:")
    print(new_sentence)

if __name__ == "__main__":
    main()