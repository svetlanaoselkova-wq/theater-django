"""Задача 4. Объединение списков без дубликатов.

Порядок первого появления: сначала элементы первого списка, затем второго.
Множество seen помогает быстро проверить, встречался ли элемент.
"""


def merge_unique(first, second):
    seen = set()
    result = []
    for item in first + second:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def main():
    n = int(input())
    first = list(map(int, input().split()))[:n]
    m = int(input())
    second = list(map(int, input().split()))[:m]
    print(*merge_unique(first, second))


if __name__ == '__main__':
    main()
