"""Ввод операции и двух аргументов из командной строки."""

import argparse
import sys

if __package__:
    from . import calculator
else:
    import calculator

OPERATIONS = {
    "add": calculator.add,
    "sub": calculator.subtract,
    "mul": calculator.multiply,
    "div": calculator.divide,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Калькулятор двух чисел")
    parser.add_argument("operation", choices=OPERATIONS)
    parser.add_argument("a", type=float)
    parser.add_argument("b", type=float)
    args = parser.parse_args(argv)
    try:
        result = OPERATIONS[args.operation](args.a, args.b)
    except ZeroDivisionError as error:
        print(f"Ошибка: {error}. Укажите ненулевой делитель.", file=sys.stderr)
        return 1
    print(f"Результат: {result}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
