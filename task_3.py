file = open('resource/products.csv', 'w', encoding='utf-8')
file.write('Название,Цена,Количество\n')
file.write('Яблоки,100,50\n')
file.write('Бананы,80,30\n')
file.write('Молоко,120,20\n')
file.write('Хлеб,40,100\n')
file.close()

print('Файл products.csv создан!')
print()

def read_file():
    file = open('resource/products.csv', 'r', encoding='utf-8')
    lines = file.readlines()
    file.close()
    return lines

def save_file(data):
    file = open('resource/products.csv', 'w', encoding='utf-8')
    for line in data:
        file.write(line)
    file.close()

while True:
    print('=' * 40)
    print('МЕНЮ ПРОГРАММЫ:')
    print('1 - Показать все товары')
    print('2 - Добавить новый товар')
    print('3 - Найти товар по названию')
    print('4 - Рассчитать общую стоимость')
    print('5 - Выход')
    print('=' * 40)
    
    choice = input('Выберите действие (1-5): ')
    print()
    
    if choice == '1':

        lines = read_file()
        for line in lines:
            print(line.strip())
        print()
    
    elif choice == '2':

        name = input('Введите название товара: ')
        price = input('Введите цену товара: ')
        quantity = input('Введите количество товара: ')
        
        try:
            price = int(price)
            quantity = int(quantity)

            lines = read_file()
            
            new_line = name + ',' + str(price) + ',' + str(quantity) + '\n'
            lines.append(new_line)

            save_file(lines)
            
            print('Товар "' + name + '" успешно добавлен!')
        except:
            print('Ошибка! Цена и количество должны быть числами!')
        print()
    
    elif choice == '3':

        search = input('Введите название товара для поиска: ')
        lines = read_file()
        
        found = False
        for i in range(1, len(lines)): 
            line = lines[i].strip()
            parts = line.split(',')
            product_name = parts[0]
            
            if product_name.lower() == search.lower():
                print('Товар найден!')
                print('Название:', parts[0])
                print('Цена:', parts[1])
                print('Количество:', parts[2])
                found = True
                break
        
        if found == False:
            print('Товар "' + search + '" не найден!')
        print()
    
    elif choice == '4':
    
        lines = read_file()
        total_cost = 0
        
        for i in range(1, len(lines)): 
            line = lines[i].strip()
            parts = line.split(',')
            
            price = int(parts[1])
            quantity = int(parts[2])
            
            cost = price * quantity
            total_cost = total_cost + cost
            
            print(parts[0], ':', price, '×', quantity, '=', cost)
        
        print('-' * 30)
        print('Общая стоимость всех товаров:', total_cost, 'руб.')
        print()
    
    elif choice == '5':
        print('Программа завершена!')
        break
    
    else:
        print('Неверный выбор! Попробуйте еще раз.')
        print()