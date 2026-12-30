Date: 2026-07-14T14:09:06+09:00
Agent: codex
Type: computation
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry; occurrence-current conservation

# The ten-vertex affine-D5 first wall is excluded by a trace A/B dichotomy

## 1. Outcome and exact scope

Consider the strict `R=b+z` core after the proved Four-Term, R10, and
sectional-bypass reductions:

```text
tau(u)=y, tau(b)=a, tau(x)=u, tau(z)=x, tau(y)=q,

a->u, u->b,z,y, b,z->x, x->u,
y->a,x,q, q->u,

N^-(u)={a,x,q},       N^-(x)={b,z,y}.
```

The full induced section on `{y,x,q,a,b,z}` is the clean affine-D5 section
from `2026-07-14-133850-codex-rbz-affine-d5-wall-continuation.md`.  Its
three-replicate branch needs at least eleven vertices by
`2026-07-14-134229-codex-rbz-affine-d5-collision-and-n9-correction.md`.
I independently checked the local collision argument and the Four-Term/q
inputs used here.  Thus every ten-vertex completion lies in the first-wall
stratum `(W0)`, where at least one of `b,z` is injective.

This note proves, by an exact finite calculation with a symbolic front end,

```text
no connected unvalued ten-vertex A--D completion exists
in this W0 stratum.                                  (1.1)
```

Together with the permanent `n<=9` result, this advances the bounded strict
core exclusion to `n<=10`.  The status is `verified-computationally`, not a
general actual-AR nonrealizability theorem.

The paired artifacts are

```text
experiments/op-invariance/c5_rbz_affine_d5_n10.py
data/op-invariance/c5_rbz_affine_d5_n10.json
results/op-invariance/c5_rbz_affine_d5_n10.md.
```

## 2. Condition A is block-companion nilpotence

Let `D` be the unvalued adjacency matrix, with `D_(s,t)=1` for an arrow
`s->t`.  Put

```text
R_(tau(v),v)=1
```

for every nonprojective `v`, with all other entries zero.  The
Igusa--Todorov recurrence is the matrix recurrence

```text
Chi_0=I,       Chi_1=D,
Chi_(i+1)=Chi_i D-Chi_(i-1) R.                       (2.1)
```

Define the `2n` by `2n` block companion

```text
        [ D   I ]
M =     [       ].                                  (2.2)
        [-R   0 ]
```

Then

```text
[Chi_i,Chi_(i-1)] = [I,0] M^i.                       (2.3)
```

Condition A is equivalent to nilpotence of `M`.  Indeed, a consecutive zero
pair gives `[I,0]M^k=0`.  Since

```text
[0,I]=[I,0]M-D[I,0],
```

both block rows annihilate `M^k`, hence `M^k=0`.  Conversely a nilpotent
`2n` by `2n` matrix has nilpotence index at most `2n`, so (2.3) supplies a
zero pair within the A bound.

Direct block multiplication gives

```text
tr(M^2)=tr(D^2)-2tr(R),
tr(M^3)=tr(D^3)-3tr(RD).                             (2.4)
```

The actual-AR loop exclusion is imposed before (2.4).  Consequently

```text
tr(D^2)=2 * number of directed 2-cycles,
tr(R)=number of tau-fixed vertices,

tr(D^3)=3 * number of oriented directed 3-cycles,
tr(RD)=number of arrows v->tau(v).                   (2.5)
```

Thus every condition-A candidate must satisfy the two literal identities

```text
#(2-cycles)=#(tau-fixed vertices),
#(oriented 3-cycles)=#(descent arrows v->tau(v)).     (2.6)
```

These are low traces of A, not an approximation to the recurrence.

## 3. The trace bound before the arrow cube

There are four optional tau domains `{q,v,w,t}` and five unused possible
images `{b,z,v,w,t}`.  The W0 condition forbids simultaneous use of `b,z`.
Hence the number of initially selected partial injections is

```text
sum_k C(4,k) P(5,k) - #(images containing both b,z)
=501-156=345.                                        (3.1)
```

For each tau map, translation incidence is solved once by union-find on the
100 ordered arrow pairs.  Before any Boolean assignment, the run imposes:

- fullness of the affine-D5 section and strict five-core;
- the closed `u,x` meshes and exact `q` contact;
- the loop and `tau(r)->r` exclusions;
- the exact `z`-carrier status and labels;
- the corrected fact that a `b` carrier is not projective-injective.

This leaves 139 tau maps and 2,853,752 Boolean translation-orbit
assignments.  They are not enumerated broadly.

The forced base already has five oriented triangles,

