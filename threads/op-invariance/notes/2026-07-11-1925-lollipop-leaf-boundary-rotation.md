Date: 2026-07-11 19:25 JST
Agent: codex
Type: proof

# A conditional leaf rotation on the lollipop boundary

## Outcome

Consider the split lollipop algebra over an arbitrary field

```text
A=k(1 -a-> 2, x:2->2)/(ax,x^3),       I=k x^2,
B=A/I.
```

Its two-sided radical socle is `k a direct-sum k x^2`.  The separated-socle
graph is the `A3` path

```text
1^+ -- 2^- -- 2^+,
```

and `I` is the leaf edge incident with `2^+`.  The active-rank refinement for
this edge is known to fail by `q^5 z(z-1)`; nevertheless there is an exact
non-objectwise boundary mutation.

Number the seven indecomposables as follows:

| index | module | `I`-active | `ka`-active |
|---:|---|:---:|:---:|
| 0 | `P_1`, dimension `(1,1)` | no | yes |
| 1 | `P_2`, dimension `(0,3)` | yes | no |
| 2 | `I_1=S_1`, dimension `(1,0)` | no | no |
| 3 | `I_2`, dimension `(1,3)` | yes | yes |
| 4 | `S_2`, dimension `(0,1)` | no | no |
| 5 | `P_2^B`, dimension `(0,2)` | no | no |
| 6 | `I_2^B`, dimension `(1,2)` | no | yes |

Define the four-cycle

```text
p=(P_1 I_2 P_2 I_1)=(0 3 1 2),                      (0.1)
```

fixing `4,5,6`.  If `C` is a quotient-closed class on which `I` acts
nontrivially, put

```text
mu(C)=C       if I_2 is not in C,
mu(C)=p(C)    if I_2 is in C.                         (0.2)
```

### Theorem

The map (0.2) is a cardinality-preserving bijection

```text
{C in L_Q(A):CI != 0}  ->  {D in L_S(A):DI != 0}.    (0.3)
```

Its inverse is the identity when `P_1` is absent and `p^(-1)` when `P_1`
is present.  It preserves not only the `kx^2` hit event but also the other
minimal-ideal event `ka`, hence restricts to a bijection of the all-bridges-hit
faithful cell.  It deliberately does **not** preserve the selected active set
or its cardinality.

The forward map is monotone for inclusion, but its inverse is not.  The two
boundary posets are nonisomorphic: the Q boundary has two minima, 19 strict
comparable pairs, and 9 covers; the S boundary has one minimum, 22 strict
comparable pairs, and 10 covers.  Thus this is a state-dependent active/old
migration, not an object permutation or closure-system isomorphism.

The paired verifier and exact certificate are

```text
experiments/op-invariance/leaf_boundary_rotation_probe.py
data/op-invariance/leaf_boundary_rotation_probe.json
results/op-invariance/leaf_boundary_rotation_probe.md
```

Run from the repository root with

```text
bash tools/uv-run python experiments/op-invariance/leaf_boundary_rotation_probe.py
```

The verifier starts from the exact minimal Horn rules below, enumerates both
closure systems, checks the forward and inverse formulas, verifies both ideal
hit events, and records the inclusion-poset invariants.  Those Horn rules are
also obtained end-to-end from QPA by the earlier paired
`bridge_boundary_fiber_probe.py`; here they are small enough to audit directly
from the seven displayed modules.

## 1. Exact Horn rules

Write only non-tautological implications.  A premise on the left forces the
module on the right.  The Fac rules are

```text
P_1 -> I_1,          I_2 -> I_1,          I_2^B -> I_1,
{P_1,P_2} -> I_2,    {P_2,I_2^B} -> I_2,

P_2 -> S_2,P_2^B,   I_2 -> S_2,P_2^B,
P_2^B -> S_2,       I_2^B -> S_2,

{P_1,P_2} -> I_2^B, {P_1,I_2} -> I_2^B,
{P_1,P_2^B} -> I_2^B.                                (1.1)
```

The arity-two rules use the sum of all Hom images, so they include genuine
generation by direct sums.  The Sub rules are

```text
I_2 -> P_1,P_2,S_2,P_2^B,I_2^B,
I_2^B -> P_1,S_2,P_2^B,
P_1 -> S_2,
P_2 -> S_2,P_2^B,
P_2^B -> S_2.                                           (1.2)
```

