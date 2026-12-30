# Two-sided contraction bounds for universal cubic layers

Date: 2026-07-28T01:50:22+09:00

Agent: codex, with independent proof audit by `cubic_bound_proof_audit`,
finite-field stress testing by `next_rank2_theory`, and profile census audit
by `cubic_bound_census`

Status: proved/agent; verified-computationally for the stated finite tests and
benchmark

## The linear-algebra theorem

Let `X,Y` be finite-dimensional vector spaces over an arbitrary field. Put
`p=dim X`, and let

```text
A subset X tensor Y,        dim A=a>0,
C subset Y tensor X,        dim C=b>0,
B=tau(C) subset X tensor Y,
```

where `tau(y tensor x)=x tensor y`. Assume `A intersect B=0`, and define

```text
U_X=(A tensor X) intersect (X tensor C),
U_Y=(C tensor Y) intersect (Y tensor A).
```

For `epsilon` equal to zero or one and positive integers `n,m`, define

```text
F_p^epsilon(1,m)
  = min(p-1,m-epsilon),

F_p^epsilon(n,m)
  = min(
      n p,
      max{
        min(p,n-1) m,
        n min(m-epsilon,max(p-n,0))
      }
    )                                      for n>=2,

G_p^epsilon(a,b)
  = min(F_p^epsilon(a,b),F_p^epsilon(b,a)).
```

Then

```text
dim U_X <= G_p^0(a,b).
```

If `U_Y` is nonzero, the stronger estimate holds:

```text
dim U_X <= G_p^1(a,b).                     (1)
```

Reversing the roles of `X` and `Y` gives the corresponding bounds for
`U_Y`.

## Proof

For `phi in X*`, let

```text
c_phi:A -> Y,       c_phi(a)=(phi tensor 1)(a).
```

On `A tensor X`, define

```text
D_phi(a tensor z)=z tensor c_phi(a).
```

If `u in U_X`, its expression in `X tensor C` shows that
`D_phi(u) in B`. The contraction space

```text
L={c_phi:phi in X*} subset Hom(A,Y)
```

has zero common kernel.

### A contraction of rank at least two

Suppose first that `L` contains a map of rank at least two. Start with such a
map and add contractions greedily until their kernels have zero
intersection. The initial common kernel has dimension at most `a-2`, and
each added map strictly lowers its dimension. Thus at most `a-1`
contractions are needed.

Every newly added contraction is linearly independent of the preceding
ones: a linear combination of them vanishes on their common kernel and
cannot lower it. The family therefore has at most `p=dim X*` members. We
obtain a jointly injective family of size

```text
t<=min(p,a-1).
```

The joint map

```text
U_X -> B^t,       u |-> (D_phi(u))_phi
```

is injective. Hence this branch gives

```text
dim U_X<=min(p,a-1)b.                       (2)
```

### Every contraction has rank at most one

An elementary rank-one matrix-space dichotomy says that a linear subspace
of `Hom(A,Y)` consisting of maps of rank at most one has either a common
image line or a common kernel hyperplane. Indeed, relative to one nonzero
rank-one map, every other map must share its image or its kernel; the
presence of one map of each type would make their sum have rank two. This
argument is valid over every field, including characteristic two.

For `a>=2`, the common-kernel alternative contradicts the zero common
kernel of `L`. Thus all contractions have image in a line `ell subset Y`,
and

```text
A=V tensor ell
```

for an `a`-plane `V subset X`. Write

```text
C intersect (ell tensor X)=ell tensor R.
```

Direct intersection in `X tensor Y tensor X` gives

```text
U_X=V tensor ell tensor R.
```

Moreover,

```text
A intersect B=(V intersect R) tensor ell=0.
```

Therefore

```text
dim R<=min(b,p-a),
dim U_X<=a min(b,max(p-a,0)).               (3)
```

If `dim R=b`, then `C=ell tensor R`, and

```text
U_Y
 = (ell tensor R tensor Y) intersect (Y tensor V tensor ell)
 = ell tensor (R intersect V) tensor ell
 = 0.
```

Consequently `U_Y!=0` improves (3) by replacing `b` with `b-1`.

Taking the maximum of the mutually exclusive bounds (2) and (3), and also
the ambient cap `dim(A tensor X)=ap`, gives `F_p^0(a,b)`, or
`F_p^1(a,b)` when `U_Y!=0`.

### The case `a=1`

Write `A=k a_0` and `U_X=k a_0 tensor R` for a subspace `R subset X`.
Let `S subset Y` and `V subset X` be the two Schmidt supports of `a_0`;
they have the same positive dimension. Contraction shows

```text
S tensor R subset C.
```

Hence `dim R<=b`. Transversality implies `V` is not contained in `R`, so
`dim R<=p-1`. This proves

```text
dim U_X<=min(p-1,b).
```

If equality `dim R=b` holds, then `S` is a line and `C=S tensor R`.
Transversality gives `V intersect R=0`, so again `U_Y=0`. Thus
`U_Y!=0` replaces `b` by `b-1`.

