# Dimension-sixteen `G=(8,6)` normal form and one-cell closure

Date: 2026-07-23T16:19:42+09:00
Agent: codex
Status: proved/agent
Structural derivations: `dim16_22_quadratic_classifier` and
`g43a42_classifier`; audited by the lead

## Outcome

Every algebra in the dimension-sixteen `(3,3)` profile `G=(8,6)` has a
rank-one small graded quadratic quotient. After choices of nonzero
covectors `alpha in X*` and `beta in Y*`, the quadratic, cubic, and quartic
dual tensors forced by associativity are

```text
p=alpha tensor beta,
h=alpha tensor beta tensor alpha,
f=beta tensor alpha tensor beta,
omega0=alpha tensor beta tensor alpha tensor beta,
omega1=beta tensor alpha tensor beta tensor alpha.        (1)
```

If `Q=(R1^gr)^perp`, then

```text
beta tensor alpha in Q.                                  (2)
```

If the quadratic consequences already give the actual one-dimensional
cubic layers, their two universal intersections with `Q` are exactly that
line. This extra tight-universal-cubic condition is not asserted here:
additional universal cubic classes can in principle be killed by new
minimal cubic relations.

The large-tail-only cell

```text
G=(8,6),       Aker=(8,5),       tail rank=(0,1)
```

is impossible over every field. The live `(3,3)` frontier therefore drops
from five numerical cells to four.

## Associative rank-one factorization

The small graded quadratic quotient is a line, so write

```text
(R0^gr)^perp=k p <= X* tensor Y*.
```

The two cubic dual lines factor through it as

```text
k h=k(p tensor alpha),       k f=k(beta tensor p)          (3)
```

for initially unspecified nonzero `alpha in X*` and `beta in Y*`. Since
`g4^0=1`, a nonzero small quartic tensor factors in the two associative ways

```text
p tensor alpha tensor delta
  = theta tensor beta tensor p.                            (4)
```

Flattening (4) at its first factor makes `p` rank one. Uniqueness of the
nonzero pure factors then permits rescaling so that `p=alpha tensor beta`
and gives all five tensors in (1). Membership of the cubic lines in the two
quadratic-factor spaces gives (2). Actual cubic dimension one alone does not
make the corresponding universal intersections one-dimensional.

This argument is over the original field and does not use a separable
closure or a finite-field orbit calculation.

## Exclusion of `Aker=(8,5)`

In this cell the small actual and graded kernels agree:

```text
R0^act=R0^gr=ker(alpha tensor beta).
```

Consequently its two full-factor spaces are

```text
L_X(R0^act)=ker alpha,       R_Y(R0^act)=ker beta,
```

and both have dimension two. Let `S=R1^act`; here `dim S=5`. One of the
exact top-summand tests requires

```text
S intersect (Y tensor L_X(R0^act))=0.                     (5)
```

But the two subspaces in (5) have dimensions five and six inside the
nine-dimensional space `Y tensor X`, so their intersection has dimension
at least two. This contradiction closes the cell. The opposite exact test
using `R_Y(R0^act)` gives the same contradiction.

## Remaining boundary

The two other `G=(8,6)` cells have a nonzero small quadratic-to-quartic
tail, so their actual small kernel is a codimension-one subspace of
`R0^gr`; the full-factor contradiction above no longer applies. Together
with the two cells in the profiles `G=(8,5)` and `G=(7,6)`, the exact live
list is

```text
G=(8,6): Aker=(7,5),(7,6),
G=(8,5): Aker=(7,5),
G=(7,6): Aker=(7,5).
```

## Canonical implications

- Use the repeated rank-one tensor normal form (1)--(2) throughout the two
  remaining `G=(8,6)` cells.
- Do not impose tight universal cubic intersections without separately
  excluding new minimal cubic relations.
- Remove `G=(8,6), Aker=(8,5)` from the arbitrary-field frontier.
- Retain exactly the four cells displayed above.
