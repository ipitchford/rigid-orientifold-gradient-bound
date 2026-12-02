"""Exact normalisation, polynomial gap, and saturating data for Theorem 2."""
import sympy as sy


def check(condition, label):
    if not bool(condition):
        raise RuntimeError("Check failed: " + label)


c, q, h, s2, s4, s6 = sy.symbols("c q h s2 s4 s6", real=True)
f = 1 - h - s2 - s4 - s6
q_flux = (2*s2 + 4*s4 + 6*s6) / 9
check(sy.expand(-h + f + s2/3 - s4/3 - s6 - (1-2*h-3*q_flux)) == 0, "verify_robustness.py:7")
h_minus = (1 - 3*q - c)/2
h_plus = (1 - 3*q + c)/2
product_bound = h * (1-h-9*q/2)
check(sy.simplify(product_bound.subs(h, h_plus)-product_bound.subs(h, h_minus)+3*q*c/2) == 0, "verify_robustness.py:11")
check(sy.simplify(4*product_bound.subs(h, h_plus) - (1-3*q+c)*(1-6*q-c)) == 0, "verify_robustness.py:12")
gap = sy.expand(4*(1-5*c)*(1-13*c) - (1+c)**2)
check(gap == 259*c**2-74*c+3, "verify_robustness.py:14")
floor = 3/(37+4*sy.sqrt(37))
check(sy.simplify(gap.subs(c, floor)) == 0, "verify_robustness.py:16")
check(sy.Rational(489,10000) < floor < sy.Rational(490,10000), "verify_robustness.py:17")
h_star = (1-5*floor)/2
f_star = (1-13*floor)/2
s2_star = 9*floor
check(sy.simplify(h_star+f_star+s2_star-1) == 0, "verify_robustness.py:21")
check(sy.simplify(16*h_star*f_star-(1+floor)**2) == 0, "verify_robustness.py:22")
check(sy.simplify(1-2*h_star-3*(2*s2_star/9)+floor) == 0, "verify_robustness.py:23")
check(sy.simplify(-floor+2*s2_star/9-floor) == 0, "verify_robustness.py:24")
print("Exact unsigned gradient-gap bound and normalised saturation data verified.")
print("Infimum =", float(floor))
