def add_two_numbers() -> int:
    get_input = input()
    string_split = get_input.split(",")
    num1 = string_split[0]
    num2 = string_split[1]
    add = int(num1) + int(num2)

    return add




# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
