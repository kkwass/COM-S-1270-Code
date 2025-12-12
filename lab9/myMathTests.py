# Karlee Wasson   11-19-25
# Lab 9 
# Math.py tests


import math
import pytest

from myMath import (
    add,
    subtract,
    multiply,
    divide,
    power,
    factorial,
    is_prime,
    sum_of_digits,
    gcd,
    fib,
    lcm,
    square_root,
    abs_diff,
    log,
    mod,
    mean,
    median,
    mode,
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    inverse,
    triangular_number)



def test_add():
    assert add(1, 2) == 3
    assert add(-1, -1) == -2
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(3, 5) == -2


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10


def test_divide():
    assert divide(10, 2) == 5
    assert divide(-9, 3) == -3
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    assert power(2, -1) == 0.5



def test_factorial():
    assert factorial(0) == 1
    assert factorial(5) == 120
    with pytest.raises(ValueError):
        factorial(-1)


def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(5) is True
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(9) is False


def test_sum_of_digits():
    assert sum_of_digits(0) == 0
    assert sum_of_digits(123) == 6
    assert sum_of_digits(9999) == 36


def test_gcd():
    assert gcd(48, 18) == 6
    assert gcd(7, 5) == 1
    assert gcd(0, 5) == 5


def test_fib():
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(6) == 8
    assert fib(10) == 55


def test_lcm():
    assert lcm(3, 5) == 15
    assert lcm(4, 6) == 12
    assert lcm(0, 5) == 0



def test_square_root():
    assert square_root(4) == 2
    assert square_root(9) == 3
    assert math.isclose(square_root(2) ** 2, 2, rel_tol=1e-9)


def test_abs_diff():
    assert abs_diff(5, 2) == 3
    assert abs_diff(2, 5) == 3
    assert abs_diff(-3, 1) == 4


def test_log():
    assert math.isclose(log(100), 2, rel_tol=1e-9)      # base 10
    assert math.isclose(log(8, base=2), 3, rel_tol=1e-9)
    with pytest.raises(ValueError):
        log(0)


def test_mod():
    assert mod(10, 3) == 1
    assert mod(10, 5) == 0


def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5
    assert mean([5]) == 5


def test_median():
    assert median([1, 3, 2]) == 2          # odd
    assert median([1, 2, 3, 4]) == 2.5     # even


def test_mode():
    assert mode([1, 2, 2, 3]) == 2
    assert mode([5, 5, 5, 1]) == 5

# Temperature conversions (the messed up ones)

def test_celsius_to_fahrenheit():
    # correct formula: F = C * 9/5 + 32
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212


def test_fahrenheit_to_celsius():
    # correct formula: C = (F - 32) * 5/9
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100



def test_inverse():
    assert inverse(2) == 0.5
    assert inverse(-4) == -0.25
    with pytest.raises(ZeroDivisionError):
        inverse(0)


def test_triangular_number():
    assert triangular_number(1) == 1       # 1
    assert triangular_number(3) == 6       # 1+2+3
    assert triangular_number(5) == 15      # 1+2+3+4+5