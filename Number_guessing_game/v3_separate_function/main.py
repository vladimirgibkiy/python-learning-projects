import random


def new_game():
    print("Добро пожаловать в числовую угадайку")
    border = int(input("Введите границу диапазона: "))
    random_num = random.randint(1, border)
    counter = 1
    return border, random_num, counter


# В начале:
border, random_num, counter = new_game()


def is_valid(num, border):

    if num.isdigit() and 1 <= int(num) <= border:
        return True

    else:
        return False


while True:

    while True:
        num = input("Введите с клавиатуры второе число ")

        if is_valid(num, border):
            num = int(num)
            break
        else:
            print("А может быть все-таки введем целое число из заданного диапазона? ")

    if num < random_num:
        print("Ваше число меньше загаданного, попробуйте еще разок")
        counter += 1

    elif num > random_num:
        print("Ваше число больше загаданного, попробуйте еще разок")
        counter += 1

    elif num == random_num:
        print("Вы угадали, поздравляем!")
        print(f"Количество попыток {counter}")
        while True:
            answer = input("Хотите ещё раз сыграть в игру? ").lower()
            if answer == "да":
                border, random_num, counter = new_game()
                break

            elif answer == "нет":
                print("Спасибо за игру!")
                exit()
            else:
                print('Пожалуйста, ответьте "да" или "нет"')
