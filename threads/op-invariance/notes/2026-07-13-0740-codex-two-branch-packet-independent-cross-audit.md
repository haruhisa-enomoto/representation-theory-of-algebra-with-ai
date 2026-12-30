Date: 2026-07-13 07:40 JST
Agent: codex
Type: proof

# Independent cross-audit of the reciprocal and alternating two-fan identities

## 0. Verdict

I independently checked the proofs and scopes of the two-branch notes

```text
2026-07-13-0732-codex-reciprocal-double-fan-packet-identity.md,
2026-07-13-0735-codex-two-branch-transfer-packets.md,
2026-07-13-0736-codex-two-branch-euler-flux-and-moment-closure.md.
```

The conclusions are sound.

1. The reciprocal branch-as-arm theorem in the 07:32 note is independently
   rederived by the connector matrices in the 07:36 note.  The clean tensor
   theorem in the 07:35 note is its `C=empty` specialization.
2. The shared-arm and reciprocal-incidence classification lemmas in the
   07:35 note follow directly from exact translation incidence and injectivity
   of `tau`.
3. The alternating/parallel double-fan theorem in the 07:35 note is
   independently rederived by the moment calculation in the 07:36 note.
   The two calculations use different strata and different closed forms.
4. The three-rail member is exactly the recorded hereditary `D_4` AR quiver.
   Its clauses were separately compared with every one of the `4096` deleted
   sets, and its profile and product factorization agree.

These are two proved packet families, not a theorem for every two-branch TQ.
In particular, the interface selection matrix is not generally transposed by
reversal; only its total divergence vanishes.

## 1. Audit of the reciprocal packet

Use the 07:36 notation.  Let

```text
A=r^u-1,          B=r^v-1,          C=r^c-1,
r=1+t,            H=1+t+t^2.                              (1.1)
```

I reconstructed the four Q and four S matrix entries directly from the Horn
clauses.  Subtraction gives

```text
M_Q-M_S^T=(B-A)t r [ 1  -r
                      t   0 ].                             (1.2)
```

No full-set or realizability hypothesis is used in this subtraction.  The
all-one contraction is

```text
1^T(M_Q-M_S^T)1=(B-A)tr(1-r+t)=0.                         (1.3)
```

The resulting common polynomial is

```text
F=r { H[1+r(A+B)]
       +r^3[C+AB+AC+BC+ABC] }.                            (1.4)
```

This is exactly formula `(2.5)` of the 07:32 note.  Indeed its terms are,
respectively,

```text
H,                          neither exclusive group active;
rH(A+B),                    exactly one exclusive group active;
r^3 AB,                     both exclusive groups active;
r^3 C(1+A)(1+B),            a common PI arm active.        (1.5)
```

Thus the two enumerations agree before specializing the arm weights.  For
`C=0`, `(1.4)` simplifies to

```text
F=r[r^3(1+A)(1+B)-tr((1+A)+(1+B))-t^3],                  (1.6)
```

which is Theorem RA of the 07:35 note after writing
`1+A=r^u`, `1+B=r^v`.

The exact five- and six-vertex controls also match.  In deleted grading they
are

```text
(u,v,c)=(0,0,1):    [1,3,6,7,4,1],
(u,v,c)=(0,1,1):    [1,4,10,15,13,6,1].                  (1.7)
```

On the second control `(1.2)` is nonzero, so any claim of literal connector
transposition is refuted while the aggregate theorem remains valid.

## 2. Audit of the interaction classification

Let the only branching nonprojective meshes end at `b_1,b_2`, with
`a_j=tau(b_j)`.

If an arm `y` belongs to both predecessor sets, exact incidence supplies

```text
a_1->y, a_2->y, y->b_1, y->b_2.                          (2.1)
```

The vertices `a_1,a_2` are distinct by injectivity of `tau`.  If `y` were
nonprojective, its mesh would have at least these two predecessors, giving a
third branching mesh.  If `y` were noninjective, the reverse mesh at
`tau^(-1)y` would have the two predecessors `b_1,b_2`, again giving a third
branch.  Hence a shared arm is PI.

If `b_1->b_2`, exact incidence at `b_2` gives `a_2->b_1`, and exact incidence
at `b_1` then gives `a_1->a_2`.  Thus the reciprocal rail

