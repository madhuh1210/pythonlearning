
n = int(input("Enter a positive integer: "))

count = 0

while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = (n * 3) + 1

    count += 1

print("Total steps:", count)
