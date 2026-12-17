"""Вывод программы и коды завершения."""

import pytest

from src.cli import main


@pytest.mark.parametrize("op,value", [("add", 9), ("sub", 3), ("mul", 18), ("div", 2)])
def test_success(op, value, capsys):
    assert main([op, "6", "3"]) == 0
    streams = capsys.readouterr()
    assert streams.out.strip() == f"Результат: {float(value)}"
    assert not streams.err


def test_zero_divisor(capsys):
    assert main(["div", "7", "0"]) == 1
    streams = capsys.readouterr()
    assert not streams.out
    assert "Укажите ненулевой делитель" in streams.err


@pytest.mark.parametrize("args", [["pow", "2", "3"], ["add", "x", "1"], ["sub", "2"]])
def test_invalid_arguments(args):
    with pytest.raises(SystemExit) as failure:
        main(args)
    assert failure.value.code == 2
