"""Exact checks of the equality examples and finite original-chart tests.

The universal statements are proved in the manuscript. These checks reconstruct
the potential from polynomial Taylor coefficients, without the matrix routine in
verify.py. No floating-point tolerance or Python assert is used.
"""
from itertools import product
import sympy as s


def check(condition, label):
    if not bool(condition):
        raise RuntimeError("Check failed: " + label)


def equal(actual, expected, label):
    check(s.simplify(s.cancel(actual - expected)) == 0, label)


x = s.symbols("x1:4", real=True)
b = s.symbols("b1:4", real=True)
t = s.symbols("t1:4", positive=True)
u = s.Symbol("u", positive=True)
xi = s.Symbol("xi", real=True)
v = s.prod(t)
bits = tuple(product((0, 1), repeat=3))
axions_zero = dict.fromkeys((*b, xi), 0)


def coefficients(polynomial):
    return [s.expand(polynomial).coeff(x[0], a).coeff(x[1], c).coeff(x[2], d)
            for a, c, d in bits]


def charge(A, B):
    aa, bb = coefficients(A), coefficients(B)
    return sum((-1)**sum(key) * bb[j] * aa[7-j]
               for j, key in enumerate(bits))


def energies(A, B):
    def squares(C):
        result = {}
        for key in bits:
            derivative = C
            weight = s.Integer(1)
            for i, entry in enumerate(key):
                if entry:
                    derivative = s.diff(derivative, x[i])
                    weight *= t[i]
            result[key] = derivative.subs(dict(zip(x, b)))**2 * weight**2 / v
        return result

    rr = squares(A + xi*B)
    ns = squares(B)
    H = sum(ns.values()) / (2*u**2)
    F = {p: sum(value for key, value in rr.items() if 6-2*sum(key) == p)
         / (2*u**4) for p in (0, 2, 4, 6)}
    loc = -2*charge(A, B)/u**3
    return H, F, loc, H + sum(F.values()) + loc


def X_constant(C):
    return -3*u*s.diff(C, u) - sum(ti*s.diff(C, ti) for ti in t)


def Y_constant(C):
    return sum(ti*s.diff(C, ti) for ti in t)


# Proposition 1: differentiate in all eight fields before restricting the point.
H, F, loc, V = energies(-s.prod(x), s.Integer(1))
point = {**axions_zero, u: 2*v}
H_point = 1/(8*v**3)
equal(H.subs(point), H_point, "equality NS energy")
equal(F[0].subs(point), H_point/4, "equality Romans energy")
equal(loc.subs(point), 2*H_point, "equality positive source")
equal(V.subs(point), 13*H_point/4, "equality total energy")
for field in (*b, xi):
    equal(s.diff(V, field).subs(point), 0, "equality axion derivative " + str(field))
equal((-u*s.diff(V, u)).subs(point), 9*H_point, "equality D derivative")
for ti in t:
    equal((ti*s.diff(V, ti)).subs(point), -3*H_point/4, "equality log-volume derivative")
gradient_norm = (u**2*s.diff(V, u)**2/2 + 2*u**2*s.diff(V, xi)**2
                 + sum(2*ti**2*(s.diff(V, bi)**2 + s.diff(V, ti)**2)
                       for bi, ti in zip(b, t)))
equal((gradient_norm/(2*V**2)).subs(point), s.Rational(27, 13), "full gradient equality")
print("Full eight-field gradient attains epsilon_V = 27/13 (positive source).")

# Proposition 2: verify the integer family with arbitrary positive n and t_i.
n = s.Symbol("n", positive=True, integer=True)
A, B = s.prod(x) + n*x[0]*x[1], s.Integer(1)
H, F, loc, V = energies(A, B)
equal(charge(A, B), 1, "integer family charge")
equal((F[0]/H).subs(axions_zero), v**2/u**2, "integer family F0/H")
equal((F[2]/F[0]).subs(axions_zero), n**2/t[2]**2, "integer family F2/F0")
for p in (4, 6):
    equal(F[p].subs(axions_zero), 0, "integer family unused RR form")
