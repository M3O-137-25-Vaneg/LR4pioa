import random

def load_set(filename):
    try:
        with open(filename, 'r') as f:
            return set(f.read().split())
    except:
        print("Ошибка чтения файла")
        return set()

def union(a, b):
    return a | b

def intersection(a, b):
    return a & b

def difference(a, b):
    return a - b

def cartesian_product(a, b):
    return {(x, y) for x in a for y in b}

def selection(s):
    value = input("Введите элемент для фильтрации: ")
    return {x for x in s if value in x}

def projection(s):
    return {x[0] for x in s if isinstance(x, tuple)}

def join(a, b):
    result = set()
    for x in a:
        for y in b:
            if isinstance(x, tuple) and isinstance(y, tuple):
                if x[-1] == y[0]:
                    result.add(x + y[1:])
    return result

def division(rel, div):
    result = set()

    # получаем все возможные x
    x_values = {x for x, y in rel}

    for x in x_values:
        if all((x, y) in rel for y in div):
            result.add(x)

    return result

def start_calc(file1, file2):
    A = load_set(file1)
    B = load_set(file2)

    while True:
        print("\nВыберите операцию:")
        print("1 - Объединение")
        print("2 - Пересечение")
        print("3 - Вычитание")
        print("4 - Декартово произведение")
        print("5 - Выборка")
        print("6 - Проекция")
        print("7 - Соединение")
        print("8 - Деление")
        print("0 - Выход")

        choice = input(">> ")

        if choice == "0" or choice.lower() == "exit":
            break

        elif choice == "1":
            print(union(A, B))

        elif choice == "2":
            print(intersection(A, B))

        elif choice == "3":
            print(difference(A, B))

        elif choice == "4":
            print(cartesian_product(A, B))

        elif choice == "5":
            print(selection(A))

        elif choice == "6":
            print(projection(cartesian_product(A, B)))

        elif choice == "7":
            print(join(cartesian_product(A, B), cartesian_product(B, A)))

        elif choice == "8":
            print(division(cartesian_product(A, B), B))

        else:
            print("Неверный ввод")

# запуск
start_calc("set1.txt", "set2.txt")