These follow directly from the uniserial `x`-strings and the arm map into
their socle.  For example, `P_2` and `I_2^B` jointly cover the two top
directions of `I_2`, giving the second arity-two rule in (1.1); neither source
alone generates it.  Dually, the joint kernels of maps from `I_2` vanish on
each of the five targets displayed in the first line of (1.2).

## 2. Hand proof of the rotation

The `I`-active modules are exactly `P_2` and `I_2`.

### Q sector with `I_2` absent

A boundary class must contain `P_2`.  Rules (1.1) force `S_2,P_2^B`.
To keep `I_2` absent, the rules

```text
{P_1,P_2}->I_2,       {P_2,I_2^B}->I_2
```

forbid `P_1` and `I_2^B`; `I_1` is free.  Hence the sector is

```text
{P_2,S_2,P_2^B} union E,       E subset {I_1}.        (2.1)
```

### Q sector with `I_2` present

Rules (1.1) force the core

```text
K_Q={I_1,I_2,S_2,P_2^B}.                              (2.2)
```

The optional variables are `P_1,P_2,I_2^B`.  The only residual condition is

```text
P_1 in C  =>  I_2^B in C,                             (2.3)
```

while `P_2` is free.  Thus this sector has six states.

### S sector with `P_1` absent

If `I_2` were present, (1.2) would force `P_1`; the same is true for
`I_2^B`.  A boundary state must therefore contain `P_2`, which forces
`S_2,P_2^B`; again `I_1` is free.  This is literally (2.1), so `mu` is the
identity here.

### S sector with `P_1` present

The boundary condition says that `P_2` or `I_2` is present, and either choice
forces `P_2`.  Hence the core is

```text
K_S={P_1,P_2,S_2,P_2^B}.                              (2.4)
```

The optional variables are `I_1,I_2,I_2^B`, with `I_1` free and the sole
condition

```text
I_2 in D  =>  I_2^B in D.                             (2.5)
```

The cycle (0.1) sends `K_Q` to `K_S`, sends the free variable `P_2` to the
free variable `I_1`, and sends (2.3) to (2.5).  It therefore bijects the two
six-state sectors.  This proves (0.3), including the stated inverse.

Since each branch of (0.2) is a permutation, rank is preserved.  The common
boundary polynomial is

```text
q^3(1+q) + q^4(1+q)[3]_q
  =q^3[2]_q[4]_q.                                     (2.6)
```

If one instead groups by the exact active set, the two sides read

```text
H_Q=q^3[2]_q + q^4[3]_q + q^5[3]_q,
H_S=q^3[2]_q[3]_q + q^6[2]_q.                         (2.7)
```

Their equality is the endpoint migration

```text
1+q[3]_q=[3]_q+q^3=[4]_q,                             (2.8)
```

which explains why the active-count refinement fails while (0.3) holds.

### Preservation of both bridge hits

In the identity sector, `P_1,I_2,I_2^B` are all absent, so `ka` is not hit;
`P_2` hits `kx^2`.  In the rotated sector, `I_2` hits both ideals, while its
image contains `P_1` and `P_2`, which hit `ka` and `kx^2` respectively.
Thus both hit predicates, and their conjunction, are preserved.

The forward map is monotone.  This is immediate within each sector.  If a
state from (2.1) lies below a state in (2.2), the latter contains `P_2`
whenever the former contains the optional `I_1`; after rotation its image
therefore still contains every member of the smaller state.  The inverse is
not monotone: on the S side

```text
{P_2,S_2,P_2^B}
 subset {P_1,P_2,S_2,P_2^B,I_2^B},
```

but their inverse images are

```text
{P_2,S_2,P_2^B},
{I_1,I_2,S_2,P_2^B,I_2^B},
```

which are incomparable.

## 3. The functorial two-extension and the Nakayama square

For any square-zero ideal `I` and any module `X`, put

```text
R(X)=ann_X(I),            L(X)=X/XI.
```

Because `XI subset R(X)`, inclusion followed by projection gives a natural
four-term exact sequence of `B=A/I`-modules

```text
0 -> XI -> R(X) -> L(X) -> X/R(X) -> 0.               (3.1)
```

In the split rank-one case its ends are `S_j^r` and `S_i^r`, where `r` is
the bridge-action rank.  Thus every active module carries a functorial
Yoneda class in `Ext_B^2(S_i^r,S_j^r)`.  This retains exactly the two embedded
residual modules which the bridge-rank refinement discarded.

For the lollipop and `I=kx^2`, both active modules give the unique nonzero
class in

