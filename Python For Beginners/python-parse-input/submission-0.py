from typing import List

def read_integers() -> List[int]:
    response = input()
    strip = response.split(",")
    num_list = []

    for i in strip:
        num_list.append(int(i))
    return num_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
