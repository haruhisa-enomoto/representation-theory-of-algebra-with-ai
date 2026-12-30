Date: 2026-07-20 17:41:18 JST
Agent: codex (with independent internal proof and computation audits)
Type: proof and certified computation
Strand: global signed forcing

# Faithful deletion congruences, linear-`A` congruence-uniformity, and the `D_4` forcing order

## Outcome and status

This package resolves the opposite-sign obstruction for every equioriented
type-`A` path algebra and supplies the first complete branch-type forcing
decode.

Let `A=k(1->2->...->n)`, let `P=M[1,n]` be its faithful interval,
and let `theta_{s,X}` be the canonical signed congruences of claim 50.

**Faithful deletion theorem.**  The relation on `PT(A)`

```text
(T,F) ~_P^+ (U,G)  iff  F=G and T\{P}=U\{P}
```

is exactly `theta_{+,P}`.  Dually, equality after deleting only `P`
from the second half is exactly `theta_{-,P}`.  In particular the two
faithful signs are distinct and incomparable, and each of these two
congruences forces no other signed label.

**Linear-`A` theorem.**  For every `n` and every field, all
`n(n+1)` signed congruences of `PT(kA_n)` are distinct and
`PT(kA_n)` is congruence-uniform.  The exact signed forcing order is
still open; congruence-uniformity no longer depends on proving the proposed
shoulder presentation.

These statements are `proved/agent`, conditional on the existing
`proved/agent` claims 1, 39, 47--48, 50, 52--53.  No unverified
literature leg is used.

**Hereditary `D_4` theorem in finite scope.**  Over `GF(2)`, for
each of the four orientation classes, all 24 signed congruences are distinct,
no `theta_{+,X}` and `theta_{-,X}` are comparable, and every
strict forcing relation increases composition length.  The full forcing
orders are `verified-computationally` over every element and cover of the
four retained complete censuses.  The hub-source annihilator calculation
below is `proved/agent` over an arbitrary field.

## 1. The faithful toggle lemma

All modules are finite-dimensional right modules.  Write `M[i,j]` for
the interval with support `[i,j]`.  Every indecomposable has simple top
and `P=M[1,n]` is the unique indecomposable of composition length `n`.

If every indecomposable target `X` has simple top, an epimorphism
`oplus_i X_i -> X` has an epimorphic component: otherwise every component
image lies in `rad X`.  It follows that joins in `L_Q(A)` are additive
unions.  It also follows that deleting `P` from a quotient-closed class
which contains it leaves a quotient-closed class.

Suppose `T_1=T_0 union {P}` on indecomposables and both classes lie in
`L_Q(A)`.  Every proper quotient of `P` then belongs to `T_0`.
For any indecomposable `X != P` and any map `P -> X`, its image is
a proper quotient of `P`.  Its inclusion into `X` already contributes
to the `T_0`-trace, so

```text
t_{T_0}(X)=t_{T_1}(X)  for every indecomposable X != P.       (1.1)
```

The same holds on every indecomposable summand of every quotient of such an
`X`, since all have length less than `n`.

Now let `H in L_S(A)` contain `P`.  At every `X != P` the two
trace/reject criteria of claim 1 agree by (1.1).  At `X=P`, one has
`r_H(P)=0`; moreover each `t_{T_i}(P)` is a submodule of `P`,
hence lies in `H` and has zero `H`-reject.  Claim 1 therefore gives
the toggle equivalence

```text
(T_0,H) is pretorsion  iff  (T_1,H) is pretorsion.             (1.2)
```

There is also a necessary containment.  The module `P` is
`T_0`-critical: it is absent from `T_0` and all its proper
quotients belong to `T_0`.  The sound critical-forcing consequence of
claim 48 says

```text
(T_0,H) pretorsion  implies  P in H.                           (1.3)
```

Only the proved critical rule is used here, not the open weakened-fixpoint
variant of claim 48.

## 2. The deletion relation is a lattice congruence

Every nontrivial class of `~_P^+` consists of

```text
x_0=(T_0,F) < x_1=(T_0 union {P},F).
```