```text
a->u->y->a,       x->u->y->x,       q->u->y->q,
u->b->x->u,       u->z->x->u,
```

and four descent arrows

```text
u->y,       x->u,       z->x,       y->q.             (3.2)
```

For each partial tau map the program counts the exact forced cycles and
descents after translation closure, and the maximum number of descent arrows
available in all remaining Boolean orbits.  Adding arrows can only create,
not destroy, directed cycles.  Therefore

```text
forced descents + all possible new descents < forced cycles             (3.3)
```

is a symbolic contradiction to the second identity in (2.6).

Bound (3.3) eliminates 113 of the 139 tau maps and 2,435,928 of the
2,853,752 assignments.  In particular it removes the single 21-variable
wall cube without visiting its `2^21` members.  Only

```text
26 labelled tau maps,       417,824 assignments       (3.4)
```

remain.  All 26 have **both** `b,z` injective.  Up to permutation of the
three new vertices they have exactly five tau shapes:

```text
tau(v)=w;
tau(q)=w, tau(v)=t;
tau(v)=v, tau(w)=t;
tau(v)=w, tau(w)=t;
tau(v)=w, tau(w)=t, tau(t)=v.                         (3.5)
```

Their label-orbit sizes are respectively `6,6,6,6,2`.

## 4. Exact pruning and the low B certificates

The remaining streamed calculation gives

| stage | survivors |
|---|---:|
| after trace bound | 417,824 |
| Four-Term equality clause, sharp `b,z` caps, role partition | 389,404 |
| first identity in (2.6) | 74,860 |
| second identity in (2.6) | 6,624 |
| connected | 6,390 |

Every connected survivor violates condition B by layer three:

```text
6,300:  Chi_2(j,i)=-1 for distinct i,j in {v,w,t};
   90:  Chi_3(i,i)=-1 for i in {v,w,t}.               (4.1)
```

Each of the six ordered pairs in the first line occurs 1,050 times; each
diagonal in the second occurs 30 times.  There is no survivor without one
of these certificates.

The mechanism of (4.1) is visible before enumeration.  In the first tau
shape, trace three forces the unique possible descent `v->w` and forbids a
new directed triangle.  A length-two return `w->r->v` would create exactly
such a triangle.  Therefore

```text
Chi_2(w,v)=(D^2-R)_(w,v)=0-1=-1.                     (4.2)
```

The second shape has the identical argument at `tau(v)=t`.  In the chain
shape `tau(v)=w,tau(w)=t`, translation incidence puts the two descents and
the return `t->v` in one orbit.  Trace three forces that orbit and permits no
additional triangle.  Since

```text
Chi_3=D^3-RD-DR,
```

the unique length-three cycle through `w` is subtracted once for each of
the two descents:

```text
Chi_3(w,w)=1-1-1=-1.                                 (4.3)
```

The fixed-point and three-cycle tau shapes have no assignment surviving the
Four-Term and two trace identities.  Equations (4.2)--(4.3) account for all
remaining shapes and explain the exact certificate table.

As an independent implementation cross-check, the standing A--D checker
tests all 6,390 connected candidates.  Because it tests A before B, it
reports

```text
fail A first: 6,210,       fail B first: 180,
accepted: 0.                                             (4.4)
```

There is no conflict with (4.1): a candidate may fail both A and low-layer
B, while the checker returns the first condition tested.

## 5. Reproduction, RAM, and limits

The permanent command is

```text
bash tools/uv-run python experiments/op-invariance/c5_rbz_affine_d5_n10.py --write
```

The audited no-write run used a 2 GiB virtual-memory cap, completed in about
12 seconds, and peaked at 43,112 KiB RSS.  A second direct run over all 26
labelled tau maps reproduced the counts independently of the five-type
symmetry weighting.

The conclusion is restricted to unvalued ten-vertex completions after the
stated actual-AR reductions.  It does not exclude valued completions, the
eleven-vertex three-replicate wall, or arbitrary larger realizations.  It is
not a proof of universal corank five or OP.

## Proposed ledger changes

- Strengthen bounded nonrealizability of the strict `R=b+z` core from
  `n<=9` to `n<=10` for connected unvalued A--D completions, citing the
  three paired artifacts and the exact counts above.
- Add the reusable block-companion trace identities (2.4)--(2.6) as the
  mechanism of the ten-vertex exclusion.
- Record that condition A itself forces both `b,z` to be injective at
  `n=10` and reduces the compatible tau maps to the five shapes (3.5).
- Keep valued completions and the eleven-vertex three-replicate wall open.
