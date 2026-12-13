from typing import List


def create_list_of_odds(n: int) -> List[int]:
    n_list = []
    for i in range(n + 1):
        if i % 2:
            n_list.append(i)
    return n_list

# do not modify below this line
print(create_list_of_odds(1))
print(create_list_of_odds(5))
print(create_list_of_odds(6))
print(create_list_of_odds(10))