By (1.3), `P in F`.

For `z=(U,G)`, use the complete-lattice formulas of claim 39.  In the
meet, the seed for the second half is `K=F join G`, which contains `P`.
If `P notin U`, the two first-coordinate intersections agree.  If
`P in U`, they form another `P`-toggle.  For every second half
containing `K`, (1.2) identifies the two candidate partner sets, so their
constrained minima agree.  Hence `x_0 meet z ~_P^+ x_1 meet z`.

For the join, put `H=F intersect G`.  Since `L_Q`-joins are unions,
the two first-half seeds either agree or are `V_0` and
`V_1=V_0 union {P}`, with every proper quotient of `P` already in
`V_0`.

- If `P notin H`, every `H`-partner containing `V_0` must
  already contain `P`: otherwise `P` is critical for that first half
  and (1.3) contradicts `P notin H`.  Thus the two constrained candidate
  sets, and their minima, coincide.
- If `P in H`, (1.2) pairs every candidate omitting `P` with the
  candidate obtained by adjoining it.  Deleting `P` from a candidate
  containing it remains quotient-closed.  Consequently the two constrained
  minima differ by exactly `P`.

Thus `x_0 join z ~_P^+ x_1 join z`, and `~_P^+` is a lattice
congruence.

It collapses the canonical prime `p_{+,P}`, so
`theta_{+,P} <= ~_P^+`.  Conversely, every nontrivial deletion class
is itself a fixed-second-half cover whose middle gains only `P`.  By the
canonical selection theorem in claim 50, its principal congruence is
`theta_{+,P}`.  Hence

```text
theta_{+,P} = ~_P^+.                                           (2.1)
```

The endpoints of `p_{-,P}` have different second halves, so (2.1) does
not collapse that prime.  This proves
`theta_{+,P} != theta_{-,P}`.  Duality gives the second-half deletion
formula for `theta_{-,P}` and also proves that the two faithful labels
are incomparable and each forces only itself.

## 3. Full linear-`A` injectivity and congruence-uniformity

Distinct intervals of `kA_n` have distinct annihilators.  Claim 53
therefore separates all signed labels carried by different intervals.  If
the signs of `M[a,b]` were equal, the faithful-quotient reduction proved in
the 2026-07-13 01:40 note would carry the equality to the faithful interval of
`A/ann M[a,b] ~= kA_{b-a+1}`, contradicting (2.1).  Thus all
`n(n+1)` signed labels are distinct.  Claim 50 then gives

```text
#JICon(PT(kA_n)) = n(n+1).                                     (3.1)
```

For completeness, the number of join-irreducible lattice elements has the
same value.  Submodules of `M[a,b]` are the intervals `M[c,b]`
with `a<=c<=b`.  Hence a submodule-closed class makes an independent
cutoff choice for each right endpoint and

```text
L_S(kA_n) ~= product_{b=1}^n C_{b+1}.
```

This distributive lattice has
`#CMI(L_S)=sum_{b=1}^n b=n(n+1)/2=#ind A`.  Claim 47 yields

```text
#JI(PT(kA_n)) = #ind A + #CMI(L_S) = n(n+1).                   (3.2)
```

All interval modules have simple top and simple socle, so the two proved
directions of claim 52 make `PT(kA_n)` finite semidistributive.  Its
canonical `kappa` correspondence gives `#MI=#JI`.  In any finite
lattice, the natural maps from join-irreducible elements and from
meet-irreducible elements onto `JICon` are surjective.  Equations
(3.1)--(3.2) make both maps bijective, which is precisely
congruence-uniformity.

## 4. The hub-source `D_4` annihilator residue

Take the quiver `4->i` for `i=1,2,3`.  For
`J subseteq {1,2,3}`, let `X_J` have a one-dimensional hub and
one-dimensional selected arms, with identity selected arrow maps.  Thus
`X_empty=S_4` and `X_{123}=P_4` has root `(1,1,1,1)`.  The
remaining nonsimple-root indecomposable `H` has root `(1,1,1,2)`,
hub `k^2`, and the three maps

