#вариант 4
import random # Импортируем модуль random для генерации случайных чисел
from itertools import combinations # Импортируем функцию combinations из модуля itertools для генерации комбинаций

random_tuples = [tuple(random.randint(-10, 10) for _ in range(4)) for _ in range(20)] # Создаём список из 20 кортежей, каждый из которых содержит 4 случайных целых числа от -10 до 10
print(random_tuples)
unique_combinations = set() # Создаём пустое множество для хранения уникальных комбинаций
for t in random_tuples: # Перебираем каждый кортеж в списке random_tuples
    for r in range(1, len(t) + 1): # Перебираем возможные длины комбинаций от 1 до длины кортежа
        for combo in combinations(t, r): # Генерируем все возможные комбинации длины r из элементов кортежа t
            unique_combinations.add(combo) # Добавляем комбинацию в множество unique_combinations (автоматически исключаются дубликаты)
unique_combinations = list(unique_combinations) # Преобразуем множество уникальных комбинаций в список кортежей
print("Уникальные комбинации:") # Выводим заголовок для уникальных комбинаций
for combo in unique_combinations: # Перебираем и выводим каждую уникальную комбинацию
    print(combo)

user_number = int(input("\nВведите целое число: ")) # Запрашиваем у пользователя ввод целого числа
count_pairs = 0 # Инициализируем счётчик для подсчёта количества пар
for t in random_tuples: # Перебираем каждый кортеж в списке random_tuples
    for i in range(len(t)): # Перебираем индексы элементов в кортеже t
        for j in range(i + 1, len(t)): # Перебираем индексы элементов, следующие за i, чтобы избежать повторений
            if t[i] + t[j] < user_number: # Проверяем, меньше ли сумма элементов t[i] и t[j] заданного пользователем числа
                count_pairs += 1 # Увеличиваем счётчик пар, если условие выполнено
print(f"Количество пар, сумма которых меньше {user_number}: {count_pairs}") # Выводим количество пар, сумма которых меньше заданного пользователем числа

