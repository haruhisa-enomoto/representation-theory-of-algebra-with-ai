# Primitive deletion as a Schur pairing

Date: 2026-08-21T19:33:28+09:00
Agent: Codex (GPT-5)

## Setup

Let `A` be a basic representation-finite bound path algebra over an
algebraically closed field, let `S` be a simple module belonging to the
primitive idempotent `e`, and put `B=A/AeA`.  Order the indecomposable
`A`-modules as

```text
C = ind B,                 D = ind A \ ind B.
```

Thus `D` is exactly the set of indecomposables having `S` as a composition
factor.  Let `H` be the Hom-dimension matrix of `A-mod` and `K=H^(-1)` its
mesh matrix, with blocks indexed by `C,D`.  Write `1_C,1_D` for the relevant
all-one vectors and set

```text
h = (K_DD)^(-1),
a = (K^T 1)|_D = K_CD^T 1_C + K_DD^T 1_D,
b = (K 1)|_D   = K_DC 1_C + K_DD 1_D.              (1)
```

The principal Hom block `H_CC` is the Hom matrix of `B-mod`.  It is
invertible, and the block inverse formula gives

```text
H_CC^(-1)=K_CC-K_CD h K_DC.                          (2)
```

In particular `K_DD` is invertible.  No directedness, standardness, or sign
property of `h` is used below.

## Exact magnitude difference

The magnitude of a representation-finite module category is the sum of all
entries of its inverse Hom matrix.  Expanding (1)--(2) gives

```text
chi(A-mod)-chi(B-mod)
 = 1_D^T K_DD 1_D + 1_C^T K_CD 1_D
   + 1_D^T K_DC 1_C + 1_C^T K_CD h K_DC 1_C
 = a^T h b.                                            (3)
```

Since `rank(A)-rank(B)=1`, the surplus `S(A)=chi(A-mod)-rank(A)` therefore
satisfies

```text
S(A)-S(B)=a^T h b-1.                                   (4)
```

This is the unrestricted Schur-complement version of the arrow-minus-mesh
correction used earlier in the directed case.

## Removing the forced simple-hammock contribution

Let `d=(d_X)_(X in D)`, where `d_X=[X:S]`, and let `p` and `i` be the unit
vectors at the projective cover `P(S)` and injective envelope `I(S)`, viewed
inside `D`.  The two simple-hammock mesh identities are

```text
K_DD^T d=p,                    K_DD d=i.               (5)
```

Indeed, the full composition-multiplicity vector is zero on `C`; globally it
is the `P(S)` row and `I(S)` column of `H`, respectively.  Multiplication by
`K^T` and `K` gives (5).

Put

```text
m=d_(P(S))=d_(I(S))=[P(S):S]=[I(S):S],
x=a-p,                         y=b-i.                  (6)
```

The equality defining `m` is the equality of the corresponding diagonal
entries of the Cartan matrix and its transpose.  From (1) and the global
versions of (5),

```text
a^T d=1,                       d^T b=1.                (7)
```

Also `h i=d` and `p^T h=d^T`.  Hence

```text
a^T h b
 =(p+x)^T h(i+y)
 =m+(1-m)+(1-m)+x^T h y
 =2-m+x^T h y.                                        (8)
```

Combining (4) and (8) proves the exact pairing formula

```text
S(A)-S(B)=x^T h y-(m-1).                              (9)
```

Consequently primitive deletion is surplus-monotone at `S` if and only if

```text
x^T h y >= m-1.                                       (10)
```

If every nonsemisimple representation-finite algebra admits at least one
primitive idempotent satisfying (10), induction on the rank proves the
magnitude inequality.  Proving (10) for every primitive idempotent would be
a stronger sufficient statement.  The equality characterization would still
require analysis of the zero-pairing case.

## Diagnostic evidence and the remaining sign issue

The vectors `x,y` can have mixed signs, so entrywise nonnegativity of a
categorical realization of `h` would not by itself prove (10).  The next
theoretical task is to identify `h`, `x`, and `y` in Iyama's rejective/factor
tau-category and find the boundary pairing which forces the missing
`m-1` returns.

Two bounded diagnostics found no failure of (10):

- The 75-algebra `GF(2)` QPA corpus exhausted by AR knitting tested all 380
  primitive deletions.  Every surplus drop was nonnegative; relative to the
  unfolded radical-hammock excess, the additional drop had distribution
  `0:339, 1:28, 2:13`.
- QPA's nine fixed Bongartz--Gabriel numerical AR quivers and families
  `BG1,BG3,BG4,BG6,BG10` for parameters `1<=r<=10` tested 118 primitive
  deletions.  Their drop distribution was
  `0:82, 2:4, 4:6, 6:2, 8:2, 10:4, 12:4, 13:2, 14:4, 16:2, 18:2, 28:2,
  30:2`, with no malformed case or negative drop.

The commands were

```text
uv run python .research-scratch/magnitude-module-categories/general-deletion-hammock-probe.py
uv run python .research-scratch/magnitude-module-categories/factor-curvature-pairing.py --census
uv run python .research-scratch/magnitude-module-categories/bg-primitive-deletion.py --max-parameter 10
```

The actual-algebra census used QPA's Python binding over right modules and
`GF(2)` with ordinary bound-path-algebra conventions; its indecomposables were
obtained by uncapped AR knitting, not bounded-length enumeration.  The BG
test used QPA's predefined numerical AR data and exact integer/rational matrix
arithmetic.  The session preflight passed against `qpa-rust` 0.1.0 at adjacent
port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  These finite tests are
diagnostic evidence only and are not used in the proof of (9).

## Canonical implications

- Record (9) as the exact unrestricted primitive-deletion reduction.
- Make (10), interpreted through Iyama's factor/rejection category, the
  leading general proof route.
- Retain the stable-attachment, port-section, and ladder formulations as
  independent global routes rather than treating finite monotonicity evidence
  as a proof.