```text
Ext_B^2(S_2,S_2) isomorphic to k.                     (3.2)
```

For `X=P_2`, sequence (3.1) is

```text
0 -> S_2 -> P_2^B -x-> P_2^B -> S_2 -> 0.            (3.3)
```

This is the first two steps of the periodic minimal resolution over the
dual-numbers corner `e_2Be_2=k[x]/(x^2)`, hence represents a generator.

For `X=I_2`, one has

```text
R(I_2)=I_2^B,       L(I_2)=I_1^B direct-sum P_2^B,
```

and (3.1) is

```text
0 -> S_2 -> I_2^B -> I_1^B direct-sum P_2^B -> S_2 -> 0. (3.4)
```

The preimage in `I_2^B` of the `S_2` summand of the middle kernel is
`P_2^B`; its extension is the nonsplit loop extension.  Splicing with the
projective-cover extension on the right therefore gives the same generator
as (3.3).  Equations (3.3)--(3.4) are two Schanuel-equivalent middle
presentations of the relation `x^2=0` created in `B` by killing `I`.

The cycle `p` is consequently not an arbitrary permutation of four unnamed
modules: its vertices are exactly the two indecomposable projectives and the
two indecomposable injectives of `A`, with Nakayama equivalences

```text
nu(P_1)=I_1,             nu(P_2)=I_2.
```

It is a cyclic orientation of this Nakayama square.  If `nu` is extended as
the involution exchanging each displayed projective/injective pair, then

```text
p^2=(P_1 P_2)(I_1 I_2),       nu p nu=p^(-1).         (3.5)
```

The two-extension explains why the active projective and injective require
their old projective/injective partners in the mutation.  It does **not**
yet construct a functor whose object map is `p`: `p` is neither `nu` nor an
ordinary AR translate, and the trigger in (0.2) is state-dependent.  This is
the precise conceptual status, rather than a claim of an unwritten hammock
reflection theorem.

Scheuer's canonical hammock decomposition is suggestive but does not supply
that missing theorem here: its checked scope is representation-directed
algebras and composition-factor hammocks, whereas the lollipop has an
oriented loop and the bridge functor is `im Hom(f,-)`.  Exact local source:
T. Scheuer, *The Canonical Decomposition of the Poset of a Hammock*,
J. London Math. Soc. 49 (1994), 232--243,
`references/derived/text/scheuer-canonical-decomposition-hammock.txt`,
lines 1--73 and 204--367.

## 4. What this does and does not generalize

The outward hereditary `A3` arm has another leaf boundary, but its exact
Horn partition is

```text
H_Q=q^2(1+q)^3+q^4(1+q)^2,
H_S=q^2(1+q)^2+q^3(1+q)^2+q^4(1+q)^2.                (4.1)
```

The load-bearing scalar identity is `[2]_q+q^2=[3]_q`, not the lollipop's
`[4]_q` migration.  Moreover its Q boundary has one minimum, 42 strict
comparable pairs and 20 covers, while its S boundary has two minima, 36
pairs and 18 covers.  Thus even two simply-laced leaf controls require
different state decompositions.

This is explained by (3.1).  In the hereditary arm quotient the relevant
`Ext_B^2` classes vanish; for the lollipop, (3.3) is nonzero.  The marked
separated-socle leaf records only endpoints and valuation, not the family of
two-extension presentations `(3.1)` or the embedded `R/L` residuals.  Leaf
incidence alone therefore cannot specify a universal scalar recurrence or
an order isomorphism.

The positive result is more precise: the hard lollipop admits a conditional
rotation which changes active multiplicity, is monotone in only one
direction, and preserves every minimal-ideal hit event.  A global leaf proof
would need analogous rotations together with a confluence or braid theorem
when several leaf hammocks overlap.  No such theorem is claimed here.

## Proposed ledger changes

- Record the lollipop `kx^2` conditional leaf rotation (0.1)--(0.3) as
  `proved/agent`, with its explicit inverse and preservation of both minimal
  ideal hit events.  It is a class-specific prototype, not OP progress by
  itself.
- Record the natural two-extension (3.1) as `proved/agent`, and for this
  lollipop the two generator presentations (3.3)--(3.4).
- Add the precise leaf-route obstruction: boundary posets are already
  nonisomorphic for outward `A3` and the lollipop, while the marked leaf graph
  omits the functorial `Ext^2`/`R,L` data.  Any general rotation must be
  state-dependent and satisfy an additional overlap-confluence theorem.
