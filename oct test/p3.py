numbers = [12, 45, 7, 45, 30, 22, 30]

first = numbers[0]
second = 0

for n in numbers:
    if n >first:
        second= first
        first= n
    elif n<first:
        if n >second:
            second= n

print(second)