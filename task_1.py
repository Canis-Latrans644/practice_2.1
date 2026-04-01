
file = open("resource/text.txt", "w", encoding="utf-8")
file.write("Привет, это первая строка\n")
file.write("Вторая строка текста для моего файла\n")
file.write("Третья строка, тут немного слов\n")
file.write("Четвертая строка, она подлиннее, чем предыдущие\n")
file.write("Пятая строка, самая последняя\n")
file.close()

print("Файл создан!")
print()

file = open("resource/text.txt", "r", encoding="utf-8")
stroki = file.readlines()
file.close()

for i in range(len(stroki)):
    stroki[i] = stroki[i].strip()

kolichestvo_strok = len(stroki)

kolichestvo_slov = 0
for stroka in stroki:
    slova = stroka.split()
    kolichestvo_slov = kolichestvo_slov + len(slova)

samaya_dlinnaya = stroki[0]
for stroka in stroki:
    if len(stroka) > len(samaya_dlinnaya):
        samaya_dlinnaya = stroka

print("Результаты:")
print("Количество строк:", kolichestvo_strok)
print("Количество слов:", kolichestvo_slov)
print("Самая длинная строка:", samaya_dlinnaya)
print("Длина этой строки:", len(samaya_dlinnaya), "символов")
