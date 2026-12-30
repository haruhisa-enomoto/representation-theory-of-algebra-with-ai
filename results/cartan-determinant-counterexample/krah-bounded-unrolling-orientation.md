# The Krah--Chang--Tang bounded unrolling has unitriangular orientation

Date: 2026-08-24T22:39:43+09:00
Agent: codex
Status: verified-computationally by exact integer arithmetic; the geometric
resolution and unitriangular implication are proved/agent

## Scope and conventions

Let `X` be the blow-up of `P^2_C` at ten general points, with pullback `H`
and exceptional divisors `E_1,...,E_10`.  Use the full strong exceptional
collection

```text
T=(O,O(E_1),...,O(E_10),O(H),O(2H))
```

and `A=End_X(T)^op`, up to the harmless transpose forced by the left/right
module convention.  Krah's presilting object is

```text
P=O plus O(D_i)[2] (1<=i<=10) plus O(F)[4] plus O(2F)[6],
D_i=-6H+2 sum_j E_j-E_i,
F=-19H+6 sum_i E_i.
```

After a common shift its minimal projective complexes are supported in
degrees `0,...,6`.  Chang--Tang therefore use `B=A tensor R_6` and adjoin
the 78 disk projectives `D_r(Ae_j)`, for `0<=r<6` and `1<=j<=13`.
The transferred module has 91 indecomposable summands.

The calculation is over characteristic zero.  Every matrix entry is an
ordinary integer Hom dimension, and every determinant is evaluated exactly
over the integers.

## Strong collection and the minimal Betti table

In the displayed order, the Hom matrix of `T` has diagonal one and the only
nonzero off-diagonal entries

```text
Hom(O,O(E_i))=1,       Hom(O,O(H))=3,       Hom(O,O(2H))=6,
Hom(O(E_i),O(H))=2,    Hom(O(E_i),O(2H))=5,
Hom(O(H),O(2H))=3.
```

An explicit right dual is

```text
O,
O_{E_i}(-1)                         (1<=i<=10),
(pi^* Omega^1_{P^2}(1) tensor O(sum E_i))[1],
O(sum E_i-H)[2].
```

The exceptional-divisor sequences, the pulled-back Euler sequence, and
Serre duality give the following minimal projective multiplicities after the
common normalization:

```text
O:       degree 6: O

D_j[2]:  degree 4: E_j plus 2 E_i for every i!=j
          degree 5: 30 H
          degree 6: 12 (2H)

F[4]:    degree 2: 6 E_i for every i
          degree 3: 99 H
          degree 4: 40 (2H)

2F[6]:   degree 0: 12 E_i for every i
          degree 1: 200 H
          degree 2: 81 (2H).
```

As a regression check, the terminal alternating classes reproduce the Euler
vectors

```text
O:    (1;0,...,0;0;0),
D_j:  (1;1 at j, 2 otherwise;6;12),
F:    (3;8,...,8;21;40),
2F:   (6;17,...,17;43;81).
```

## Exact orientation result

Iterating Chang--Tang's canonical projective presentation gives, for a
complex with term vector `x^r`, the projective-class vector at line layer
`i`

```text
g_i=sum_{r<=i} (-1)^(i-r) x^r.
```

The verifier constructs the resulting exact `91 x 91` Hom matrix.  It has:

```text
diagonal entries                 {1}
nonzero off-diagonal arrows      932
directed Hom graph               acyclic
full determinant                 1
```

After any topological ordering the Hom matrix is unitriangular.  A principal
submatrix inherits the induced topological ordering, so every one of its
principal minors is exactly one.  In particular, none of the `2^91-1`
nonempty sums of the thirteen Krah modules and the 78 compatible disk
projectives has negative Cartan determinant.  Exact rank-two and rank-three
enumeration, respectively `4095` and `121485` minors, is retained as a
regression check.

This is a sign obstruction only.  It does not assert finite global dimension
for arbitrary proper endomorphism algebras, because no such assertion is
needed once their Cartan determinants are all one.

## Source locators

- Krah, arXiv:2304.01269v2, source `phantom_on_rat_surface.tex`, lines
  315--342 and 442--458: the divisors, full strong collection, shifts,
  presilting property, and nonfullness.
- Chang--Tang, arXiv:2608.20722v1, source
  `Tilting-completion-self-orthogonal.tex`, lines 426--500 and 589--642:
  complex-module convention, canonical projective presentation, and the
  78-disk transfer construction; lines 742--825 identify the Krah input.

## Reproduction

```text
uv run ruff check experiments/cartan-determinant-counterexample/verify_krah_bounded_unrolling_orientation.py
uv run python experiments/cartan-determinant-counterexample/verify_krah_bounded_unrolling_orientation.py \
  --output data/cartan-determinant-counterexample/krah-bounded-unrolling-orientation.json
```

The named JSON output is local and ignored by Git.
