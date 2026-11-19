from calc.arrays import MIN_VALUE, MAX_VALUE

METHODS = {}

def out_of_order(a, b, descending):
    if descending:
        return a < b
    return a > b

def bubble(arr, descending=False):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if out_of_order(arr[j], arr[j+1], descending):
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break

def selection(arr, descending=False):
    n = len(arr)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(arr[best], arr[j], descending):
                best = j
        arr[i], arr[best] = arr[best], arr[i]

def insertion(arr, descending=False):
    n = len(arr)
    for i in range(1, n):
        current = arr[i]
        j = i
        while j > 0 and out_of_order(arr[j-1], current, descending):
            arr[j] = arr[j-1]
            j -= 1
        arr[j] = current

def counting(arr, descending=False):
    size = MAX_VALUE - MIN_VALUE + 1
    counts = [0] * size
    for val in arr:
        counts[val - MIN_VALUE] += 1
        
    k = 0
    indices = range(len(counts))
    if descending:
        indices = reversed(indices)
        
    for idx in indices:
        count = counts[idx]
        val = idx + MIN_VALUE
        for _ in range(count):
            arr[k] = val
            k += 1

METHODS["bubble"] = bubble
METHODS["selection"] = selection
METHODS["insertion"] = insertion
METHODS["counting"] = counting