c = s.radsimp(3/(37 + 4*s.sqrt(37)))
hh, ff, ss = (1-5*c)/2, (1-13*c)/2, 9*c
check(hh > 0 and ff > 0 and ss > 0, "positive limiting fractions")
equal(hh + ff + ss, 1, "limiting fractions sum")
equal(16*hh*ff, (1+c)**2, "source magnitude at threshold")
# The general family follows from the ratios above. Directly check one exact
# algebraic point as well, retaining all eight derivatives of the full potential.
t3_point = s.sqrt(s.radsimp(ff/ss))
# The preceding exact identity and positivity give sqrt(hh/ff)=4*hh/(1+c).
# Using it avoids asking the CAS to rediscover a relation between nested roots.
u_point = t3_point*s.radsimp(4*hh/(1+c))
limit_point = {**axions_zero, n: 1, t[0]: 1, t[1]: 1, t[2]: t3_point, u: u_point}
P = H + sum(F.values())
P_point = s.simplify(P.subs(limit_point))
equal((H/P).subs(limit_point), hh, "direct threshold H fraction")
equal((F[0]/P).subs(limit_point), ff, "direct threshold F0 fraction")
equal((F[2]/P).subs(limit_point), ss, "direct threshold F2 fraction")
equal((V/P).subs(limit_point), -c, "direct threshold signed energy")
equal((X_constant(V)/(9*P)).subs(limit_point), c, "direct threshold X derivative")
equal((Y_constant(V)/(3*P)).subs(limit_point), -c, "direct threshold Y derivative")
eps = s.Symbol("eps", positive=True)
fields = (u, xi, *b, *t)
delta = (c+eps)*P_point - sum(
    s.simplify(s.diff(V, field).subs(limit_point))*(field-limit_point[field])
    for field in fields)
for field in fields:
    equal(s.diff(V + delta, field).subs(limit_point), 0,
          "affine correction cancels " + str(field))
equal(((V+delta)/P).subs(limit_point), eps, "corrected positive energy")
equal((delta/P).subs(limit_point), c+eps, "correction value ratio")
equal((X_constant(delta)/(9*P)).subs(limit_point), -c, "correction X ratio")
equal((Y_constant(delta)/(3*P)).subs(limit_point), c, "correction Y ratio")
print("Integer threshold family has charge 1 and the exact limiting fractions.")
print("An explicit affine correction cancels all eight derivatives; eta = c_* + eps.")

# Finite, exact rational checks of the transported vector in the original chart.
# These are examples, not a proof for all fluxes or all field points.
rational_point = {u: s.Rational(7, 3), xi: s.Rational(2, 5),
                  **dict(zip(b, (s.Rational(1, 2), s.Rational(-2, 3), s.Rational(3, 7)))),
                  **dict(zip(t, (s.Rational(3, 2), s.Rational(4, 3), s.Rational(5, 4))))}
factor_cases = [tuple((1, 0) if bit == 0 else (0, 1) for bit in key) for key in bits]
factor_cases.append(((1, 2), (1, -3), (1, 5)))
test_A = 2 + x[0] - 3*x[1] + 2*x[2] + 5*x[0]*x[1] - x[1]*x[2] + s.prod(x)
for case_number, factors in enumerate(factor_cases, 1):
    test_B = s.prod(p+q*xx for (p, q), xx in zip(factors, x))
    _, _, _, test_V = energies(test_A, test_B)
    components = []
    for (p, q), bi, ti in zip(factors, b, t):
        z = bi+s.I*ti
        component = -s.I*ti*(p+q*z)/(p+q*s.conjugate(z))
        components.append((s.re(component), s.im(component)))
    norm = s.Integer(18) + sum((re**2+im**2)/(2*ti**2)
                              for (re, im), ti in zip(components, t))
    equal(norm.subs(rational_point), s.Rational(39, 2), "transported length")
    derivative = -3*u*s.diff(test_V, u) + sum(
        re*s.diff(test_V, bi) + im*s.diff(test_V, ti)
        for (re, im), bi, ti in zip(components, b, t))
    residual = s.simplify((derivative-9*test_V).subs(rational_point))
    check(residual >= 0, "transported nonnegative residual " + str(case_number))
    # Reconstruct the constant-B representative with rational determinant-one maps.
    z = s.symbols("z1:4")
    maps, denominators, zpoint = [], [], {}
    for (p, q), zi, bi, ti in zip(factors, z, b, t):
        beta, d = (s.Integer(0), 1/s.Rational(p)) if p else (1/s.Rational(q), s.Integer(0))
        denominators.append(-q*zi+d)
        maps.append((p*zi+beta)/(-q*zi+d))
        old_T = (bi+s.I*ti).subs(rational_point)
        new_T = s.cancel((d*old_T-beta)/(q*old_T+p))
        zpoint[bi], zpoint[ti] = s.re(new_T), s.im(new_T)
    transformed_A = s.cancel(s.prod(denominators)*test_A.subs(dict(zip(x, maps))))
    transformed_B = s.cancel(s.prod(denominators)*test_B.subs(dict(zip(x, maps))))
    equal(transformed_B, 1, "constant representative")
    transformed_A = transformed_A.subs(dict(zip(z, x)))
    _, F_new, _, V_new = energies(transformed_A, s.Integer(1))
    new_point = {**rational_point, **zpoint}
    equal(V_new.subs(new_point), test_V.subs(rational_point), "full potential covariance")
    equal(residual, sum(p*F_new[p].subs(new_point) for p in F_new),
          "transported exact slope residual")
print("Nine rational-point tests: eight monomial tensors and one fully nonzero tensor.")
print("Each checks full potential covariance, ||X||^2 = 39/2 and the exact slope residual.")
