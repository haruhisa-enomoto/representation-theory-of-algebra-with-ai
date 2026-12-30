# A cyclic Nakayama counterexample to the 1-Gorenstein Bruhat converse

Date: 2026-08-11T00:16:21+09:00
Agent: codex
Status: proved/agent for arXiv:2501.09447v1 only; exact QPA verification over
`Q`, `GF(2)`, and `GF(5)`

## Correction

ArXiv:2501.09447v2 was submitted on 2026-07-18 and strengthens the question to
`2`-Gorenstein **acyclic** quiver algebras.  The example below is cyclic and
has `pd I^1=6`, so it does not address the current v2 question.  The
calculation remains a valid counterexample to the v1 formulation.  See the
[`v2 scope-correction audit`](2026-08-11-155106-kmt-v2-scope-correction.md).

## Target and current literature status

In arXiv:2501.09447v1, Klász--Marczinzik--Thomas ask whether a 1-Gorenstein
algebra of finite global dimension is necessarily Auslander regular when, in
an admissible ordering of the simples, its Coxeter matrix admits a Bruhat
factorization

```text
C=U_1 P U_2,  with U_1=id.
```

That formulation is at TeX lines 775--819.  ArXiv:2501.09447v2, submitted on
2026-07-18, replaces it by a `2`-Gorenstein acyclic-quiver question; the example
below does not address the revision.  Klász--Kleinau--Marczinzik,
arXiv:2604.02146v1, prove related converses for linear Nakayama and suitable
acyclic monomial algebras; their acyclic hypothesis does not include the cyclic
algebra below.

There is a typographical conflict in v1's definition of admissible order.  Line
227 displays an implication that orders grades increasingly, whereas line 228
says “non-increasing,” the proof at lines 519--520 uses non-increasing grades,
and the example at lines 798--817 places its unique positive-grade simple
first.  The v1 question and the theorem it is meant to converse therefore use
the operative, non-increasing-grade convention.  That is the convention below;
v2 corrects the displayed implication.

All modules are finite-dimensional right modules.  Paths multiply
left-to-right.

## The algebra

Let `k` be any field and let `Q` be the oriented six-cycle

```text
     a1      a2      a3      a4      a5      a6
1 ------> 2 -----> 3 -----> 4 -----> 5 -----> 6 -----> 1.
```

Set

```text
A = kQ/(a1 a2 a3 a4,
         a2 a3 a4 a5,
         a3 a4 a5 a6 a1,
         a5 a6 a1 a2 a3).
```

This is the connected cyclic Nakayama algebra with Kupisch series

```text
(4,4,5,6,5,5),
```

and `dim_k A=29`.  Write `P_i=e_iA`, `S_i=P_i/rad P_i`, and `I_i=I(S_i)`.
For an index read modulo six, write `M(i,l)` for the uniserial right module of
length `l` with top `S_i`.

## Finite global dimension

The following table lists the terms, from degree zero upward, in the minimal
projective resolutions of the simples:

| Simple | Projective terms `P_0,P_1,...` | Projective dimension |
|---|---|---:|
| `S1` | `P1,P2,P5,P6,P4,P5` | 5 |
| `S2` | `P2,P3,P6,P2,P5,P6,P4,P5` | 7 |
| `S3` | `P3,P4,P2,P4,P6,P4,P5` | 6 |
| `S4` | `P4,P5` | 1 |
| `S5` | `P5,P6,P4,P5` | 3 |
| `S6` | `P6,P1` | 1 |

Each kernel is the unique uniserial submodule with the displayed next
projective cover, so the table follows directly by comparing tops and lengths.
All differentials have radical image, hence the resolutions are minimal.
Consequently

```text
gldim A = 7.
```

This calculation uses only the path bases and is independent of `k`.

## One-Gorenstein but not Auslander regular

The indecomposable injectives and their projective dimensions are

| Injective | Uniserial description | Projective dimension |
|---|---|---:|
| `I1` | `M(3,5)=P3` | 0 |
| `I2` | `M(4,5)` | 7 |
| `I3` | `M(4,6)=P4` | 0 |
| `I4` | `M(6,5)=P6` | 0 |
| `I5` | `M(2,4)=P2` | 0 |
| `I6` | `M(3,4)` | 6 |

For the last entry, `P3 -> I6` has kernel `S1`.  Splicing it with the displayed
resolution of `S1` gives projective terms

```text
P3,P1,P2,P5,P6,P4,P5
```

