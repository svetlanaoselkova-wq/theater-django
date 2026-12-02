"""Задача 3. Разворот подстроки по срезу.

Дана строка s и границы i, j — разворачиваем подстроку s[i:j].
"""


def reverse_slice(s, i, j):
    return s[:i] + s[i:j][::-1] + s[j:]


def main():
    s = input()
    i, j = map(int, input().split())
    print(reverse_slice(s, i, j))


if __name__ == '__main__':
    main()