```text
a_1->a_2->b_1->b_2                                           (2.2)
```

is forced.  A further shared arm `y` would give the transitive triangle

```text
a_2->y->b_1,          a_2->b_1.                           (2.3)
```

Therefore the stated CBHR exclusion of a shared arm is correct.  These are
local classification lemmas only; they do not assert that the reciprocal and
alternating packets exhaust every way two branches can communicate through
longer singleton strings.

## 3. Audit of the alternating double fan

Use the 07:35 notation

```text
p_j->a->u_j->m->v_j->z,          1<=j<=h.                 (3.1)
```

For selected index sets `U,V`, put

```text
k=|U|,          ell=|V|,          q=|U cap V|.             (3.2)
```

I recomputed the positive-part ladders.  On Q the last branch has successive
central layers

```text
sum_(j in V) v_j,
(ell-1)m,
sum_(j in U)(ell-1-1_(j in V))u_j,
((k-1)(ell-1)-q)a.                                        (3.3)
```

This gives exactly the clauses `(4.4)` in the 07:35 note and `(2.5)` in the
07:36 note.  In particular, once the ordinary boundary cases are removed,
the unique new failure is

```text
(k,ell,q)=(3,2,2).                                        (3.4)
```

For each three-element `U` there are three such two-element `V`, so its
aggregate coefficient is

```text
3 binom(h,3).                                              (3.5)
```

On S, the reverse ladders give

```text
m selected       => V nonempty,
u_j selected     => m selected and V-{j} nonempty,
a selected       => |U|>=3 or [|U|=2 and V not subset U],
p_j selected     => a selected and the same condition for U-{j}.          (3.6)
```

These are exactly the clauses used in both notes.

The two aggregate derivations are independent.  The 07:35 proof first fixes
`|U|` on Q and `|V|` on S; the 07:36 proof isolates `(3.4)` and then separates
the reverse `|U|=2,3,>=4` moments.  Reconstructing their displayed sums and
treating

```text
d=h,                    A=r^h                             (3.7)
```

formally, direct collection gives

```text
F_Q-F_S=(r-1-t) H_d(t,r,A),                               (3.8)
```

for a Laurent polynomial `H_d`.  More strongly, after replacing `r` by
`1+t`, the difference vanishes identically while `d,A` are still treated as
independent symbols.  Thus no numerical interpolation in `h` is hidden in
the proof.  The apparent negative powers at `h=1,2` cancel in the displayed
boundary strata.

This establishes the alternating double-fan theorem for every `h`.  Full-set
coverage is a separate condition: the last coefficient in `(3.3)` at the
full set is

```text
(h-1)^2-h,                                                 (3.9)
```

so both full Q and full S coverage begin exactly at `h=3`.

## 4. D4 and the flux hierarchy

For `h=3`, the recorded labels are

```text
a=0,       m=8,       z=4,
p=(1,2,3), u=(9,10,11), v=(5,6,7).                        (4.1)
```

They match every arrow and translation in `(3.1)`.  Both formulas give

```text
F_Q=F_S=r^3(1+t^2)^2[6]_t=[2]_t[4]_t^2[6]_t,             (4.2)
```

with coefficient list

```text
[1,4,9,16,23,28,30,28,23,16,9,4,1].                     (4.3)
```

The independent `4096`-subset ladder check is consistent with every clause;
it is an audit, not proof input.

There is a useful structural warning.  In the total/flux basis, the defect
kernel

```text
J=[1 -r; t 0]                                             (4.4)
```

has zero total-to-total contraction, but two defects do not automatically
cancel:

```text
1^T J 1=0,                   1^T J^2 1=-2tr.              (4.5)
```

The third-moment correction `(3.4)` is the first nonlinear packet which
repairs this flux-flux product.  This explains, rather than merely observes,
the hierarchy

```text
one fan:       moments through order 2,
two fans:      a signed connector flux and order 3.        (4.6)
```

It does not prove that `k` fans require only order `k+1`, but that is now a
precise candidate for the next composition theorem.

## Proposed ledger changes

None without owner instruction.  The reciprocal and alternating packet
families are independently rederived at `proved/agent` level.  General
two-branch OP, all acyclic-TQ OP, and general algebra OP remain open.
