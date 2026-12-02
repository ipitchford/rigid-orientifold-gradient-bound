"""Exact checks of the anisotropic rigid-orientifold bound. Run with Python and SymPy."""
from itertools import combinations, product
import sympy as sp


def check(condition, label):
    if not bool(condition):
        raise RuntimeError("Check failed: " + label)



bits = tuple(product(range(2), repeat=3))
# After expansion at arbitrary real axions and rescaling by their imaginary partners,
# a and b are the coefficients of A + 2 Re(N) B and B at (i,i,i), respectively.
a = dict(zip(bits, sp.symbols("a0:8", real=True)))
b = dict(zip(bits, sp.symbols("b0:8", real=True)))
u = sp.Symbol("u", positive=True)
h, r = b[(0, 0, 0)], b[(1, 1, 1)]
omega = [b[tuple(int(j == k) for k in range(3))] for j in range(3)]
q = [b[tuple(int(j != k) for k in range(3))] for j in range(3)]

# NS bracket read directly from (4.31) using the metric in (4.30).
# Rescaling the axion-dressed components by the product of the corresponding t's
# preserves the homogeneous Bianchi equations.
ns = (h**2 + r**2 + 4 * sum(t**2 for t in omega + q)
      - 3 * sum(omega)**2 - 3 * sum(q)**2 + 6 * h * sum(q) + 6 * r * sum(omega))
ns_remainder = sum(
    h*q[3-j-k] - omega[j]*omega[k] + r*omega[3-j-k] - q[j]*q[k]
    for j,k in combinations(range(3), 2)
)
check(sp.expand(ns - sum(x**2 for x in b.values()) - 6*ns_remainder) == 0, "verify.py:25")
print("Encoded NS bracket minus the square norm equals six times the Bianchi remainder.")

# Shukla's flux orbits (B.4) are the Taylor coefficients of the translated
# polynomial. This two-dimensional matrix translates and rescales one factor.
x,y = sp.symbols('x y', real=True)
M = sp.Matrix([[1,x],[x,x*x+y*y]])/y
J = sp.Matrix([[0,1],[-1,0]])
change = sp.Matrix([[1,x],[0,y]])
check(sp.simplify(change.T*change/y - M) == sp.zeros(2), "verify.py:34")
check(sp.simplify(change.T*J*change/y - J) == sp.zeros(2), "verify.py:35")
# The three tensor factors reproduce the RR bracket (4.33) and the local term
# of (4.39), including its signs.
epsilon = sp.kronecker_product(J,J,J)
pairing = sum((-1)**sum(key) * b[key] * a[tuple(1 - k for k in key)] for key in bits)
check(sp.expand((sp.Matrix(list(b.values())).T * epsilon * sp.Matrix(list(a.values())))[0] - pairing) == 0, "verify.py:40")
check(sp.expand((sp.Matrix(list(b.values())).T * epsilon * sp.Matrix(list(b.values())))[0]) == 0, "verify.py:41")
print("Translation/rescaling matrices and the alternating coefficient pairing agree.")

# The factorwise SL(2,R) equivariance of the metric, written without complex
# denominators. The identity includes the determinant-one condition as a factor.
aa,bb,cc,dd,p,q0 = sp.symbols('alpha beta gamma delta p q', real=True)
det = aa*dd-bb*cc
z=x+sp.I*y
abs2=lambda f: sp.expand(f*sp.conjugate(f))
den=cc*z+dd
num=aa*z+bb
real_scaled=sp.re(sp.expand(num*sp.conjugate(den)))
M_scaled=sp.Matrix([[abs2(den),real_scaled],[real_scaled,abs2(num)]])/y
L=sp.Matrix([[dd,bb],[cc,aa]])
check((L.T*M*L-M_scaled).applyfunc(sp.factor) == sp.zeros(2), "verify.py:55")
check((L.T*J*L-det*J).applyfunc(sp.factor) == sp.zeros(2), "verify.py:56")
check(sp.simplify(sp.im(sp.expand(num*sp.conjugate(den))) - det*y) == 0, "verify.py:57")
print("All three norm factors and the local charge transform covariantly.")

# Flattening minors, compared with the six face minors plus three independent
# equations equating the four long-diagonal products.
diagonals = [h*r] + [omega[j] * q[j] for j in range(3)]
source_equations = set()
for j, k in combinations(range(3), 2):
    remaining = 3 - j - k
    source_equations.update((omega[j]*omega[k] - h*q[remaining], q[j]*q[k] - r*omega[remaining]))
source_equations.update(x - y for x, y in combinations(diagonals, 2))
with_signs = source_equations.union(-e for e in source_equations)
minors = set()
for axis in range(3):
    columns = []
    for other in product(range(2), repeat=2):
        indices = [other[:axis] + (bit,) + other[axis:] for bit in range(2)]
        columns.append([b[key] for key in indices])
    for x, y in combinations(columns, 2):
        minor = x[0] * y[1] - x[1] * y[0]
        minors.update((minor, -minor))
check(minors == with_signs, "verify.py:78")
print("Encoded Bianchi polynomials match all flattening minors, up to sign.")

# The real scaling used by the proof at the constant-B representative.
# For degree k in A the RR term is the p=(6-2k) form.
for k in range(4):
    weight = 3*4 - (2*k - 3)
    check(weight == 9 + (6 - 2*k), "verify.py:85")
check(3*2 - (-3) == 9, "verify.py:86")
check(3*3 == 9, "verify.py:87")
length_sq = 2 * 3**2 + 3 * sp.Rational(1, 2)
check(9**2 / (2 * length_sq) == sp.Rational(27, 13), "verify.py:89")
print("The slope inequality gives epsilon_V >= 27/13.")

# Exact, integer generic S8 example demonstrating reduction by three independent
# changes of variables in SL(2,Z).
z = sp.symbols("z1:4")
omega_example = (2, -3, 5)
den = [1 - off*zj for zj, off in zip(z, omega_example)]
mobius = [zj/d for zj, d in zip(z, den)]
check(sp.factor(sp.prod(den) * sp.prod(1 + off*t for off, t in zip(omega_example, mobius))) == 1, "verify.py:98")
print("The explicit S8 example maps to B'=1 exactly.")
