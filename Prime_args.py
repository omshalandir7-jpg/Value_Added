def prime_numbers(*nums):

    result = []

    for n in nums:

        if n > 1:
            count = 0

            for i in range(2, n):
                if n % i == 0:
                    count += 1
                    break

            if count == 0:
                result.append(n)

    return result


print(prime_numbers(10, 7, 13, 15, 2, 1, 9))