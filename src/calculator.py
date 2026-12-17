"""Арифметические операции с двумя числами."""


def add(a: float, b: float) -> float:
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Вычитает второе число из первого."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a: float, b: float) -> float:
    """Делит первое число на второе. Нулевой делитель запрещён."""
    if b == 0:
        raise ZeroDivisionError("Деление на ноль недопустимо")
    return a / b
