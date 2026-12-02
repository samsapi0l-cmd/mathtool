import sys
import time
from calc.equation import prepareAndSolve
from calc.stats import stats
from calc.series import series
from calc.integration import integrate
from calc.arrays import read_array, fill, write_array, binary_search, shuffle, MIN_VALUE, MAX_VALUE, MAX_COUNT, MAX_SEARCH
from calc.selection import statistic
from calc.sorting import METHODS
import cli

def fill_handler(args):
    if not (1 <= args.count <= MAX_COUNT):
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if not (MIN_VALUE <= args.min <= MAX_VALUE) or not (MIN_VALUE <= args.max <= MAX_VALUE):
        raise ValueError(f"границы значений вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if args.min > args.max:
        raise ValueError("min должен быть <= max")
        
    arr = fill(args.count, args.min, args.max, args.seed)
    write_array(arr, args.output)
    return 0

def measure(name, operation, parameters):
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result

def sort_handler(args):
    arr = read_array(args.input)
    method = METHODS[args.method]
    descending = (args.order == "desc")
    
    measure(f"sort ({args.method})", method, [arr, descending])
    
    write_array(arr, args.output)
    print("Массив отсортирован.")
    return 0

def search_handler(args):
    if abs(args.value) > MAX_SEARCH:
        raise ValueError(f"модуль искомого числа не больше {MAX_SEARCH}")
        
    arr = read_array(args.input)
    for i in range(len(arr) - 1):
        if arr[i] > arr[i+1]:
            print("ОШИБКА: массив не упорядочен по возрастанию", file=sys.stderr)
            return 1
            
    idx = binary_search(arr, args.value)
    if idx is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    else:
        print(f"Значение {args.value} имеет элемент с индексом {idx + 1}.")
        return 0

def select_handler(args):
    arr = read_array(args.input)
    value = measure("select", statistic, [arr, args.rank, args.seed])
    print(f"Значение порядковой статистики: {value}")
    return 0

def shuffle_handler(args):
    arr = read_array(args.input)
    if not arr:
        raise ValueError("Входной массив не должен быть пустым")
    measure("shuffle", shuffle, [arr, args.seed])
    write_array(arr, args.output)
    print("Массив перемешан.")
    return 0

def main(argv):
    parser = cli.setup_parse() # настраиваем парсер
    args = parser.parse_args(argv) # скармливаем ему аргументы

    if args.command is None: 
        parser.print_help() # если нет никаких аргументов, выводим справку
        return 0

    handlers = { # словарь с названиями команд и соответствующими функциями
        "solve" : prepareAndSolve,
        "stats" : stats,
        "series" : series,
        "integrate" : integrate,
        "fill": fill_handler,
        "sort": sort_handler,
        "search": search_handler,
        "select": select_handler,
        "shuffle": shuffle_handler
    }
    try:
        return handlers[args.command](args) #вызывает нужную команду, передавая аргументы, чтобы они могли посмотреть нужные параметры
    except (ValueError, OSError) as error:
        print(f"ОШИБКА! {error}", file=sys.stderr) #если что-то выдало ошибку, оно её получит и напечатает
        return 1
    
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:])) # вызываем main, помещая туда аргументы исключая название файла, и завершает программу с кодом, который вернул main