text = input()
text_list = text.split()

eng_big_start = 65
eng_small_start = 97
eng_size = 26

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
                new_symbol = chr(
                    (ord(text_list[i][j]) - eng_big_start + key) % eng_size
                    + eng_big_start
                )
                new_word += new_symbol

            elif text_list[i][j].islower():
                new_symbol = chr(
                    (ord(text_list[i][j]) - eng_small_start + key) % eng_size
                    + eng_small_start
                )
                new_word += new_symbol

        else:
            new_word += text_list[i][j]
    new_text_list.append(new_word)
new_text = " ".join(new_text_list)

print(new_text)
