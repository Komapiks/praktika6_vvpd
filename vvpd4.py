import random

array = []
rows = 0
cols = 0


def read_number(prompt, minimum=None):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Введите целое число.")
            continue
        if minimum is None or number >= minimum:
            return number
        print("Размер должен быть больше нуля.")


def input_size():
    global rows, cols, array
    new_rows = read_number("Введите количество строк: ", 1)
    new_cols = read_number("Введите количество столбцов: ", 1)
    if (new_rows, new_cols) != (rows, cols):
        array = []
        rows, cols = new_rows, new_cols
    print(f"Размер массива: {rows} x {cols}")


def create_array():
    global array
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива.")
        return

    print("\n Создание массива.")
    print("1. Вручную.")
    print("2. Автоматически.")
    print("3. Назад.")

    choice = input("Выберите способ: ")

    if choice == "1":
        array = []
        print("Введите элементы массива:")
        for i in range(rows):
            row = []
            for j in range(cols):
                val = read_number(f'Элемент [{i}][{j}]: ')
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



def replace_small():
    if not array:
        print("Массив пуст.")
        return
    for i in range(rows):
        for j in range(cols):
            if array[i][j] < 10:
                array[i][j] = 42
    print("Все элементы меньше 10 заменены на 42. Выберите пункт 3 - чтобы увидеть результат.")


def subtract_last_row():
    if not array or rows < 2:
        print("Для этой функции нужно минимум 2 строки в массиве.")
        return
    last_row = array[-1]
    for i in range(rows - 1):
        for j in range(cols):
            array[i][j] -= last_row[j]
    print("Последняя строка вычтена из остальных. Выберите пункт 3 - чтобы увидеть результат.")


def find_tens():
    if not array:
        print("Массив пуст.")
        return
    found = False
    print("Строки, содержащие число 10 (нумерация с 1): ")
    for number, row in enumerate(array, 1):
        if 10 in row:
            print(f"Строка {number}")
            found = True
    if not found:
        print("Нет таких строк.")


def best_column():
    if not array:
        print("Массив пуст.")
        return
    max_sum = -float('inf')
    best_col_index = 0

    for j in range(cols):
        current_sum = sum(array[i][j] for i in range(rows))
        if current_sum > max_sum:
            max_sum = current_sum
            best_col_index = j
    print(f'Столбец с наибольшей суммой - это столбец {best_col_index + 1} (сумма = {max_sum}). ')


def reflect_matrix():
    if not array:
        print("Массив пуст.")
        return
    if rows != cols:
        print("Для этой функции матрица должна быть квадратной (число строк = числу столбцов).")
        return
    for i in range(rows):
        for j in range(cols - 1 - i):
            array[i][j], array[cols - 1 - j][rows - 1 - i] = array[cols - 1 - j][rows - 1 - i], array[i][j]
    print("Элементы симметрично побочной диагонали поменялись местами.")


def function_menu():
    while True:
        print("\n--- ВЫПОЛНЕНИЕ ФУНКЦИЙ (Вариант 14) ---")
        print("1. Заменить элементы < 10 на 42")
        print("2. Вычесть последнюю строку из всех остальных")
        print("3. Вывести номера строк, где есть число 10")
        print("4. Найти столбец с наибольшей суммой")
        print("5. Поменять местами элементы симметрично побочной диагонали")
        print("0. Назад в главное меню")

        choice = input("Выберите функцию: ")

        if choice == '1':
            replace_small()
        elif choice == '2':
            subtract_last_row()
        elif choice == '3':
            find_tens()
        elif choice == '4':
            best_column()
        elif choice == '5':
            reflect_matrix()
        elif choice == '0':
            break
        else:
            print("Неверный ввод.")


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
            function_menu()
        elif choice == '5':
            print("Выход из программы...")
            break
        else:
            print("Неверный ввод, попробуйте снова.")


if __name__ == "__main__":
    main()
