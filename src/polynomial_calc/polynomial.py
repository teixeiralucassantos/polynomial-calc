"""A polynomial represented as {exponent: coefficient}, keeping only
non-zero terms - so degree, equality, and string formatting never
have to special-case trailing zero coefficients."""

from __future__ import annotations

from typing import Iterable

__all__ = ["Polynomial"]


class Polynomial:
    def __init__(self, coefficients: dict[int, float] | None = None) -> None:
        coefficients = coefficients or {}
        self._terms = {exp: coeff for exp, coeff in coefficients.items() if coeff != 0}

    @classmethod
    def from_coefficient_list(cls, coeffs: Iterable[float]) -> "Polynomial":
        """`coeffs` ordered lowest-degree first: [c0, c1, c2] -> c0 + c1*x + c2*x^2."""
        return cls({exp: coeff for exp, coeff in enumerate(coeffs)})

    @property
    def degree(self) -> int:
        # The zero polynomial has no terms at all; by convention its
        # degree is -1, distinguishing it from a genuine degree-0
        # constant polynomial (which does have a term, at exponent 0).
        return max(self._terms, default=-1)

    def coefficient(self, exponent: int) -> float:
        return self._terms.get(exponent, 0)

    def is_zero(self) -> bool:
        return not self._terms

    def __eq__(self, other) -> bool:
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self._terms == other._terms

    def __add__(self, other: "Polynomial") -> "Polynomial":
        result = dict(self._terms)
        for exp, coeff in other._terms.items():
            result[exp] = result.get(exp, 0) + coeff
        return Polynomial(result)

    def __sub__(self, other: "Polynomial") -> "Polynomial":
        return self + Polynomial({exp: -coeff for exp, coeff in other._terms.items()})

    def __mul__(self, other: "Polynomial") -> "Polynomial":
        result: dict[int, float] = {}
        for exp_a, coeff_a in self._terms.items():
            for exp_b, coeff_b in other._terms.items():
                exp = exp_a + exp_b
                result[exp] = result.get(exp, 0) + coeff_a * coeff_b
        return Polynomial(result)

    def evaluate(self, x: float) -> float:
        return sum(coeff * (x**exp) for exp, coeff in self._terms.items())

    def derivative(self) -> "Polynomial":
        # The constant term (exponent 0) vanishes rather than
        # becoming an exponent of -1 - d/dx of a constant is 0, not
        # a new negative-degree term.
        return Polynomial(
            {exp - 1: coeff * exp for exp, coeff in self._terms.items() if exp != 0}
        )

    def integral(self, constant: float = 0.0) -> "Polynomial":
        result = {exp + 1: coeff / (exp + 1) for exp, coeff in self._terms.items()}
        if constant != 0:
            result[0] = result.get(0, 0) + constant
        return Polynomial(result)

    def __str__(self) -> str:
        if self.is_zero():
            return "0"

        parts = []
        for exp in sorted(self._terms, reverse=True):
            coeff = self._terms[exp]
            parts.append((exp, coeff))

        rendered = []
        for i, (exp, coeff) in enumerate(parts):
            sign = "-" if coeff < 0 else "+"
            magnitude = abs(coeff)
            coeff_str = "" if magnitude == 1 and exp != 0 else _format_number(magnitude)

            if exp == 0:
                term = coeff_str or _format_number(magnitude)
            elif exp == 1:
                term = f"{coeff_str}x"
            else:
                term = f"{coeff_str}x^{exp}"

            if i == 0:
                rendered.append(f"-{term}" if coeff < 0 else term)
            else:
                rendered.append(f" {sign} {term}")

        return "".join(rendered)

    def __repr__(self) -> str:
        return f"Polynomial({self._terms!r})"


def _format_number(value: float) -> str:
    if value == int(value):
        return str(int(value))
    return str(value)
