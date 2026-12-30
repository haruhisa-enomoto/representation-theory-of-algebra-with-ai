# Complete phantom GARC-tail obstruction

Date: 2026-08-05T03:19:33+09:00
Agent: codex

## Status and conclusion

The argument below is `proved/agent`.  It strengthens P16 from the explicit
Mattoo families to **every nonzero object of the Krah phantom**.  If such an
object is sent through the ordinary symmetric-trivial-extension compiler,
the resulting module has nonzero self-extensions in infinitely many positive
degrees.  Thus no internal phantom object can give an eventually self-Ext-
vanishing witness for numerical GARC or Auslander's Condition by this route.

This closes the former extremal-torsion gap.  It does not assert that the
trivial-extension algebra satisfies GARC for all of its modules.

## 1. There is no nonzero all-torsion object in the phantom

Let `X` be the blowup of `P^2` at the ten very general points in Krah's
construction, and let

```text
P=<E_1,...,E_13>^perp.
```

The dual twists occurring in this exceptional collection are

```text
O(2F), O(F), O(D_1),...,O(D_10), O.
```

Suppose that every cohomology sheaf `T_q=H^q(E)` of `E in P` is torsion.
For each exceptional object, the hypercohomology spectral sequence computing
`RHom(E_j,E)` has only sheaf-cohomology columns zero and one, and hence
degenerates at page two.  Orthogonality then says that each `T_q` is acyclic
after all thirteen displayed twists.

For a torsion sheaf `T` on a smooth surface,

```text
chi(T tensor O(D)) = chi(T)+c_1(T).D.
```

The twists by `O`, `O(F)`, and the ten `O(D_i)` therefore imply

```text
chi(T)=0,       c_1(T).F=0,       c_1(T).D_i=0.             (1)
```

Krah's reflection sends the standard Picard basis to
`F,D_1,...,D_10`.  Nondegeneracy of the intersection form gives `c_1(T)=0`.
The effective divisorial cycle of a torsion sheaf must consequently vanish,
so `T` is zero-dimensional; now `chi(T)=length(T)=0` gives `T=0`.
Therefore a nonzero object of `P` always has positive-rank cohomology.

Mattoo's divisor/reflection and exceptional-collection conventions are in
arXiv:2510.26107v1, `Arxiv-10.29.25-Submission.tex` lines 101--150.

## 2. The middle hyper-Ext column is permanent

For any `E in D^b(coh X)` and line bundle `L`, use

```text
E_2^{p,q}
 = direct-sum_r Ext_X^p(H^r(E),H^(r+q)(E) tensor L)
 => Hom_X^(p+q)(E,E tensor L).                             (2)
```

Since `X` is a surface, only `p=0,1,2` occur.  Every differential entering
the `p=1` column from page two onward would start in a negative column, and
every differential leaving it would land beyond column two.  Hence the
entire `p=1` column is permanent.

Now take `0!=E in P`.  Since `K_0(P)=0`,

```text
sum_r (-1)^r rank H^r(E)=0.                               (3)
```

Section 1 provides one positive-rank cohomology sheaf, and (3) forces a
second one of the opposite parity.  Choose degrees `u<v` with

```text
A=H^u(E), B=H^v(E),       rank(A)=a>0, rank(B)=b>0.
```

For `L=omega_X^{-k}`, surface Riemann--Roch and `K_X^2=-1` give

```text
chi_X(A,B tensor omega_X^{-k})=-(ab/2)k^2+O(k).            (4)
```

Thus `Ext_X^1(A,B tensor omega_X^{-k})` is nonzero for every sufficiently
large `k`.  It is a direct summand of the permanent term
`E_2^{1,v-u}`, so

```text
Hom_X^(1+v-u)(E,E tensor omega_X^{-k}) != 0       (k >> 0). (5)
```

## 3. The ordinary self-Ext tail

Let `Gamma` be the Krah tilting algebra, `R=T(Gamma)` its symmetric trivial
extension, and `X_E` the ungraded Happel lift of `E`.  With the established
conventions,

```text
Ext_R^n(X_E,X_E)
 = direct-sum_m Hom_X(E,E tensor omega_X^m[n+3m]).         (6)
```

In (6), set `m=-k` and `n=3k+1+v-u`.  Equation (5) yields

```text
Ext_R^(3k+1+v-u)(X_E,X_E) != 0                   (k >> 0). (7)
```

This is an infinite arithmetic progression of positive self-extensions.
Mattoo's anti-equivalence between the right phantom used here and Krah's
original phantom transports the conclusion to either convention.

The phantom's vanishing `K_0` and the anti-equivalence are recorded in
Mattoo, arXiv:2510.26107v1, source lines 101--119 and 134--144.  The
Serre/Nakayama and graded Happel conventions behind (6) are in
Chan--Darpö--Iyama--Marczinzik, arXiv:2012.11927v4, source lines 497--520.

## 4. Materiality check: symmetric GARC is already refuted

The ambient algebra `R` is symmetric, but symmetric GARC counterexamples are
not new.  Diveris--Purin explicitly recall the Liu--Schulz symmetric algebra
with a nonprojective module of extension degree one
(arXiv:1309.1088v1, `arxiv-source.tex` lines 137--148 and 430--430), and
Marczinzik gives the familiar local eight-dimensional symmetric presentation
and the infinite-order syzygy drift explicitly
(arXiv:1608.04212v2, `arxiv-source.tex` lines 971--1005).

Thus even a surviving module over `T(Gamma)` would need a genuinely
phantom-dependent additional feature to be publication-worthy.  Equation
(7) proves that no module coming directly from an object of `P` survives.

## Canonical implications

- Supersede P16's residual extremal-torsion opportunity: the anti-canonical
  trivial-extension compiler fails for every nonzero phantom object.
- Do not search for further cones, projected torsion sheaves, or Mattoo
  families inside this compiler.
- Do not treat symmetry alone as novelty for a future GARC witness; the
  Liu--Schulz family already supplies symmetric counterexamples.
