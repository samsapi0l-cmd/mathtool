import random

def partition(arr, left, right, rng):
    q = rng.randint(left, right)
    arr[q],arr[right] = arr[right],arr[q]
    support = arr[right]; i = left
    for j in range(left, right):
        if arr[j] <= support:
            arr[i],arr[j] = arr[j],arr[i]
            i += 1
    arr[i],arr[right] = arr[right],arr[i]
    return i

def statistic(arr, k, seed = None):
    if not arr:
        raise ValueError("Список не должен быть пустым")
    if isinstance(k,bool) or not isinstance(k, int):
        raise ValueError("k должно быть целым числом")
    if k < 1 or k > len(arr):
        raise ValueError("k должно быть в диапазоне от 1 до длины массива")
    rng = random.Random(seed)
    goal = k -1
    left = 0; right = len(arr) - 1
    while left < right:
        p = partition(arr, left, right, rng)
        if goal == p: return arr[p]
        if goal < p: right = p - 1
        else: left = p + 1
    return arr[left]
    