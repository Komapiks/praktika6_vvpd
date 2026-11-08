import random

# Переменные для хранения нашего массива
array = []
rows = 0
cols = 0

def input_size():
    global rows, cols
    print("\nВвод размера массива")
    try:
        rows = int(input("Введите количество строк: "))
        cols = int(input("Введите количество столбцов: "))
        print(f'Размер массива уставновлен: {rows} строк, {cols} столбцов.')
    except ValueError:
        print("Ошибка, введите целое число.")

# Главное меню
def main():
    while True:
        print("\n--- ГЛАВНОЕ МЕНЮ ---")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт меню: ")

        if choise = '1':
            input_size()
        elif choice = '2':
            print("Функция разрабатывается...")
        elif choice = '3':
            print("Функция разрабатывается...")
        elif choice = '4':
            print("Функция разрабатывается...")
        else:
            print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    main()