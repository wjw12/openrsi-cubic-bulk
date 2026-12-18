"""Rational upper bounds on the numerical inequalities in the proof."""
from fractions import Fraction as Q


def exp_upper(x):
    """For 0 <= x < 1, bound the series tail by a geometric sum."""
    assert 0 <= x < 1
    term = Q(1)
    total = term
    for k in range(1, 17):
        term *= x / k
        total += term
    return total + term * x / 17 / (1 - x / 18)


def check(name, upper, threshold):
    if upper >= threshold:
        raise ArithmeticError(name)
    print(f"{name}: strictly below {threshold} (about {float(upper):.10f})")


slack = Q("0.95")
a = Q("0.001")
sqrt_two_lower = Q("1.41421356237")
assert sqrt_two_lower**2 < 2
r = 8 * Q("0.04")
exp_a = exp_upper(a)
c = exp_a / (2 * sqrt_two_lower * slack)
assert r < 1 and r * c < 1
# The subtracted double-edge correction leaves a positive power series.
deletion = exp_a * r**2 * c * (1 / ((1 - r) * (1 - r * c)) - Q(3, 4))
check("one-site deletion error", deletion, Q("0.036"))
check("four shared traces, first regime, squared ratio",
      16 * Q("0.007") * 8, Q("0.947")**2)
second = Q("0.64") * Q(27, 32) * exp_upper(Q("0.452")) / slack**2
check("four shared traces, second regime, squared ratio", second, Q("0.941"))
assert Q("0.941") < Q("0.971")**2
# log(1-x) <= -x, so the tail leaves room for fixed powers of log(1/h).
assert 2000 * (1 - Q("0.971")) > 20
check("single trace barrier, squared ratio", (4 * Q("0.04"))**2 / slack, 1)
check("double trace barrier, ratio", 8 * Q("0.04") / slack, 1)
