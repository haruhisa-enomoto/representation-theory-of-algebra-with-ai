Date: 2026-07-12 16:00 JST
Agent: codex
Type: proof

# Projective-mass asymmetry rules out an aggregate Auslander duality already on the hereditary fork

## Outcome

Keep the campaign's right-module convention

```text
G = direct-sum_(X in ind A) X,
Gamma = End_A(G),
I_C = Gamma e_C Gamma.
```

The coordinate-ideal dictionary says

```text
C quotient closed  iff  (I_C)_Gamma is projective,
C submodule closed iff  _Gamma(I_C) is projective.          (0.1)
```

For the two projective cases define their Krull--Schmidt masses

```text
rho_Q(C) = number of indecomposable summands of (I_C)_Gamma,
rho_S(C) = number of indecomposable summands of _Gamma(I_C),
```

counting multiplicity.  Any additive (possibly contravariant) equivalence
between the two projective categories preserves this mass.  Therefore a
rank-preserving state pairing implemented on the abstract projective ideals
would force equality of the bivariate enumerators

```text
M_Q(A;u,v) = sum_(C in L_Q(A)) u^|C| v^rho_Q(C),
M_S(A;u,v) = sum_(C in L_S(A)) u^|C| v^rho_S(C).            (0.2)
```

This necessary condition fails already for the hereditary incidence algebra

```text
A = k(1 -> 2 <- 3).
```

Indeed, at coordinate rank one,

```text
[u] M_Q = 2v + v^4,
[u] M_S = v + 2v^3.                                       (0.3)
```

Thus there is no rank-preserving bijection `Phi:L_Q(A)->L_S(A)` for which
the right-projective module `I_C` is carried to the left-projective module
`I_(Phi(C))` by an additive projective duality, even if `Phi` is allowed to
be an arbitrary permutation of states and is not required to preserve
inclusion.  This strictly strengthens the earlier primitive-coordinate and
flag obstructions for this route.

In particular, the standard projective dual `Hom_Gamma(-,Gamma)`, the
Nakayama functor followed by vector-space duality, a Morita
auto/anti-equivalence, or a Ringel equivalence after an identification of its
target with `Gamma` cannot produce the OP pairing **if it is required to send
the projective coordinate ideals as abstract modules to projective coordinate
ideals**.  Dominant dimension does not repair the mismatch: it restricts the
standard dualities on the projective-injective corner, while (0.3) is already
an invariant of the full projective terms.

This is a no-go for the functorial mechanism, not a counterexample to OP.
The ordinary rank profiles of the fork still agree.

## 1. The mass formula from traces and joint kernels

For a quotient-closed `C`, put

```text
t_C(X) = Tr_(add C)(X).
```

The direct trace proof of (0.1) gives

```text
e_X I_C = Hom_A(G,t_C(X)),
(I_C)_Gamma = direct-sum_(X in ind A) Hom_A(G,t_C(X)).      (1.1)
```

Every `t_C(X)` belongs to `add C`.  Since `Hom_A(G,-)` is the
Krull--Schmidt equivalence `add G -> proj-Gamma`, (1.1) gives the exact
formula

```text
rho_Q(C)
  = sum_(X in ind A) (number of indecomposable summands of t_C(X)),
                                                                  (1.2)
```

with multiplicity.

Dually, for a submodule-closed `D`, set

```text
k_D(X) = intersection_(Y in D, f:X->Y) ker f,
q_D(X) = X/k_D(X).
```

Then `q_D(X)` belongs to `add D` and

```text
I_D e_X = Hom_A(q_D(X),G),
_Gamma(I_D) = direct-sum_(X in ind A) Hom_A(q_D(X),G),     (1.3)
```

so

```text
rho_S(D)
  = sum_(X in ind A) (number of indecomposable summands of q_D(X)).
                                                                  (1.4)
```

Equations (1.2)--(1.4) use the full projective multiplicity vectors, not
only their primitive supports.  The retained support of
`Hom_Gamma(I_C,Gamma)` is just `C`, as recorded in
`2026-07-12-1545-codex-dual-complex-rejective-complement.md`; the mass is the
additional invariant that every additive projective equivalence must also
preserve.

## 2. Hand calculation for the hereditary fork

Write the six indecomposables as

```text
a=S_1,  b=S_2,  c=S_3,
x=M_12, y=M_23, t=M_123.
```

The only quotient-closed singleton states and the only submodule-closed
singleton states are the three simples `{a}`, `{b}`, `{c}`.  Hence these are
exactly the states contributing to `[u]` in both sides of (0.2).

For quotient traces, the nonzero entries are

```text
C={a}:  t_C(a)=a;
C={b}:  t_C(b)=t_C(x)=t_C(y)=t_C(t)=b;
C={c}:  t_C(c)=c.                                         (2.1)
```

Here `b` is the common simple submodule of `x`, `y`, and `t`; there is no
nonzero map from `a` or `c` into a larger indecomposable.  Formula (1.2)
therefore gives

```text
rho_Q({a})=1,  rho_Q({b})=4,  rho_Q({c})=1.                (2.2)
```

For the joint-kernel quotients, the nonzero entries are

```text
D={a}:  q_D(a)=q_D(x)=q_D(t)=a;
D={b}:  q_D(b)=b;
D={c}:  q_D(c)=q_D(y)=q_D(t)=c.                           (2.3)
```

Equivalently, `a` is a simple quotient of `a,x,t`, `c` is a simple quotient
of `c,y,t`, and `b` is a quotient only of itself.  Formula (1.4) gives

```text
rho_S({a})=3,  rho_S({b})=1,  rho_S({c})=3.                (2.4)
```

Equations (2.2) and (2.4) prove (0.3).

## 3. Exact functorial consequence

Let

```text
F: proj-Gamma -> Gamma-proj
```

be any additive contravariant equivalence.  More generally, the same argument
works for an additive equivalence after replacing one side by the projective
category of an identified Ringel or Morita dual.  Such an equivalence sends
indecomposable objects to indecomposable objects and preserves direct-sum
multiplicities.  Hence

```text
F((I_C)_Gamma) isomorphic to _Gamma(I_(Phi(C)))
```

for a rank-preserving bijection `Phi` would imply equality of (0.2).  The
rank-one coefficients (0.3) contradict this.

This leaves logically open a noncoordinate aggregate cancellation which does
not pair the projective ideals as modules.  It also leaves open a construction
using the complete embedded two-term complexes plus genuinely new
combinatorics; the natural supports and cohomologies of those complexes are
already separated in `2026-07-12-1545-codex-dual-complex-rejective-complement.md`.
Neither possibility is a consequence of dominant dimension, ordinary
Nakayama duality, or standard characteristic-tilting/Ringel duality alone.

## Proposed ledger changes

- Add `proved/agent`: the bivariate projective-mass enumerators (0.2) are a
  necessary invariant for any rank-preserving Q/S pairing implemented by an
  additive equivalence of projective categories.
- Add under the Auslander/Ringel dead end: for the hereditary incidence fork,
  the rank-one coefficients are `2v+v^4` on the quotient side and
  `v+2v^3` on the submodule side.  Thus even an arbitrary state permutation
  cannot pair the coordinate ideals through projective duality; no inclusion
  preservation or primitive-coordinate permutation is assumed.
- Keep Incidence OP and weak Incidence OP open.  The obstruction concerns the
  proposed mechanism, not the ordinary coordinate-rank enumerators.
