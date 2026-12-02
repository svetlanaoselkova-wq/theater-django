from random import randint
def main():
    number = randint(1, 100)
    while True:
        try:
            guess = int(input('Угадайте число от 1 до 100: '))
        except ValueError:
            print('Введите целое число.'); continue
        if guess < number: print('Загаданное число больше.')
        elif guess > number: print('Загаданное число меньше.')
        else:
            print('Вы угадали!'); break
if __name__ == '__main__': main()
