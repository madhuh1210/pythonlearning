def sum_digits(n):
    a = n % 10
    b = (n // 10) % 10
    c = (n // 100) % 10
    d = (n // 1000) % 10

    return a + b + c + d

print(sum_digits(1234))
