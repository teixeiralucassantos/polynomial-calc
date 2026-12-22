# polynomial-calc

A polynomial calculator built from scratch: addition, subtraction,
multiplication, evaluation, derivative, integral, and parsing from
ordinary math notation (`"3x^2 + 2x - 5"`).

## Decisions worth knowing

- **A polynomial is stored as `{exponent: coefficient}`, keeping only
  non-zero terms.** This means degree, equality, and string
  rendering never have to special-case a trailing zero coefficient -
  `Polynomial({0: 1, 1: 0})` and `Polynomial({0: 1})` are simply
  equal, because the zero term is dropped at construction.
- **The zero polynomial's degree is `-1`, distinct from a degree-0
  constant.** A genuinely empty polynomial (no terms at all) and a
  constant polynomial like `5` (one term, at exponent 0) need to be
  told apart, and `-1` is the conventional sentinel for "no terms."
- **Differentiating a constant term makes it vanish, not become a
  negative exponent.** `d/dx` of the constant term (exponent 0) drops
  it entirely rather than computing `0 * x^-1`, which would be both
  mathematically wrong and would introduce a spurious term.
- **The parser accepts an implicit coefficient of 1 for a bare `x`**
  (`"x"` → coefficient 1, exponent 1; `"-x"` → coefficient -1) and
  sums duplicate exponents across multiple terms (`"2x + 3x"` →
  `5x`), matching how such expressions are normally written and read
  by hand.

## Usage

```python
from polynomial_calc import parse_polynomial

p = parse_polynomial("3x^2 + 2x - 5")
p.evaluate(2)        # 11.0
p.derivative()        # 6x + 2
p.integral()           # x^3 + x^2 - 5x
str(p + parse_polynomial("x^2 - 1"))   # "4x^2 + 2x - 6"
```

## Tests

`pytest` (34 tests) plus an end-to-end demo: a physics scenario
(`position(t) = -4.9t^2 + 20t + 1.5`) checking that the derivative is
the velocity, that integrating the velocity back recovers the
original position, plus expanding `(x-2)(x-3)(x+1)` by multiplication
and confirming each root evaluates the expanded cubic to zero.

- `test_zero_polynomial_has_degree_minus_one` and
  `test_constant_polynomial_has_degree_zero` are the direct
  regression coverage for the degree-sentinel decision.
- `test_constant_term_vanishes_under_derivative_rather_than_becoming_negative_exponent`
  is the direct regression coverage for the derivative-of-a-constant
  decision.
- `test_derivative_of_integral_recovers_original_polynomial` and the
  demo's matching physics check both verify `integral` and
  `derivative` are proper inverses (given the right constant of
  integration).

## Known limitations

- Only single-variable polynomials (always `x`) are supported - no
  multivariate expressions.
- The text parser accepts only `+`/`-`-separated terms with an
  optional numeric coefficient and an optional `^integer` exponent;
  it does not handle parenthesized sub-expressions, implicit
  multiplication between two variables, or scientific notation in
  coefficients.
- `__str__` always renders coefficients in decimal form (e.g. `1.5`),
  with no support for rational/fractional display.
