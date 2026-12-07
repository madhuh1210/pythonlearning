
def divide(dividend, divisor):
    count = 0

    while dividend >= divisor:
        dividend -= divisor
        count += 1

    return count, dividend

print(divide(10, 5))
