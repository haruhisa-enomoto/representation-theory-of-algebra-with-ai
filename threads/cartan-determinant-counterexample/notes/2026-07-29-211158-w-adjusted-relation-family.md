# W-adjusted relation families close P1214 orbit 29

Date: 2026-07-29T21:11:58+09:00

Agent: codex, with independent theorem audit by `orbit29_soundness_audit`,
concrete audit by `orbit29_concrete_audit`, and implementation audits by
`orbit29_impl_audit` and `orbit29_edge_audit`

Status: proved/agent; the P1214 orbit-29 conclusion is
verified-computationally

## Outcome

A relation need not itself be arrow-annihilated uniformly in a filtered
family. It is enough that its arrow channels can be cancelled by a
tail-dependent element of

```text
W_x=e_i(RI_x+I_xR)e_j,
```

because this adjustment does not change its class as a minimal relation.
The resulting incidence condition is exact linear algebra. Over `GF(2)`, its
failure for every member of a small candidate set has an exact existential
dual encoding, so `UNSAT` proves a universal family closure.

The first application closes all `2^22` raw filtered tails of P1214
homogeneous orbit 29. Its `65,536` terminal-flat tails have relation-socle
rank distribution

```text
rank 1       49,152
rank 2       16,384
rank 0            0.
```

This replaces the live representative census that was progressing at about
one tail per 1.3 seconds.

## Exact relation-socle identity

Fix one endpoint block and one module side at a specialization `x`. Let

```text
S_x:E -> W_x
T_x:U -> e_i I_x e_j
L_x:e_i I_x e_j -> H_x
```

where:

- `S_x` spans `W_x`;
- the columns of `[S_x T_x]` span the selected endpoint relation block; and
- `L_x` is the direct sum of the appropriate arrow-annihilation channels,
  reduced modulo `I_x`.

Put

```text
B_x=L_x S_x,       A_x=L_x T_x,
K_D(x)={u in U:T_xu in W_x},
K_A(x)={u in U:A_xu in image(B_x)}.
```

Then `K_D(x) subseteq K_A(x)`, and the relation-socle kernel contributed by
`T_x` is exactly

```text
K_A(x)/K_D(x).
```

If `[S_x T_x]` spans the full endpoint relation block, its dimension is

```text
rank[S_x T_x]-rank S_x-rank[B_x A_x]+rank B_x.       (1)
```

Indeed, the quotient map induced by `L_x` on
`(W_x+image(T_x))/W_x` has domain dimension
`rank[S_x T_x]-rank S_x` and image dimension
`rank[B_x A_x]-rank B_x`. Its kernel is precisely the classes having an
arrow-annihilated representative.

The identity is characteristic-free and permits all four ranks to vary with
`x`.

## Small candidate cover

For a cheaper sufficient certificate, choose a finite set
`C subset U-{0}`. Suppose:

1. `T_xu` is not in `W_x` for every flat `x` and every `u in C`; and
2. for every flat `x`, some `u in C` satisfies
   `A_xu in image(B_x)`.

Then every flat specialization has a nonzero relation-socle block.

To see this, choose `mu` with `A_xu=B_xmu` and set

```text
rho=T_xu-S_xmu.
```

The class of `rho` modulo `W_x` is the nonzero class of `T_xu`, while

```text
L_xrho=A_xu-B_xmu=0.
```

Thus `rho` is an arrow-annihilated nonzero minimal-relation class. Claim 41
produces the corresponding simple second-syzygy summand. In rank two,
Claim 43 makes one such summand incompatible with finite global dimension;
a recurrence cycle is unnecessary.

The adjustment `mu` may depend on `x`. No polynomial or uniform choice of
adjusted representative is required.

## Exact binary dual encoding

Over `GF(2)`, for fixed `u`,

```text
A_xu notin image(B_x)
```

is equivalent to the existence of a dual vector `z_u` satisfying

```text
z_u B_x=0,       z_u A_xu=1.                         (2)
```

Therefore the bad-tail formula is

```text
flatness(x)
and
for every u in C:
    there exists an independent z_u satisfying (2).
```

All variables in this formula are existential. Its unsatisfiability says
exactly that every flat `x` has some `u in C` with
`A_xu in image(B_x)`. Each candidate must have its own dual variable:
reusing one dual can make a satisfiable collection of separate
nonmembership conditions falsely unsatisfiable.

This dual-separation lemma is characteristic-free. The present Boolean
polynomial and Z3 realization is specific to `GF(2)`.

## Completion boundary

