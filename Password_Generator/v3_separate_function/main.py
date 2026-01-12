import random

digits = "0123456789"
uppercase_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase_letters = "abcdefghijklmnopqrstuvwxyz"
punctuation = "!#$%&*+-=?@^_"
ambiguous = "il1Lo0O"


def data_entry():
    chars = ""

    while True:
        number_of_passwords = input("Какое количество паролей для генерации ")
        if number_of_passwords.isdigit():
            number_of_passwords = int(number_of_passwords)
            break
        else:
            print("Введите корректное количество паролей")

    while True:
        password_len = input("Какая длина одного пароля ")
        if password_len.isdigit():
            password_len = int(password_len)
            break
        else:
            print("Введите корректную длину одного пароля")

    while True:
        answer_digits = input("Включать ли цифры 0123456789 ")
        if answer_digits.lower() == "да":
            chars += digits
            break
        elif answer_digits.lower() == "нет":
            break
        else:
            print("Введите корректный ответ ")

    while True:
        answer_uppercase_letters = input(
            "Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ "
        )
        if answer_uppercase_letters.lower() == "да":
            chars += uppercase_letters
            break
        elif answer_uppercase_letters.lower() == "нет":
            break
        else:
            print("Введите корректный ответ ")

    while True:
        answer_lowercase_letters = input(
            "Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz "
        )
        if answer_lowercase_letters.lower() == "да":
            chars += lowercase_letters
            break
        elif answer_lowercase_letters.lower() == "нет":
            break
        else:
            print("Введите корректный ответ ")

    while True:
        answer_punctuation = input("Включать ли символы !#$%&*+-=?@^_ ")
        if answer_punctuation.lower() == "да":
            chars += punctuation
            break
        elif answer_punctuation.lower() == "нет":
            break
        else:
            print("Введите корректный ответ ")

    while True:
        answer_ambigious = input("Исключать ли неоднозначные символы ")
        if answer_ambigious.lower() == "да":
            chars_without_ambigous = ""
            for i in range(len(chars)):
                if chars[i] not in ambiguous:
                    chars_without_ambigous += chars[i]
            chars = chars_without_ambigous
            break
        elif answer_ambigious.lower() == "нет":
            break
        else:
            print("Введите корректный ответ ")
    return number_of_passwords, password_len, chars


number_of_passwords, password_len, chars = data_entry()


def generate_password(password_len, chars):
    password = ""
    for k in range(password_len):
        random_symbol = random.randrange(0, len(chars))
        password += chars[random_symbol]
    return password


while len(chars) == 0:
    print("Заполните пароль какими-то значениями ")
    number_of_passwords, password_len, chars = data_entry()

for j in range(number_of_passwords):
    print(generate_password(password_len, chars))
