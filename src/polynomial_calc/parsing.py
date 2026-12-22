"""Parses a polynomial written in ordinary math notation, e.g.
`"3x^2 + 2x - 5"` or `"-x^3 + 1"`."""

from __future__ import annotations

import re

from .polynomial import Polynomial

__all__ = ["ParseError", "parse_polynomial"]


class ParseError(ValueError):
    pass


_TERM_RE = re.compile(
    r"([+-])\s*"
    r"(\d+(?:\.\d+)?)?"
    r"\s*"
    r"(x(?:\^(\d+))?)?"
)


def parse_polynomial(text: str) -> Polynomial:
    normalized = text.strip().replace(" ", "")
    if not normalized:
        raise ParseError("empty expression")
    if normalized[0] not in "+-":
        normalized = "+" + normalized

    terms: dict[int, float] = {}
    pos = 0
    while pos < len(normalized):
        match = _TERM_RE.match(normalized, pos)
        if not match or match.end() == pos:
            raise ParseError(f"could not parse term at position {pos}: {normalized[pos:]!r}")

        sign, coeff_str, has_x, exp_str = match.groups()
        pos = match.end()

        if has_x is None and coeff_str is None:
            raise ParseError(f"empty term near position {match.start()}")

        if has_x is None:
            # A pure constant term, e.g. "+5".
            coefficient = float(coeff_str)
            exponent = 0
        else:
            exponent = int(exp_str) if exp_str is not None else 1
            # "x" alone means coefficient 1 ("+x" -> 1, implicit).
            coefficient = float(coeff_str) if coeff_str is not None else 1.0

        if sign == "-":
            coefficient = -coefficient

        terms[exponent] = terms.get(exponent, 0) + coefficient

    return Polynomial(terms)
