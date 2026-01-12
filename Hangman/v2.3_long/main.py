import random

category_list = ["Животные", "Фрукты", "Цвета"]
word_list1 = ["Медведь", "Лиса", "Крот", "Тигр", "Лев", "Барсук"]
word_list2 = ["Лимон", "Апельсин", "Банан", "Ананас", "Грейпфрут"]
word_list3 = ["Синий", "Красный", "Белый", "Оранжевый"]


def get_word():

    category = random.choice(category_list)

    if category == "Животные":
        word = random.choice(word_list1).upper()

    elif category == "Фрукты":
        word = random.choice(word_list2).upper()

    else:
        word = random.choice(word_list3).upper()

    part_word = word[1:][:-1]
    return word, part_word, category


# функция получения текущего состояния
def display_hangman(tries):
    stages = [
        # финальное состояние: голова, торс, обе руки, обе ноги, обе ступни
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |    _/ \\_
                   -
                """,
        # голова, торс, обе руки, обе ноги, одна ступня
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |    _/ \\
                   -
                """,
        # голова, торс, обе руки, одна нога
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / 
                   -
                """,
        # голова, торс, обе руки
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |      
                   -
                """,
        # голова, торс и одна рука
        """
                   --------
                   |      |
                   |      O
                   |     \\|
                   |      |
                   |     
                   -
                """,
        # голова и торс
        """
                   --------
                   |      |
                   |      O
                   |      |
                   |      |
                   |     
                   -
                """,
        # голова
        """
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |     
                   -
                """,
        # вертикальный шест, горизонтальная планка, веревка
        """
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |     
                   -
                """,
        # вертикальный шест, горизонтальная планка
        """
                   --------
                   |      
                   |      
                   |    
                   |      
                   |     
                   -
                """,
        # начальное состояние: вертикальный шест
        """
                   
                   |      
                   |      
                   |    
                   |      
                   |     
                   -
                """,
    ]
    return stages[tries]


def play():

    print("Давай играть в угадайку слов!")
    print(display_hangman(9))
    print(f"Подсказка. Слово из категории {category}")
    underscore = "_" * len(part_word)
    word_completion = word[0] + underscore + word[-1]
    print(word_completion)

    tries = 9
    hidden_letters = []
    hidden_words = []

    while True:
        answer = input("Вы хотите ввести букву или слово? ").lower()

        if answer == "букву":

            while True:
                letter = input("Введите букву ").upper()

                if letter in hidden_letters:
                    print("Введите букву, которую не вводили ранее")

                elif (
                    letter.isalpha()
                    and len(letter) == 1
                    and letter not in hidden_letters
                ):
                    hidden_letters.append(letter)
                    break
                else:
                    print("Введите одну букву (другой символ не подойдет)")

            word_completion_clone = ""

            finded = False
            for i in range(len(part_word)):
                finded_in_current_position = False

                for j in range(len(hidden_letters)):
                    if hidden_letters[j] == part_word[i]:
                        finded_in_current_position = True
                        word_completion_clone += hidden_letters[j]

                    if hidden_letters[-1] == part_word[i]:
                        finded = True

                if (
                    finded_in_current_position == False
                ):  # если на конкретной позиции в слове нет заданной буквы
                    word_completion_clone += "_"

            if finded == False:  # если ни на одной позиции в слове нет загаданной буквы
                tries -= 1
                print("Неверная буква")
                print(f"Подсказка. Слово из категории {category}")
                print(display_hangman(tries))

            word_completion = word_completion_clone
            print(word[0] + word_completion + word[-1])

            if word_completion == part_word:
                print("Поздравляем, вы угадали слово! Вы победили!")
                break
            if tries == 0:
                print("Вы проиграли!")
                print(f"Загаданное слово {word}")
                break

        elif answer == "слово":

            while True:

                flag_isalpha = True
                flag_len = True

                entered_word = input("Введите слово ").upper()

                if entered_word in hidden_words:
                    print("Введите слово, которое не вводили ранее")

                else:
                    for k in range(len(entered_word)):
                        if entered_word[k].isalpha() == False:
                            flag_isalpha = False

                    if len(entered_word) != len(word):
                        flag_len = False

                    if flag_len == True and flag_isalpha == True:
                        hidden_words.append(entered_word)
                        break
                    else:
                        print("Введите слово верной длины, состоящее только из букв")

            if entered_word == word:
                print("Поздравляем, вы угадали слово! Вы победили!")
                break
            else:
                tries -= 1
                print("Неверное слово")
                print(f"Подсказка. Слово из категории {category}")
                print(display_hangman(tries))
                if tries == 0:
                    print("Вы проиграли!")
                    print(f"Загаданное слово {word}")
                    break

        else:
            print("Выберите что хотите ввести, букву или слово")


word, part_word, category = get_word()

play()

while True:
    answer = input("Хотите играть сыграть еще раз? ").lower()
    if answer == "да":
        word, part_word, category = get_word()
        play()
    elif answer == "нет":
        print("Спасибо за игру. До свидания.")
        break
    else:
        print("Введите ответ да или нет")
