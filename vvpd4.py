# Лабораторная работа №4

import random

# Переменные для хранения массива
array = []
rows = 0
cols = 0


def input_size(): # Функция для ввода размеров
    global rows, cols
    print("\nВвод размера массива")
    try:
        rows = int(input("Введите количество строк: "))
        cols = int(input("Введите количество столбцов: "))
        print(f'Размер массива установлен: {rows} строк, {cols} столбцов.')
    except ValueError:
        print("Ошибка, введите целое число.")


def create_array(): # Функция для создания массива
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


def view_array(): # Функция для показа массива
    if not array:
        print("Массив пуст. Сначала создайте его.")
        return
    print("\nВаш массив")
    for row in array:
        print(" ".join(f"{x:4}" for x in row))

# Функции


def task_1(): #
    # 1. В двумерном массиве заменить все элементы меньше 10, число 42.
    if not array:
        print("Массив пуст.")
        return
    for i in range(rows):
        for j in range(clos):
            if array[i][j] < 10:
                array[i][j] = 42
    print("Все элементы меньше 10 заменены на 42. Выберите пункт 3 - чтобы увидеть результат.")


def task_15():
    # 15. Требуется преобразовать матрицу: поэлементно вычесть последнюю строку из всех строк, кроме последней.
    if not array or rows < 2:
        print("Для этой функции нужно минимум 2 строки в массиве.")
        return
    last row = array[-1]
    for i in range(rows - 1):
        for j in range(cols)
            array[i][j] -= last_row[j]
    print("Последняя строка вычтена из остальных. Выберите пункт 3 - чтобы увидеть результат.")


def task_16():
    # 16. Вывести номера тех строк массива, в которых есть хотя бы один элемент, равный 10.
    if not array:
        print("Массив пуст.")
        return
    found = False
    print("Строки, содержащие число 10 (нумерация с 1): ")
    for i in range(rows):
        if 10 in array[i]:
            print(f"Строка {i + 1}")
            found = True
    if not found
        print("Нет таких строк.")


def task_21():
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


def tast_30():
    # 30. Сделать функцию, меняющую местами элементы матрицы симметрично побочной диагонали.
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
            task_1()
        elif choice == '2':
            task_15()
        elif choice == '3':
            task_16()
        elif choice == '4':
            task_21()
        elif choice == '5':
            task_30()
        elif choice == '0':
            break
        else:
            print("Неверный ввод.")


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


# Точка входа
if __name__ == "__main__":
    main()