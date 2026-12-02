import random
import sys

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000

def read_array(path):
    if path is not None:
        with open(path, encoding="utf-8-sig") as f:
            text = f.read()
    else:
        print("Введите числа (пустая строка для завершения):", file=sys.stderr)
        lines = []
        while True:
            try:
                s = input()
                if s.strip() == "":
                    break
                lines.append(s)
            except EOFError:
                break
        text = " ".join(lines)
    
    text = text.replace(",", " ")
    words = text.split()
    
    try:
        values = [int(w) for w in words]
    except ValueError:
        raise ValueError("Ошибка данных: не удалось преобразовать в целые числа")
        
    if not (1 <= len(values) <= MAX_COUNT):
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
        
    if any(not (MIN_VALUE <= v <= MAX_VALUE) for v in values):
        raise ValueError(f"значения вне диапазона {MIN_VALUE}..{MAX_VALUE}")
        
    return values

def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    if seed is not None:
        random.seed(seed)
    return [random.randint(low, high) for _ in range(count)]

def write_array(values, path):
    result = " ".join(str(x) for x in values) + "\n"
    if path is not None:
        with open(path, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"Записано элементов: {len(values)} в файл {path}")
    else:
        print(result.strip())

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return None

def shuffle(arr, seed=None):
    rng = random.Random(seed)
    for i in range(len(arr) - 1, 0, -1):
        j = rng.randint(0, i)
        arr[i], arr[j] = arr[j], arr[i]
