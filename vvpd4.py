import random

# Переменные для хранения массива
array = []
rows = 0
cols = 0


def input_size():
    global rows, cols
    print("\nВвод размера массива")
    try:
        rows = int(input("Введите количество строк: "))
        cols = int(input("Введите количество столбцов: "))
        print(f'Размер массива установлен: {rows} строк, {cols} столбцов.')
    except ValueError:
        print("Ошибка, введите целое число.")


def create_array():
    global array, rows, cols
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива.")
        return

    print("\n Создание массива.")
    print("1. В ручную.")
    print("2. Автоматически.")
    print("3. Назад.")

    choice = input("Выберите способ: ")

    if choice == "1":
        array = []
        print("Введите элементы массива:")
        for i in range(rows):
            row = []
            for j in range(cols):
                val = int(input(f'Элемент [{i}][{j}]: '))
                row.append(val)
            array.append(row)
        print("Массив успешно создан вручную.")
    elif choice == '2':
        array = [[random.randint(0, 100) for _ in range(cols)] for _ in range(rows)]
        print("Массив успешно создан автоматически.")
    elif choice == '3':
        return
    else:
        print("Неверный выбор.")


def view_array():
    if not array:
        print("Массив пуст. Сначала создайте его.")
        return
    print("\nВаш массив")
    for row in array:
        print(" ".join(f"{x:4}" for x in row))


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

        if choice == '1':
            input_size()
        elif choice == '2':
            create_array()
        elif choice == '3':
            view_array()
        elif choice == '4':
            print("Функция разрабатывается...")
        elif choice == '5':
            print("Выход из программы...")
            break
        else:
            print("Неверный ввод, попробуйте снова.")


if __name__ == "__main__":
    main()