### Reversal

Reverse the three tensor factors. This identifies `U_X` with the same
construction for `(B,tau(A))`, exchanges `a` and `b`, and preserves whether
`U_Y` is nonzero. Applying the preceding argument a second time and taking
the smaller estimate proves (1).

## Rank-two consequence

For a loopless rank-two algebra, take `X` to be the quotient-dual arrow
space leaving a source `s`, `Y` the reverse-arrow space,
`A=H_2^s`, and `C=H_2^(1-s)`. Claim 46 supplies

```text
A intersect tau(C)=0
```

under finite global dimension. The actual cubic layer `H_3^s` lies in
`U_X`.

For a determinant-minus-one finite-global-dimension algebra, both cubic
layers are nonzero. Otherwise Claim 14 gives

```text
dim H_4^s <= dim H_3^0 dim H_3^1=0
```

at both sources, contradicting Claim 10's `J^4!=0`. Thus `U_Y` is nonzero
and the strengthened estimate applies at both sources:

```text
h_3(s)
 <= G_(q_s)^1(h_2(s),h_2(1-s)).             (4)
```

Here `q_s=h_1(s)` is the outgoing-arrow dimension. In particular:

- `h_2=(1,1)` is impossible;
- `h_2=(1,2)` or `(2,1)` forces `h_3=(1,1)`; and
- `h_2=(2,2)` forces both cubic dimensions to lie between one and two.

The former Claim-47 estimate is the special `a=2`, `dim Y=2`,
unconditional branch of this theorem.

## Frontier and runner effect

The theorem removes `D24-S004-(2,2)-P13` from the arbitrary-field
dimension-24 bound-five frontier: its quadratic dimensions are `(1,3)`,
its cubic dimensions are `(2,2)`, and (4) gives upper bounds `(1,1)`.
Exactly four D24 profiles remain.

Canonical reevaluation also found that the old three-profile D25 statement
was stale independently of the new strengthening. Existing Claim 47 already
excludes `S12/P2`, and Claim 46's unique-arrow theorem excludes `S14/P5`.
Thus only `S15/P79` remains in the arbitrary-field D25 bound-five frontier.

Production runs the inexpensive unique-arrow theorem before the generalized
cubic bound, avoiding overlap in the reported stage counts. On the complete
D27/G9 Profile/Route-1 fixture, the former special-case control and the
general theorem give:

| Quantity | Former special case | General theorem |
|---|---:|---:|
| cubic-stage closures | 31 | 65 |
| Route-1 survivors | 91 | 82 |
| prescreen calls | 4,000 | 3,430 |
| solver calls | 2,238 | 1,918 |
| exact infeasibility audits | 718 | 581 |
| profile-screen seconds | 64.881 | 55.667 |

The general theorem therefore adds 34 genuine early closures after the
quadratic and unique-arrow screens. Twenty-five previously closed later and
nine were former numerical survivors. It avoids 570 prescreens, 320 solver
calls, and 137 exact audits. Twenty-one of the 34 new closures use the
nonzero-opposite-cubic strengthening rather than the unconditional bound.

At D28/G5, three of the 23 former presentation entrants are now removed
before construction: `S010/P14`, `S011/P8`, and `S011/P9`. P452 and the
certified binary frontier through D28 are unchanged.

Old exact Claim-47 closure payloads remain reusable. Old parked artifacts are
requeued when the stronger theorem now closes their profile, and a cached
finite candidate contradicted by the theorem is rejected.

The benchmark manifest is
[`rank-two-generalized-quadratic-cubic-contraction.md`](../../../results/cartan-determinant-counterexample/rank-two-generalized-quadratic-cubic-contraction.md).

## Verification

The proof received an independent line-by-line audit, including the
rank-one matrix-space dichotomy, the `a=1` boundary, factor reversal, and the
use of opposite cubic nonvanishing.

The maintained test suite exhausts all `2,052` positive transverse binary
subspace pairs in tensor shapes `(1,2)`, `(1,3)`, `(2,2)`, and `(3,1)`.
An independent non-load-bearing stress implementation checked `14,486,390`
disjoint subspace pairs exhaustively: `GF(2)` shapes through tensor dimension
six and `GF(3)` and `GF(5)` shapes through tensor dimension four. It checked
another `120,000` seeded odd-field `(2,3)` and `(3,2)` pairs, for `14,606,390`
pairs in total. It found no violation and attained all four bounds frequently.

No QPA calculation is involved: this is a presentation-free arbitrary-field
linear-algebra theorem and a numerical-profile screen.

## Canonical implications

- Replace Claim 47 by the general two-sided contraction theorem.
- Reduce the arbitrary-field D24 bound-five frontier from five profiles to
  four.
- Correct the arbitrary-field D25 bound-five frontier to the sole profile
  `S15/P79`.
- Keep D27/G9 as the current Profile/Route-1 fixture; its optimized runtime
  remains representative.
- Mark the stronger-contraction direction complete and choose a new
  foreground theoretical target.
