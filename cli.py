import argparse
from calc.arrays import MIN_VALUE, MAX_VALUE, MAX_COUNT, MAX_SEARCH
from calc.sorting import METHODS

def setup_parse():
    parser = argparse.ArgumentParser(prog="mathtool", description="mathtool позволяет производить математические вычисления.", allow_abbrev=False)
    commands = parser.add_subparsers(dest="command")

    solve = commands.add_parser("solve", help="Решение уравнений по заданным коэффициентам")
    solve.add_argument("-a", type=int, help="коэффициент A: целое число, по модулю не более 10_000")
    solve.add_argument("-b", type=int, help="коэффициент B: целое число, по модулю не более 10_000")
    solve.add_argument("-c", type=int, help="коэффициент C: целое число, по модулю не более 10_000")

    stats = commands.add_parser("stats", help="Показатели числовой последовательности", allow_abbrev=False)
    stats.add_argument("--input", help="Файл, из которого берутся числа (без файла числа берутся со стандартного ввода)")

    integrate = commands.add_parser("integrate",help="Численное интегрирование",allow_abbrev=False)
    integrate.add_argument("--steps", type=int, required=True, help="Число прямоугольников")
    integrate.add_argument("--from", dest="start",type=float, required=True, help="Нижний предел интегрирования")
    integrate.add_argument("--to", type=float, required=True, help="Верхний предел интегрирования")
    integrate.add_argument("--func", choices=["ratio", "root"], type=str, required=True, help="Какую функцию интегрировать")

    series = commands.add_parser("series",help="Сумма числового ряда", allow_abbrev=False)
    series.add_argument("--func", choices=["sqplus", "third"],type=str,help="Какой ряд суммировать",required=True)
    group = series.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int, help="Сколько сложить слагаемых")
    group.add_argument("--eps", type=float, help="Точность остановки")

    fill_cmd = commands.add_parser("fill", help="Генерация массива", allow_abbrev=False)
    fill_cmd.add_argument("-c", "--count", type=int, required=True, help=f"количество элементов, от 1 до {MAX_COUNT}")
    fill_cmd.add_argument("--min", type=int, default=MIN_VALUE, help=f"границы значений, от {MIN_VALUE} до {MAX_VALUE}")
    fill_cmd.add_argument("--max", type=int, default=MAX_VALUE, help=f"границы значений, от {MIN_VALUE} до {MAX_VALUE}")
    fill_cmd.add_argument("--seed", type=int, default=None, help="начальное значение генератора, целое число")
    fill_cmd.add_argument("-o", "--output", type=str, help="файл для созданного массива")
    
    sort_cmd = commands.add_parser("sort", help="Сортировка массива", allow_abbrev=False)
    sort_cmd.add_argument("-m", "--method", choices=list(METHODS.keys()), required=True, help="метод сортировки")
    sort_cmd.add_argument("--order", choices=["asc", "desc"], default="asc", help="направление сортировки")
    sort_cmd.add_argument("-i", "--input", type=str, help="файл с исходным массивом")
    sort_cmd.add_argument("-o", "--output", type=str, help="файл для отсортированного массива")
    
    search_cmd = commands.add_parser("search", help="Двоичный поиск", allow_abbrev=False)
    search_cmd.add_argument("-v", "--value", type=int, required=True, help=f"искомое целое число, модуль не больше {MAX_SEARCH}")
    search_cmd.add_argument("-i", "--input", type=str, help="файл с массивом по возрастанию")

    select_cmd = commands.add_parser("select", help="Поиск k-й порядковой статистики", allow_abbrev=False)
    select_cmd.add_argument("-k", "--rank", type=int, required=True, help="номер статистики, целое число от 1 до длины массива")
    select_cmd.add_argument("-i", "--input", type=str, help="файл с исходным массивом")
    select_cmd.add_argument("--seed", type=int, default=None, help="начальное значение генератора, целое число")

    shuffle_cmd = commands.add_parser("shuffle", help="Перемешивание массива", allow_abbrev=False)
    shuffle_cmd.add_argument("-i", "--input", type=str, help="файл с исходным массивом")
    shuffle_cmd.add_argument("--seed", type=int, default=None, help="начальное значение генератора, целое число")
    shuffle_cmd.add_argument("-o", "--output", type=str, help="файл с перемешанным массивом")
    
    return parser