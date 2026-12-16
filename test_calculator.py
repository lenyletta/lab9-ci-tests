import pytest
from calculator import Calculator


@pytest.fixture
def calculator():
    """Создаёт калькулятор для каждого теста."""
    return Calculator()


@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-2, -3, -5),
    (-5, 5, 0),
    (0, 0, 0),
    (0.1, 0.2, 0.3),
])
def test_add(calculator, a, b, expected):
    # approx учитывает погрешность вычислений с дробными числами.
    assert calculator.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (7, 2, 3.5),
    (-9, 3, -3),
    (-9, -3, 3),
    (0, 5, 0),
])
def test_divide(calculator, a, b, expected):
    assert calculator.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a", [10, 0, -5])
def test_divide_by_zero(calculator, a):
    # Тест проходит, только если возникло ожидаемое исключение.
    with pytest.raises(ZeroDivisionError, match="Деление на ноль запрещено"):
        calculator.divide(a, 0)


@pytest.mark.parametrize("number, expected", [
    (-7, False),
    (0, False),
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (9, False),
    (17, True),
    (25, False),
    (49, False),
    (97, True),
    (121, False),
])
def test_is_prime_number(calculator, number, expected):
    assert calculator.is_prime_number(number) is expected
