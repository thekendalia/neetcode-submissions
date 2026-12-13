from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    top = scores[0][1]
    name = scores[0][0]
    for names, score in scores:
        if score > top:
            top = score
            name = names
    return name



# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))
