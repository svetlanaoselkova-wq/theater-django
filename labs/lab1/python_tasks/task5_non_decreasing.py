"""Задача 5. Длина самого длинного неубывающего фрагмента.

Один проход по списку: если очередное число не меньше предыдущего,
текущий фрагмент растёт, иначе начинается заново.
"""


def max_non_decreasing(numbers):
    if not numbers:
        return 0
    best = current = 1
    for prev, cur in zip(numbers, numbers[1:]):
        if cur >= prev:
            current += 1
        else:
            current = 1
        best = max(best, current)
    return best


def main():
    n = int(input())
    numbers = list(map(int, input().split()))[:n] if n > 0 else []
    print(max_non_decreasing(numbers))


if __name__ == '__main__':
    main()
