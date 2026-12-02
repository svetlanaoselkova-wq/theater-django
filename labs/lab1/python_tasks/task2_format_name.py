"""Задача 2. Форматирование ФИО.

format_name(last, first, middle=None) возвращает
«Фамилия И.О.», если есть отчество, и «Фамилия Имя», если его нет.
"""


def format_name(last, first, middle=None):
    if middle:
        return f'{last} {first[0]}.{middle[0]}.'
    return f'{last} {first}'


def main():
    m = int(input())
    for _ in range(m):
        parts = input().split()
        print(format_name(*parts))


if __name__ == '__main__':
    main()
