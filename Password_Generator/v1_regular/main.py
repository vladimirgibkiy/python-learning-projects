import random

digits = "0123456789"
uppercase_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase_letters = "abcdefghijklmnopqrstuvwxyz"
punctuation = "!#$%&*+-=?@^_"
ambiguous = "il1Lo0O"
chars = ""

number_of_passwords = int(input("Какое количество паролей для генерации "))
password_len = int(input("Какая длина одного пароля "))

answer_digits = input("Включать ли цифры 0123456789 ")
if answer_digits.lower() == "да":
    chars += digits

answer_uppercase_letters = input(
    "Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ "
)
if answer_uppercase_letters.lower() == "да":
    chars += uppercase_letters

answer_lowercase_letters = input(
    "Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz "
)
if answer_lowercase_letters.lower() == "да":
    chars += lowercase_letters

answer_punctuation = input("Включать ли символы !#$%&*+-=?@^_ ")
if answer_punctuation.lower() == "да":
    chars += punctuation

answer_ambigious = input("Исключать ли неоднозначные символы ")
if answer_ambigious.lower() == "да":
    chars_without_ambigous = ""
    for i in range(len(chars)):
        if chars[i] not in ambiguous:
            chars_without_ambigous += chars[i]
    chars = chars_without_ambigous


def generate_password(password_len, chars):
    password = ""
    for k in range(password_len):
        random_symbol = random.randrange(0, len(chars))
        password += chars[random_symbol]
    return password


for j in range(number_of_passwords):
    print(generate_password(password_len, chars))
