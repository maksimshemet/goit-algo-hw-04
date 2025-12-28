import timeit
import random
import copy
from typing import List, Callable


def merge_sort(arr: List[int]) -> List[int]:
    """
    Алгоритм сортування злиттям (Merge Sort)
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    """Допоміжна функція для злиття двох відсортованих масивів"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def insertion_sort(arr: List[int]) -> List[int]:
    """
    Алгоритм сортування вставками (Insertion Sort)
    """
    arr = copy.deepcopy(arr)  # Створюємо копію, щоб не змінювати оригінал
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def timsort_builtin(arr: List[int]) -> List[int]:
    """
    Використання вбудованого Timsort через функцію sorted()
    """
    return sorted(arr)


def generate_test_data(size: int, data_type: str) -> List[int]:
    """
    Генерує тестові дані різних типів
    
    Args:
        size: розмір масиву
        data_type: тип даних ('random', 'sorted', 'reverse', 'partially_sorted')
    """
    if data_type == 'random':
        return [random.randint(1, 10000) for _ in range(size)]
    elif data_type == 'sorted':
        return list(range(1, size + 1))
    elif data_type == 'reverse':
        return list(range(size, 0, -1))
    elif data_type == 'partially_sorted':
        arr = list(range(1, size + 1))
        # Перемішуємо кожен 10-й елемент
        for i in range(0, size, 10):
            if i + 5 < size:
                arr[i], arr[i + 5] = arr[i + 5], arr[i]
        return arr
    else:
        raise ValueError(f"Невідомий тип даних: {data_type}")


def measure_time(func: Callable, data: List[int], number: int = 1) -> float:
    """
    Вимірює час виконання функції за допомогою timeit
    
    Args:
        func: функція для вимірювання
        data: дані для сортування
        number: кількість повторень
    """
    # Створюємо локальну функцію-обгортку для timeit
    def wrapper():
        return func(copy.deepcopy(data))
    
    # Вимірюємо час виконання
    return timeit.timeit(wrapper, number=number) / number


def run_comparison():
    """Запускає порівняння алгоритмів на різних наборах даних"""
    
    # Розміри масивів для тестування
    sizes = [100, 500, 1000, 5000, 10000]
    
    # Типи даних
    data_types = {
        'random': 'Випадкові дані',
        'sorted': 'Відсортовані дані',
        'reverse': 'Зворотно відсортовані дані',
        'partially_sorted': 'Частково відсортовані дані'
    }
    
    algorithms = {
        'merge_sort': ('Сортування злиттям', merge_sort),
        'insertion_sort': ('Сортування вставками', insertion_sort),
        'timsort_builtin': ('Timsort (вбудований)', timsort_builtin)
    }
    
    print("=" * 100)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 100)
    print()
    
    results = {}
    
    for data_type_key, data_type_name in data_types.items():
        print(f"\n{'='*100}")
        print(f"ТИП ДАНИХ: {data_type_name.upper()}")
        print(f"{'='*100}\n")
        
        print(f"{'Розмір':<12} {'Merge Sort':<20} {'Insertion Sort':<20} {'Timsort':<20} {'Прискорення':<20}")
        print("-" * 100)
        
        for size in sizes:
            # Генеруємо дані
            test_data = generate_test_data(size, data_type_key)
            
            row_results = {}
            
            # Вимірюємо час для кожного алгоритму
            for algo_key, (algo_name, algo_func) in algorithms.items():
                try:
                    # Для малих масивів робимо більше повторень для точності
                    repeats = 10 if size < 1000 else 3
                    time_taken = measure_time(algo_func, test_data, number=repeats)
                    row_results[algo_key] = time_taken
                except Exception as e:
                    print(f"Помилка при виконанні {algo_name}: {e}")
                    row_results[algo_key] = None
            
            # Виводимо результати
            merge_time = row_results.get('merge_sort', 0)
            insertion_time = row_results.get('insertion_sort', 0)
            timsort_time = row_results.get('timsort_builtin', 0)
            
            if merge_time and insertion_time and timsort_time:
                # Обчислюємо прискорення Timsort відносно найповільнішого
                slowest = max(merge_time, insertion_time)
                speedup = slowest / timsort_time if timsort_time > 0 else 0
                
                print(f"{size:<12} {merge_time*1000:>8.3f} ms      {insertion_time*1000:>8.3f} ms      "
                      f"{timsort_time*1000:>8.3f} ms      {speedup:>6.2f}x")
            else:
                print(f"{size:<12} {'N/A':<20} {'N/A':<20} {'N/A':<20}")
            
            # Зберігаємо результати
            if size not in results:
                results[size] = {}
            results[size][data_type_key] = row_results
        
        print()
    


if __name__ == "__main__":
    # Встановлюємо seed для відтворюваності результатів
    random.seed(42)
    
    # Запускаємо порівняння
    run_comparison()

