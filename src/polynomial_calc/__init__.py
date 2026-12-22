"""A polynomial calculator: arithmetic, evaluation, derivative, and integral."""

from .parsing import ParseError, parse_polynomial
from .polynomial import Polynomial

__version__ = "0.1.0"

__all__ = ["ParseError", "Polynomial", "parse_polynomial"]
