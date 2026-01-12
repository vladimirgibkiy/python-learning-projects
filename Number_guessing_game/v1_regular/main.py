import random


print("Добро пожаловать в числовую угадайку")
counter = 0

border = int(input("Введите границу диапазона для выбора случайного числа "))
random_num = random.randint(1, border)
num = input("Введите с клавиатуры второе число ")


def is_valid(num):

    if num.isdigit() and 1 <= int(num) <= border:
        return True

    else:
        return False


while True:

    print(is_valid(num))

    while True:
        if is_valid(num) == True:
            num = int(num)
            break
        else:
            print("А может быть все-таки введем целое число из заданного диапазона? ")
            num = input()

    if num < random_num:
        print("Ваше число меньше загаданного, попробуйте еще разок")
        counter += 1

    elif num > random_num:
        print("Ваше число больше загаданного, попробуйте еще разок")
        counter += 1

    elif num == random_num:
        print("Вы угадали, поздравляем!")
        print(f"Количество попыток {counter}")
        print("Спасибо, что играли в числовую угадайку. Еще увидимся...")
        random_num = random.randint(1, border)

    num = input()
