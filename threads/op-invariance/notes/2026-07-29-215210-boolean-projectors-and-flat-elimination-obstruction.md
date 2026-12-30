# Boundary atoms give Boolean projectors, but homogeneous kernel/cokernel elimination already fails on `A_3`

Date: 2026-07-29T21:52:10+09:00
Agent: Codex
Type: proof and route obstruction
Strand: direct AR boundary-Horn balance
Campaign: algebraically closed OP resolution

## 1. Boolean function algebra

Let `V=ind A`, and use a variable `z_v` for the assertion that `v` is
kept.  Work in the Boolean function algebra

```text
R_V = k[z_v : v in V]/(z_v^2-z_v : v in V).
```

Evaluation identifies `R_V` with the algebra of `k`-valued functions on
the Boolean cube `2^V`.  For a Horn implication

```text
T ==> x
```

its violation indicator is the idempotent

```text
a_(T,x) = (product_(t in T) z_t)(1-z_x).               (1.1)
```

Consequently, if `H` is any finite implication basis, then

```text
g_H = product_((T=>x) in H) (1-a_(T,x))                (1.2)
```

is exactly the indicator of the models of `H`.  If

```text
Tr_q(f)=sum_(K subseteq V) q^|K| f(K),                 (1.3)
```

then its Hamming-weight model enumerator is

```text
R_H(q)=Tr_q(g_H).                                      (1.4)
```

This is an exact algebraic linearization: products, not a choice of
minimal witnesses, impose simultaneous Horn constraints.

## 2. Active atoms are the canonical bad-pattern projectors

Use the Q atoms and immediate predecessor boundaries of
`2026-07-29-212235-active-atom-obstructions-and-boundary-horn-basis.md`.
For a Q atom `B`, put

```text
a_B^Q
 = (product_(u in partial^-(B)) z_u)
   (product_(b in B) (1-z_b)).                         (2.1)
```

At the point indexed by a kept set `K`, with deleted complement `D`,
equation (2.1) is one exactly when

```text
B subseteq D,             D cap partial^-(B)=emptyset;
```

that is, exactly when `B` is active in `D`.  The exact obstruction theorem
therefore gives

```text
g_Q = product_(B a Q atom) (1-a_B^Q),                  (2.2)
R_Q(A;q)=Tr_q(g_Q).                                    (2.3)
```

Dually,

```text
g_S = product_(B an S atom) (1-a_B^S),                 (2.4)
R_S(A;q)=Tr_q(g_S),                                    (2.5)
```

where `a_B^S` uses the successor boundary.  Expanding (2.2) is precisely
ordinary bad-event inclusion--exclusion.  Incompatible atom families vanish
pointwise because they require some `z_v` and `1-z_v` simultaneously; a
compatible family gives its forced atom union, forced boundary, and free
spectators.  Thus (2.2) recovers the decorated atom formula without a
separate SCC calculation.

This formulation makes Boolean-square coherence automatic on each shore:
all bad-pattern projectors commute.  The remaining OP problem is the
rank-weighted trace identity

```text
Tr_q(g_Q)=Tr_q(g_S).                                   (2.6)
```

It is not a labelwise equality in `R_V`.

## 3. The first proposed kernel/cokernel mechanism is too strong

A natural hope after the boundary-Horn reduction was that Q and S
bad-pattern ideals are homogeneous flat degenerations of one common
exact-sequence ideal.  Such a construction would preserve the filtered
Hilbert function of the Boolean model coordinate rings, not merely their
total dimensions.  The hereditary inward `A_3` fork rules this out.

Use the fixed labels `0,...,5`.  The semantically minimal implication
systems are

```text
Q:
  0=>3,  2=>5,  4=>3,  4=>5,  {0,2}=>4;

S:
  0=>1,  2=>1,  4=>0,  4=>2.                           (3.1)
```

Both have 24 models.  Let `I_Q,I_S` be their vanishing ideals in
`k[z_0,...,z_5]`, including `z_i^2-z_i`.  In graded lexicographic order
`z_0>...>z_5`, a Gröbner basis for `I_Q` has leading monomials

```text
z_i^2                         (0<=i<=5),
z_0 z_3, z_2 z_5, z_3 z_4, z_4 z_5,
z_0 z_2 z_4.                                      (3.2Q)
```

Indeed the non-Boolean basis elements can be taken to be

```text
z_0(z_3-1), z_2(z_5-1), z_4(z_3-1), z_4(z_5-1),
z_0 z_2(z_4-1).
```

For `I_S`, the leading monomials are

```text
z_i^2                         (0<=i<=5),
z_0 z_1, z_1 z_2, z_0 z_4, z_1 z_4, z_2 z_4.      (3.2S)
```

Here `z_4(z_1-1)` is the one additional Gröbner-basis consequence beyond
the four displayed implications in (3.1).  Buchberger reduction is immediate
from these factorizations and the Boolean relations.

The standard squarefree monomials of (3.2Q) and (3.2S) therefore give the
filtered Hilbert increments

```text
h_Q=(1,6,11,6),
h_S=(1,6,10,6,1).                                     (3.3)
```

For example, the degree-two entries are `15-4=11` and `15-5=10`;
counting independent squarefree monomials in the two displayed
leading-monomial systems gives the remaining entries.  Both sums are 24,
as required by ordinary OP for this algebra, but the filtrations differ.

Hence the following mechanism is refuted already in hereditary `A_3`:

> a grading-preserving flat family, or a common homogeneous Gröbner
> deformation, whose two special fibers are the Q and S Boolean model
> coordinate rings.

This also rules out interpreting kernel/cokernel elimination as a local
degree-preserving replacement of bad-pattern generators.  The equality
appears only after the complete Hamming-weight trace has been taken.

## 4. Correct surviving target

The general rejective-packet Horn theorem already supplies an exact local
kernel/cokernel calculus, while
`2026-07-15-142536-codex-full-colon-packet-minors-and-loop-recursion-obstruction.md`
shows that no proper termwise graded packet recursion is universal.  The new
calculation above excludes the remaining homogeneous-flat interpretation.

Thus a viable direct proof must construct one of the following genuinely
global objects:

1. a rank-layer trace-zero decomposition of `g_Q-g_S` in the Boolean
   function algebra;
2. a signed complex whose differential is allowed to mix the auxiliary
   polynomial/filter degree while preserving Hamming rank; or
3. a context-dependent kernel/cokernel current assembled only after all
   atom projectors have been totalized.

An atomwise map, a proper packet recursion, and a grading-preserving
Gröbner/flat transport are now all excluded.  The first still-open algebraic
target is an independently constructed rank-preserving signed current for
the projector difference (2.6).

## Canonical implications

- Interpret the boundary-Horn theory through the exact Boolean projectors
  (2.1)--(2.5).
- Do not describe the next step as a local or homogeneous kernel/cokernel
  elimination.
- Seek a global Hamming-rank-preserving signed current; auxiliary resolution
  degree must be allowed to mix.
