def second_largest(*args):

    if len(args) < 2:
        return None

    unique_numbers = list(set(args))

    if len(unique_numbers) < 2:
        return None

    unique_numbers.sort(reverse=True)

    return unique_numbers[1]


print(second_largest(10, 20, 30, 40, 50))
print(second_largest(10))
print(second_largest(10, 10, 20, 30))