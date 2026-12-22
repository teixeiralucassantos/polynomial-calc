from polynomial_calc import Polynomial


class TestConstruction:
    def test_zero_coefficients_are_dropped(self):
        p = Polynomial({0: 0, 1: 5, 2: 0})
        assert p.coefficient(0) == 0
        assert p.coefficient(2) == 0
        assert p.coefficient(1) == 5

    def test_from_coefficient_list(self):
        p = Polynomial.from_coefficient_list([1, 0, 3])  # 1 + 3x^2
        assert p.coefficient(0) == 1
        assert p.coefficient(2) == 3


class TestDegree:
    def test_zero_polynomial_has_degree_minus_one(self):
        """Distinguishes the genuinely-empty zero polynomial from a
        degree-0 constant, which does have one term (at exponent 0)."""
        assert Polynomial().degree == -1

    def test_constant_polynomial_has_degree_zero(self):
        assert Polynomial({0: 5}).degree == 0

    def test_degree_is_the_highest_nonzero_exponent(self):
        assert Polynomial({0: 1, 3: 2, 1: 5}).degree == 3


class TestEquality:
    def test_equal_polynomials(self):
        assert Polynomial({0: 1, 1: 2}) == Polynomial({1: 2, 0: 1})

    def test_unequal_polynomials(self):
        assert Polynomial({0: 1}) != Polynomial({0: 2})

    def test_explicit_zero_coefficient_does_not_break_equality(self):
        assert Polynomial({0: 1, 1: 0}) == Polynomial({0: 1})


class TestArithmetic:
    def test_addition(self):
        a = Polynomial({0: 1, 1: 2})
        b = Polynomial({0: 3, 2: 1})
        assert a + b == Polynomial({0: 4, 1: 2, 2: 1})

    def test_addition_can_cancel_terms_to_zero(self):
        a = Polynomial({1: 5})
        b = Polynomial({1: -5})
        assert (a + b).is_zero()

    def test_subtraction(self):
        a = Polynomial({0: 5, 1: 3})
        b = Polynomial({0: 2, 1: 3})
        assert a - b == Polynomial({0: 3})

    def test_multiplication(self):
        # (x + 1)(x - 1) = x^2 - 1
        a = Polynomial({0: 1, 1: 1})
        b = Polynomial({0: -1, 1: 1})
        assert a * b == Polynomial({0: -1, 2: 1})

    def test_multiplication_by_zero_polynomial(self):
        a = Polynomial({0: 1, 1: 1})
        assert (a * Polynomial()).is_zero()


class TestEvaluate:
    def test_evaluate_at_a_point(self):
        p = Polynomial({0: -5, 1: 2, 2: 3})  # 3x^2 + 2x - 5
        assert p.evaluate(2) == 3 * 4 + 2 * 2 - 5

    def test_evaluate_zero_polynomial_is_always_zero(self):
        assert Polynomial().evaluate(100) == 0


class TestDerivative:
    def test_derivative_of_a_polynomial(self):
        p = Polynomial({0: 5, 1: 2, 2: 3})  # 3x^2 + 2x + 5
        assert p.derivative() == Polynomial({0: 2, 1: 6})  # 6x + 2

    def test_constant_term_vanishes_under_derivative_rather_than_becoming_negative_exponent(self):
        p = Polynomial({0: 7})
        assert p.derivative().is_zero()


class TestIntegral:
    def test_integral_of_a_polynomial(self):
        p = Polynomial({1: 6})  # 6x
        assert p.integral() == Polynomial({2: 3})  # 3x^2

    def test_integral_with_constant_of_integration(self):
        p = Polynomial({0: 1})
        assert p.integral(constant=5) == Polynomial({0: 5, 1: 1})

    def test_derivative_of_integral_recovers_original_polynomial(self):
        p = Polynomial({0: 1, 1: 2, 2: 3})
        assert p.integral().derivative() == p


class TestStringFormatting:
    def test_zero_polynomial_renders_as_zero(self):
        assert str(Polynomial()) == "0"

    def test_simple_polynomial_rendering(self):
        p = Polynomial({0: -5, 1: 2, 2: 3})
        assert str(p) == "3x^2 + 2x - 5"

    def test_coefficient_of_one_is_omitted_except_for_the_constant_term(self):
        p = Polynomial({1: 1, 0: 1})
        assert str(p) == "x + 1"

    def test_negative_leading_term_has_no_extra_plus_sign(self):
        p = Polynomial({3: -1, 0: 1})
        assert str(p) == "-x^3 + 1"
