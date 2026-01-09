text = input()
text_list = text.split()


alpha_len_list = []
for k in range(len(text_list)):
    alpha_len = 0
    for n in range(len(text_list[k])):
        if text_list[k][n].isalpha():
            alpha_len += 1
    alpha_len_list.append(alpha_len)

new_text_list = []

for i in range(len(text_list)):
    new_word = ""
    for j in range(len(text_list[i])):
        if text_list[i][j].isalpha():
            key = alpha_len_list[i]
            if text_list[i][j].isupper():
                if (ord(text_list[i][j]) + key) < 91:
                    new_symbol = chr(ord(text_list[i][j]) + key)
                    new_word += new_symbol
                else:
                    new_symbol = chr(((ord(text_list[i][j]) + key) % 91) + 65)
                    new_word += new_symbol

            elif text_list[i][j].islower():
                if (ord(text_list[i][j]) + key) < 123:
                    new_symbol = chr(ord(text_list[i][j]) + key)
                    new_word += new_symbol
                else:
                    new_symbol = chr(((ord(text_list[i][j]) + key) % 123) + 97)
                    new_word += new_symbol

        else:
            new_word += text_list[i][j]
    new_text_list.append(new_word)
new_text = " ".join(new_text_list)

print(new_text)
