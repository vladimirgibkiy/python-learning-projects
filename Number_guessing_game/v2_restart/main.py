import random

print("Добро пожаловать в числовую угадайку")
counter = 1
border = int(input("Введите границу диапазона для выбора случайного числа "))
random_num = random.randint(1, border)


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
        answer = input("Хотите ещё раз сыграть в игру? ")
        if answer.lower() == "да":
            print("Добро пожаловать в числовую угадайку")
            counter = 1
            border = int(
                input("Введите границу диапазона для выбора случайного числа ")
            )
            random_num = random.randint(1, border)

        elif answer.lower() == "нет":
            print("Спасибо, что играли в числовую угадайку. Еще увидимся...")
            break
