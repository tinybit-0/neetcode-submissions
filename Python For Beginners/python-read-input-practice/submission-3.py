def add_two_numbers() -> int:
    add_list = input()
    add_list2 = add_list.split(",")
    sum = 0
    for i in add_list2:
        sum += int(i)
    return sum


# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