```text
(x,y) |-> x,   (x,y) |-> y,   (x,y) |-> x+y.
```

In the path basis `e_1,e_2,e_3,e_4,a_1,a_2,a_3`,

```text
ann(X_J) = span{e_i,a_i : i notin J},
ann(H)   = 0.
```

The arm-simple annihilators are also visibly distinct.  Consequently the
only equal-annihilator pair of distinct indecomposables is

```text
ann(P_4)=ann(H)=0.                                             (4.1)
```

This calculation is field-independent.  It isolates exactly the branch
collision that annihilator functoriality cannot decide.

## 5. Exact signed-forcing computation for `D_4`

The computation uses the retained complete `GF(2)` QPA censuses.  It
reconstructs every PT meet and join from the constrained partner formulas.
Covers are exactly the rank-one middle changes in the fixed-half partner
lattices.

The forcing decoder is exact for the following reason.  In any finite
lattice whose cover congruence depends only on its label, collapsing a cover
`x<y` and translating by meet or join with `z` collapses the whole
image interval between `x op z` and `y op z`.  Therefore it collapses
every label on a saturated chain in that interval.  Scan this consequence
for every cover and every `z`, and take transitive closure on labels.
Conversely, the equivalence relation generated by the reachable labeled
edges is compatible with meet and join: translating any generating edge
connects its image endpoints along one of the scanned saturated chains.
Thus this label closure is exactly principal-congruence forcing, not an
upper or lower approximation.

The complete results are:

| arrows into hub | `#PT` | PT covers `+/-` | strict forcing relations | `#Con PT` | signed collisions |
|---:|---:|---:|---:|---:|---:|
| 0 | 6305 | 16452 / 15872 | 103 | 5792 | 0 |
| 1 | 5353 | 12964 / 12764 | 109 | 4632 | 0 |
| 2 | 5353 | 12764 / 12964 | 109 | 4632 | 0 |
| 3 | 6305 | 15872 / 16452 | 103 | 5792 | 0 |

In all four orientations:

- the 24 signed labels give 24 distinct congruences;
- `theta_{+,X}` and `theta_{-,X}` are incomparable for every
  indecomposable `X`;
- every strict forcing relation goes from a shorter module to a longer one.

For the hub-source orientation, the four congruences in the unresolved
faithful group (4.1) have the following quotient class counts:

| congruence | quotient classes |
|---|---:|
| `theta_{+,P_4}` | 5473 |
| `theta_{-,P_4}` | 6049 |
| `theta_{+,H}` | 5793 |
| `theta_{-,H}` | 5297 |

The four different counts certify separation inside the equal-annihilator
group.  The machine-readable artifact contains every forcing downset,
transitive-reduction cover, and principal quotient class count:

- `experiments/pretorsion-partner/pretorsion_signed_forcing_probe.py`;
- `data/pretorsion-partner/pretorsion_signed_forcing_d4.json`;
- `results/pretorsion-partner/pretorsion_signed_forcing_d4.md`.

The exact regeneration command is

```text
bash tools/uv-run python experiments/pretorsion-partner/pretorsion_signed_forcing_probe.py
```

Internal checks reproduce the stored `A_2` and equioriented `A_3`
forcing tables and verify opposite-algebra duality for both `D_4`
orientation pairs.  Two independent element-level principal-congruence
closures agreed with every 24-label forcing downset and with the four
faithful quotient counts.

## Canonical implications

1. Admit the faithful deletion formula, full equioriented-`A_n` signed
   injectivity, and congruence-uniformity as a new proved/agent claim.
2. Upgrade claim 51: its opposite-sign and congruence-uniformity questions
   are resolved for every equioriented `A_n`; only the exact shoulder
   presentation remains open in the linear strand.
3. Admit the four-orientation `D_4` forcing decode as a
   verified-computationally claim and record the elementary hub-source
   annihilator classification.
4. Narrow the global obstruction to equal-annihilator collisions outside
   the now-resolved linear and hereditary-`D_4` scopes.
