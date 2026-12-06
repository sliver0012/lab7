words_list = input("Enter a list of words separated by spaces: ").split()
n = int(input("Enter the minimum length of words to print: "))

def print_long_words(words, n):
    for word in words:
        if len(word) > n:
            print(word, end=" ")
print_long_words(words_list, n)