and proves `pd I6=6` over every field.
Likewise, `P4 -> I2` has kernel `S3`, so the displayed resolution of `S3`
gives `pd I2=7`.  The other four injectives are the listed projectives.

The minimal injective coresolution of the regular right module has terms

| Degree | Injective term |
|---:|---|
| 0 | `I1 + 2 I3 + 2 I4 + I5` |
| 1 | `I4 + I6` |
| 2 | `I3 + I5` |
| 3 | `I2 + I5` |
| 4 | `I1 + I3` |
| 5 | `I1 + I3` |
| 6 | `I2 + I3` |
| 7 | `I2` |

The first two terms can be seen particularly transparently.  The four
projective-injectives are `P2,P3,P4,P6`.  Moreover, `P1=rad P6` and
`P5=rad P4`.  Thus the injective envelope of `A_A` is

```text
I^0 = P3 + 2 P4 + 2 P6 + P2,
```

which is projective, and its cokernel is `S6+S4`.  The next injective envelope
is therefore `I^1=I6+I4`.  Continuing the same uniserial envelope calculation
gives the table.

Hence `I^0` is projective, so `A` is 1-Gorenstein.  But `I^1` contains `I6`
with `pd I6=6>1`.  The Auslander condition already fails in degree one, and
`A` is not Auslander regular.

The first occurrence of `I_i` in the table also gives

```text
(grade S1,...,grade S6) = (0,3,0,0,0,1).
```

Thus

```text
(S2,S6,S1,S3,S4,S5)
```

is an admissible ordering in the paper's non-increasing-grade convention.

## Coxeter factorization

Let `W` be the matrix whose rows are the dimension vectors of the right
projectives.  Directly from the Kupisch series,

```text
W = [1 1 1 1 0 0]
    [0 1 1 1 1 0]
    [1 0 1 1 1 1]
    [1 1 1 1 1 1]
    [1 1 1 0 1 1]
    [1 1 1 1 0 1].
```

The paper defines `omega_ij=dim e_j A e_i`, so `omega=W^T` and its Coxeter
matrix is `C=-W W^{-T}`.  After simultaneously reordering rows and columns as
`(2,6,1,3,4,5)`, this is

```text
C = [0 0  0  0  0 -1]
    [0 0  0  0 -1  0]
    [0 1 -1  1 -1 -1]
    [0 0 -1  0  0  0]
    [0 0  0 -1  0  0]
    [1 0  1 -4  1  1].
```

The leftmost nonzero columns of the rows are `(6,5,2,3,4,1)`, all distinct.
More explicitly, let `P` be the permutation matrix with its row-`i` entry in
column `(6,5,2,3,4,1)_i`, and put

```text
U = [1 0  1 -4  1  1]
    [0 1 -1  1 -1 -1]
    [0 0 -1  0  0  0]
    [0 0  0 -1  0  0]
    [0 0  0  0 -1  0]
    [0 0  0  0  0 -1].
```

Then `U` is upper triangular and direct multiplication gives `C=P U`.
Therefore `C=U_1 P U_2` is a Bruhat factorization with `U_1=id` and `U_2=U`.

The algebra satisfies every hypothesis of the v1 question but is not Auslander
regular.  This gives a substantive negative answer to that formulation over
every field.  It does not address v2 or the paper's separate bounded-poset
question: the witness is cyclic, not an incidence algebra.

## Computational verification

The exact verifier reconstructs the monomial presentation and checks the
simple resolutions, the indecomposable injectives and their projective
dimensions, every term of the regular injective coresolution, the Cartan
translation, and the factorization over `Q`, `GF(2)`, and `GF(5)`.  It returns

```text
dim A = 29,  gldim A = 7,
grades = (0,3,0,0,0,1),  pd injectives = (0,7,0,0,0,6),
one_gorenstein = true,  auslander_regular = false,
bruhat_left_factor_identity = true.
```

Evidence:

- [`computation summary`](../../../results/paper-conjecture-resolutions/kmt-bruhat-counterexample.md)
- [`verification program`](../../../experiments/paper-conjecture-resolutions/verify-kmt-bruhat-counterexample.py)
- local certificate:
  `data/paper-conjecture-resolutions/kmt-bruhat-counterexample.json`

## Canonical implications

- The first open question in arXiv:2501.09447v1 has a negative answer under
  that version's operative admissible-order convention.
- This does not address the strengthened `2`-Gorenstein acyclic question in
  arXiv:2501.09447v2, which remains open in the repository.
- The broader counterexample leaves the bounded-poset Coxeter converse open.
