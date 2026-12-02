from random import choice
QUESTIONS = [('Вишнёвый сад', 'Чехов'), ('Ревизор', 'Гоголь'), ('Гроза', 'Островский'), ('Гамлет', 'Шекспир')]
def check_answer(answer, expected):
    return answer.strip().casefold().replace('ё', 'е') == expected.casefold().replace('ё', 'е')
def main():
    title, author = choice(QUESTIONS)
    for attempt in range(1, 4):
        answer = input(f'Кто написал пьесу «{title}»? Введите фамилию: ')
        if check_answer(answer, author):
            print(f'Верно! Попыток: {attempt}')
            break
        print('Подсказка: первая буква — ' + author[0])
    else: print('Правильный ответ: ' + author)
if __name__ == '__main__': main()
