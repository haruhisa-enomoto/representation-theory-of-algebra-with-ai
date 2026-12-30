"""Exact Euler-form identities used in the wild-corner obstruction."""
import sympy as s


def main():
    a, b, c, d, v, w, p, q, m, z = s.symbols("a b c d v w p q m z")
    old = s.Matrix([[5, 1, 4], [1, 1, 1], [4, 3, 4]])
    cross = s.Matrix([[0, 3*v-w, v], [0, 3*p-q, p]])
    small = s.Matrix([[a, b], [c, d]])
    full = old.row_join(s.zeros(3, 2)).col_join(cross.row_join(small))
    coefs = s.Poly((full+z*full.T).det(method="domain-ge"), z)
    area = p*w-q*v
    assert s.expand(coefs.nth(2)-3*coefs.nth(1)-5*((area-2*(b-c))**2-small.det())) == 0

    chain = {a: m+1, b: m+2, c: m, d: m+1}
    norm = lambda x, y: x*x-3*x*y+y*y
    assert s.expand(coefs.nth(1).subs(chain)+4*(m+1)*norm(v-p, w-q)-10*area+19) == 0
    sym = (full+full.T).subs(chain)
    balanced = sym.subs({p: v, q: w})
    assert balanced[:, 3] == balanced[:, 4]
    assert s.expand(balanced[:4, :4].det()+16*(4*(m+1)+norm(v, w))) == 0
    square = sym.subs({w: v, q: p})
    assert s.expand(square.det()-32*(m+1)*(v-p)**2) == 0
    print("General Cartan pencil, chain coefficient, and symmetrized determinant/minor checks passed.")


if __name__ == "__main__":
    main()
