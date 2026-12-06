def is_pangram(text, alphabet="abcdefghijklmnopqrstuvwxyz"):
    text = text.lower()
    for letter in alphabet:
        if letter not in text:
            return False
    return True


if __name__ == "__main__":
    phrase = ['Cwm fjord bank glyphs vext quiz', 'How vexingly quick daft zebras jump', 'Mr Jock, TV quiz PhD, bags few lynx']
    for a in phrase:
        print(is_pangram(a))
   