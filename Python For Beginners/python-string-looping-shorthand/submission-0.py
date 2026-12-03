def print_string_characters(word1: str, word2: str) -> None:
    num = 0
    length = len(word1)
    for i in word1:
        print(i)
        num = num + 1
    while num >= length:
        for i in word2:
            print(i)
        break



# do not modify below this line
print_string_characters("Hello, World!", "Good Job!")
