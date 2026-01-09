text = input("Введите предложение ")

while True:
    direction = input("Введите направление: шифрование или дешифрование ")
    if direction.lower() == "шифрование" or direction.lower() == "дешифрование":
        break
    else:
        print("Введите корректное направление")

while True:
    language = input("Введите язык: русский или английский ")
    if language.lower() == "русский" or language.lower() == "английский":
        break
    else:
        print("Введите корректный язык ")

while True:
    key = input("Введите шаг сдвига ")
    if key.isdigit():
        key = int(key)
        break
    else:
        print("Введите корректный шаг сдвига")

rus_big_start = 1040
rus_small_start = 1072
rus_size = 32

eng_big_start = 65
eng_small_start = 97
eng_size = 26

new_text = ""

if direction.lower() == "шифрование" and language.lower() == "русский":
    for i in range(len(text)):
        if text[i].isalpha():
            if text[i].isupper():
                new_symbol = chr(
                    (ord(text[i]) - rus_big_start + key) % rus_size + rus_big_start
                )
                new_text += new_symbol

            elif text[i].islower():
                new_symbol = chr(
                    (ord(text[i]) - rus_small_start + key) % rus_size + rus_small_start
                )
                new_text += new_symbol

        else:
            new_text += text[i]

elif direction.lower() == "дешифрование" and language.lower() == "русский":
    for i in range(len(text)):
        if text[i].isalpha():
            if text[i].isupper():
                new_symbol = chr(
                    (ord(text[i]) - rus_big_start - key) % rus_size + rus_big_start
                )
                new_text += new_symbol

            elif text[i].islower():
                new_symbol = chr(
                    (ord(text[i]) - rus_small_start - key) % rus_size + rus_small_start
                )
                new_text += new_symbol

        else:
            new_text += text[i]


if direction.lower() == "шифрование" and language.lower() == "английский":
    for i in range(len(text)):
        if text[i].isalpha():
            if text[i].isupper():
                new_symbol = chr(
                    (ord(text[i]) - eng_big_start + key) % eng_size + eng_big_start
                )
                new_text += new_symbol

            elif text[i].islower():
                new_symbol = chr(
                    (ord(text[i]) - eng_small_start + key) % eng_size + eng_small_start
                )
                new_text += new_symbol

        else:
            new_text += text[i]

elif direction.lower() == "дешифрование" and language.lower() == "английский":
    for i in range(len(text)):
        if text[i].isalpha():
            if text[i].isupper():
                new_symbol = chr(
                    (ord(text[i]) - eng_big_start - key) % eng_size + eng_big_start
                )
                new_text += new_symbol

            elif text[i].islower():
                new_symbol = chr(
                    (ord(text[i]) - eng_small_start - key) % eng_size + eng_small_start
                )
                new_text += new_symbol

        else:
            new_text += text[i]

print(new_text)
