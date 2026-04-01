file = open('resource/students.txt', 'r', encoding='utf-8')
stroki = file.readlines()
file.close()

studenty = []
srednie_balli = []

for stroka in stroki:

    stroka = stroka.strip()
    
    if ':' in stroka:
        chast = stroka.split(':')
        imya = chast[0]
        ocenki_str = chast[1]
    
        ocenki_spisok = ocenki_str.split(',')
        ocenki_chisla = []
        
        for o in ocenki_spisok:
            ocenki_chisla.append(int(o))
     
        summa = 0
        for o in ocenki_chisla:
            summa = summa + o

        sredniy = summa / len(ocenki_chisla)

        studenty.append(imya)
        srednie_balli.append(sredniy)

file_result = open('resource/result.txt', 'w', encoding='utf-8')

print('Студенты со средним баллом выше 4.0:')
print()

for i in range(len(studenty)):
    if srednie_balli[i] > 4.0:
        file_result.write(studenty[i] + ' - ' + str(srednie_balli[i]) + '\n')
        print(studenty[i], '-', srednie_balli[i])

file_result.close()
print()

max_ball = srednie_balli[0]
max_student = studenty[0]

for i in range(len(studenty)):
    if srednie_balli[i] > max_ball:
        max_ball = srednie_balli[i]
        max_student = studenty[i]

print('Студент с наивысшим средним баллом:')
print(max_student, '-', max_ball)