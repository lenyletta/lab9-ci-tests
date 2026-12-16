from math import isqrt


class Calculator:
    """Простые операции для модульного тестирования."""

    def add(self, a, b):
        """Возвращает сумму двух чисел."""
        return a + b

    def divide(self, a, b):
        """Возвращает частное. Деление на ноль запрещено."""
        if b == 0:
            raise ZeroDivisionError("Деление на ноль запрещено")
        return a / b

    def is_prime_number(self, number):
        """Проверяет, является ли целое число простым."""
        if number < 2:
            return False
        for divisor in range(2, isqrt(number) + 1):
            if number % divisor == 0:
                return False
        return True
