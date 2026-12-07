
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def nearest_prime(n):
    if is_prime(n):
        return n

    lower = n - 1
    upper = n + 1

    while True:
        if is_prime(lower):
            return lower

        if is_prime(upper):
            return upper

        lower -= 1
        upper += 1


print(nearest_prime(10))
