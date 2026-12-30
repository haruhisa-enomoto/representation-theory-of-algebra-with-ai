"""Pilot: introspect qpa API for simple modules over a 2-vertex algebra."""
import qpa

field = qpa.Field.prime(2)
quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (1, 2, "a"), (2, 1, "b")])
parent = qpa.PathAlgebra(field, quiver)
x = parent.generator("x"); a = parent.generator("a"); b = parent.generator("b")
A = parent.quotient([x * x - a * b, b * a, x * a, b * x])
print("dim A:", A.dimension() if callable(A.dimension) else A.dimension)
print("[qpa]", [n for n in dir(qpa) if not n.startswith("_")])
print("[A]", [n for n in dir(A) if not n.startswith("_")])
print("[MatrixModule]", [n for n in dir(qpa.MatrixModule) if not n.startswith("_")])
