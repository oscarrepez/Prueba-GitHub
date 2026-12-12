import sympy as sp

x = sp.symbols("x")

f = x**3 - 3*x + 1

print("Función:", f)
print("Derivada:", sp.diff(f, x))
print("Integral:", sp.integrate(f, x))
print("Raíces:", sp.nroots(f))