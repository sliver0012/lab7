word1 = input("Enter the first word: ")
word2 = input("Enter the second word: ")

def longest_word(word1, word2):
    if len(word1) > len(word2):
        print(word1)
    elif len(word2) > len(word1):
        print(word2)
    else:
        print(word1)
        print(word2)

longest_word(word1, word2)

