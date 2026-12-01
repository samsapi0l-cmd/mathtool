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

def earlier(a, b, descending):
    if descending:
        return a>b
    return a<b

def quick(arr, descending=False):
    if len(arr) <= 1:
        return
    arrange(arr,0,len(arr)-1,descending)

def arrange(arr, left, right, descending):
    while left < right:
        support = arr[(left + right) // 2]
        i = left
        j = right
        while i <= j:
            while earlier(arr[i], support, descending): i += 1
            while earlier(support, arr[j], descending): j -= 1
            if i <= j:
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp
                i += 1
                j -= 1
        if (j - left) < (right - i):
            arrange(arr, left, j, descending)
            left = i
        else:
            arrange(arr, i, right, descending)
            right = j

def merge(arr, descending = False):
    organize_by_merge(arr, 0, len(arr)-1, descending)

def organize_by_merge(arr, left, right, descending):
    if left >= right: return
    middle = (left + right) // 2
    organize_by_merge(arr, left, middle, descending)
    organize_by_merge(arr, middle + 1, right, descending)
    merge_parts(arr, left, middle, right, descending)

def merge_parts(arr, left, middle, right, descending):
    result = []
    i = left; j = middle + 1
    while i <= middle and j <= right:
        if earlier(arr[j],arr[i],descending):
            result.append(arr[j])
            j += 1
        else:
            result.append(arr[i])
            i += 1
    result += arr[i:middle + 1]
    result += arr[j:right + 1]
    arr[left:right + 1] = result

def sift(arr, i, size, descending):
    while True:
        chosen = i
        for c in [2 * i+1, 2*i+2]:
            if c < size:
                if earlier(arr[chosen], arr[c], descending):
                    chosen = c
        if chosen == i: return
        temp = arr[i]
        arr[i] = arr[chosen]
        arr[chosen] = temp
        i = chosen

def heap(arr, descending = False):
    n = len(arr)
    for i in range(n//2 - 1, -1, -1):
        sift(arr, i, n, descending)
    for end in range(n-1, 0, -1):
        temp = arr[0]
        arr[0] = arr[end]
        arr[end] = temp
        sift(arr, 0, end, descending)

METHODS["bubble"] = bubble
METHODS["selection"] = selection
METHODS["insertion"] = insertion
METHODS["counting"] = counting
METHODS["quick"] = quick
METHODS["merge"] = merge
METHODS["heap"] = heap