The certificate is monotone under restricting the same flat parameter locus
by further equations and under adding more genuine generators of the already
defined `W_x`. It is not automatically monotone under a later enlargement
of `I_x` or `W_x`: such an enlargement may make a formerly minimal source
decomposable.

Consequently a production certificate must:

- include every completion variable through the asserted Loewy cutoff;
- construct the ideal through degree `L-1` and the full degree-`L` cutoff;
- construct all of `RI+IR` through degree `L`;
- keep endpoint blocks and module sides separate;
- retain every affine tail component of each defining relation;
- prove every tested source nonzero modulo the full specialized `W_x`;
- use the exact channel image of genuine `W` generators;
- keep different arrow channels in disjoint coordinates;
- encode all exact flatness equations; and
- treat only `UNSAT` as closure.

`SAT`, solver `unknown`, timeout, missing solver support, unsupported block
size, or symbolic-budget exhaustion has no mathematical force and must fall
through to the exact representative census.

Exact symbolic-column deduplication is safe because it preserves the
specialized span. Deduplication based on a single specialization or only a
homogeneous rank is not safe.

## P1214 orbit 29

The profile is

```text
D31-S046-(4,2)-P1214
Cartan matrix       ((6,5),(11,9))
arrow counts        (4,2)
radical layers      (4,2);(2,6);(5,2);(2,2);(2,1);(1,0).
```

Homogeneous orbit 29 has 22 filtered-tail coordinates. The exact ideal chart
has 3,669 templates and rank 1,577. Its flatness equations are

```text
x1=x5=x9=x10=x14=x15=0,
```

so there are `2^16=65,536` flat tails. The exact `RI+IR` chart has 13,162
templates, homogeneous rank 4,638, and the same residual equations; its rank
is therefore constant on the flat locus.

In the right endpoint `(1,1)` block, put

```text
r=(1,4,128),       s=(1,4,64).
```

The 80 constant and tail-coefficient projections of `RI+IR` to the
64-dimensional degree-four block span rank 59. Adjoining `r` or `s` raises
the rank to 60, and adjoining both raises it to 61. Hence `r`, `s`, and
`r+s` are uniformly nonzero modulo `W_x`.

There is a fixed element

```text
w=(1,6,2^40) in W_x
```

whose relevant right-channel residue is `q`. For fixed channel quotient
coordinates `p,q`,

```text
L_x(r)=x2 p+x0 q,
L_x(s)=x6 p+x4 q,
L_x(w)=q.
```

Thus one of the following is always a nonzero minimal-relation class with
zero right channels:

```text
x2=0:          r+x0w
x2=1,x6=0:     s+x4w
x2=x6=1:       r+s+(x0+x4)w.
```

These three cases are an elementary certificate particular to this orbit.
The generic implementation instead constructs the full channel incidence:
the 1,280 endpoint `W` rows give eight distinct nonzero symbolic columns in
an 11-dimensional channel quotient. Candidates `r`, `s`, and `r+s` make the
bad-tail query `UNSAT`.

The first successful candidate distribution is

```text
r            32,768
s            16,384
r+s          16,384.
```

Independent full-ideal reconstruction at tails `0,81,4,20,68,69` gives,
respectively, the witnesses

```text
r,s;       r+w;       s;       s+w;       r+s;       r+s+w
```

and relation-socle ranks `2,1,1,1,1,1`.

## Verification and implementation

Durable verifier:

```text
experiments/cartan-determinant-counterexample/
  verify_p1214_adjusted_relation_family.py
```

Run from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_p1214_adjusted_relation_family.py
```

It reconstructs the exact ideal and `RI+IR` charts, independently checks the
degree-four source-minimality ranks, exhausts all 65,536 flat tails from the
serialized symbolic columns, recovers the full rank distribution, and runs
the six concrete full-ideal checks.

The reusable screen is
`gf2_filtered_family_adjusted_relation_socle_certificate` in
`lib/cartan_rank_two/filtered_family.py`. It runs after the cheaper
single-relation family screen. Compact presentation validation reconstructs
the exact certificate rather than trusting serialized closure data.
Presentation schema `v17` invalidates all older affected records.

## Canonical implications

- Strengthen Claim 41 with the exact identity (1), the small-candidate family
  cover, and the binary dual encoding.
- Add the adjusted screen after a single-relation family miss; every
  operational or resource miss continues to exact tail enumeration.
- Record P1214 orbit 29 as closed, without claiming that the whole P1214
  profile is closed.
- Advance the presentation schema to `v17`.
