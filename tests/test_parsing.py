import pytest

from polynomial_calc import Polynomial
from polynomial_calc.parsing import ParseError, parse_polynomial


class TestParsing:
    def test_simple_expression(self):
        assert parse_polynomial("3x^2 + 2x - 5") == Polynomial({0: -5, 1: 2, 2: 3})

    def test_leading_negative_term(self):
        assert parse_polynomial("-x^3 + 1") == Polynomial({0: 1, 3: -1})

    def test_bare_constant(self):
        assert parse_polynomial("5") == Polynomial({0: 5})

    def test_bare_x_has_implicit_coefficient_one(self):
        assert parse_polynomial("x") == Polynomial({1: 1})

    def test_bare_negative_x(self):
        assert parse_polynomial("-x") == Polynomial({1: -1})

    def test_whitespace_is_ignored(self):
        assert parse_polynomial("  3x^2  +  2x  -  5  ") == Polynomial({0: -5, 1: 2, 2: 3})

    def test_duplicate_exponents_are_summed(self):
        assert parse_polynomial("2x + 3x") == Polynomial({1: 5})

    def test_decimal_coefficients(self):
        assert parse_polynomial("1.5x^2 + 0.5") == Polynomial({0: 0.5, 2: 1.5})

    def test_empty_expression_raises(self):
        with pytest.raises(ParseError):
            parse_polynomial("")

    def test_garbled_expression_raises(self):
        with pytest.raises(ParseError):
            parse_polynomial("3x^2 ++ 5")
