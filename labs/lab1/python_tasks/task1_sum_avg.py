"""Задача 1. Сумма и среднее для смешанных значений.

Вход: число n, затем строка из n токенов (целые, вещественные, True/False).
Выход: сумма и среднее (среднее — 6 знаков после запятой). True = 1, False = 0.
"""


def to_number(token):
    """Превращает токен в число: True/False -> 1/0, иначе int или float."""
    if token == 'True':
        return 1
    if token == 'False':
        return 0
    if '.' in token or 'e' in token.lower():
        return float(token)
    return int(token)


def sum_and_average(tokens):
    numbers = [to_number(t) for t in tokens]
    total = sum(numbers)
    return total, total / len(numbers)


def main():
    n = int(input())
    tokens = input().split()[:n]
    total, average = sum_and_average(tokens)
    print(total, f'{average:.6f}')


if __name__ == '__main__':
    main()
