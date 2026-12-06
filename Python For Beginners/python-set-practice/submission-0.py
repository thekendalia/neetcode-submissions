from typing import List

def contains_duplicate(words: List[str]) -> bool:
    start_length = len(words)
    to_set = set(words)
    set_length = len(to_set)
    if start_length == set_length:
        return False
    else:
        return True

# do not modify code below this line
print(contains_duplicate(["hello", "world", "hello"]))
print(contains_duplicate(["hello", "world", "i", "am", "great"]))
print(contains_duplicate(["hello", "hello", "hello"]))
print(contains_duplicate(["Hello", "hellooo", "hello"]))
