from typing import List


def sort_words(words: List[str]) -> List[str]:
    n_list = []
    for i in words:
        n_list.append(i)
    n_list.sort()
    return n_list


def sort_numbers(numbers: List[int]) -> List[int]:
    n_list = []
    for i in numbers:
        n_list.append(i)
    n_list.sort(key = lambda value: abs(value), reverse = True)
    return n_list


# do not modify below this line
original_words = ["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]

print(original_words)
print(sort_words(original_words))

original_numbers = [1, -5, -3, 2, 4, 11, -19, 9, -2, 5, -6, 7, -4, 2, 6]

print(original_numbers)
print(sort_numbers(original_numbers))
