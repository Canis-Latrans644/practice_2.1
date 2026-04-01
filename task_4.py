import datetime


def read_last_operations():
    try:
        file = open('resource/calculator.log', 'r', encoding='utf-8')
        lines = file.readlines()
        file.close()
        
        if len(lines) > 0:
            print('Последние 5 операций:')
            print('-' * 50)
           
            start_index = len(lines) - 5
            if start_index < 0:
                start_index = 0
            
            for i in range(start_index, len(lines)):
                print(lines[i].strip())
            print('-' * 50)
        else:
            print('Лог-файл пуст. Нет сохраненных операций.')
        print()
    except:
        print('Лог-файл еще не создан. Будет создан после первой операции.')
        print()


def write_to_log(operation_text):
    file = open('resource/calculator.log', 'a', encoding='utf-8')
    file.write(operation_text + '\n')
    file.close()


def clear_log():
    try:
        file = open('resource/calculator.log', 'w', encoding='utf-8')
        file.close()
        print('Лог-файл успешно очищен!')
    except:
        print('Ошибка при очистке лог-файла.')
    print()


def calculate(num1, num2, operation):
    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        if num2 == 0:
            return 'Ошибка: деление на ноль!'
        else:
            return num1 / num2
    else:
        return 'Ошибка: неверная операция!'


print('=' * 50)
print('КАЛЬКУЛЯТОР С ЛОГИРОВАНИЕМ')
print('=' * 50)
print()


read_last_operations()


while True:
    print('МЕНЮ:')
    print('1 - Выполнить вычисление')
    print('2 - Очистить лог-файл')
    print('3 - Выйти')
    print()
    
    choice = input('Выберите действие (1-3): ')
    print()
    
    if choice == '1':
        
        try:
            
            number1 = float(input('Введите первое число: '))
            number2 = float(input('Введите второе число: '))
            
            print('Доступные операции: +, -, *, /')
            operation = input('Введите операцию: ')
            print()
                      
            result = calculate(number1, number2, operation)
            
            
            if type(result) == str and 'Ошибка' in result:
                print(result)
            else:
                
                current_time = datetime.datetime.now()
                time_str = current_time.strftime('%Y-%m-%d %H:%M:%S')
                
                result_text = str(result)
               
                if result == int(result):
                    result_text = str(int(result))
                
                operation_text = f'{time_str} {number1} {operation} {number2} = {result_text}'
                
                print('РЕЗУЛЬТАТ:')
                print(f'{number1} {operation} {number2} = {result_text}')
                print()
                              
                write_to_log(operation_text)
                print('Операция сохранена в лог-файл!')
                
        except ValueError:
            print('Ошибка! Пожалуйста, введите корректные числа.')
        except:
            print('Произошла непредвиденная ошибка!')
        
        print()
    
    elif choice == '2':
      
        confirm = input('Вы уверены, что хотите очистить лог-файл? (да/нет): ')
        if confirm.lower() == 'да':
            clear_log()
        else:
            print('Очистка отменена.')
        print()
    
    elif choice == '3':
        print('До свидания!')
        break
    
    else:
        print('Неверный выбор! Попробуйте еще раз.')
        print()