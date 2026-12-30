Date: 2026-07-11
Agent: codex
Type: proof

# The outward D4 boundary is paired canonically by Weyl inversion

## 0. Outcome

Let

```text
A = k(0 -> 1, 0 -> 2, 0 -> 3)
```

and let `I_r` be the arrow ideal on arm `r in {1,2,3}`.  The earlier exact
calculation in `2026-07-11-1936-d4-leaf-rotation-overlap-obstruction.md`
proved that the Q and S `I_r`-boundary posets admit no rank-preserving
monotone bijection in either direction.  That does **not** mean that their
rank equality is an arbitrary matching.

In the exact Oppermann--Reiten--Thomas (ORT) coordinates there is a canonical
global map:

```text
Phi: Q_w -> S_(w^{-1}).                               (0.1)
```

Here both sides use the missing-set convention

```text
|Q_w| = |S_w| = 12 - ell(w).                         (0.2)
```

The map (0.1) preserves not only rank but the complete labelled three-bit
vector

```text
(hit I_1, hit I_2, hit I_3).                         (0.3)
```

Thus it simultaneously pairs every exact Boolean arm-hit pattern, including
the intersection in which all three arm ideals are hit.

The mechanism is Bruhat-theoretic.  For each arm there is a length-five
element `u_r` such that

```text
I_r is not hit by Q_w  iff  u_r <=_Bruhat w,
I_r is not hit by S_y  iff  u_r^{-1} <=_Bruhat y.     (0.4)
```

Inversion preserves Coxeter length and Bruhat order, so (0.1)--(0.3) follow.

This is class-specific guidance, not a proposed proof of OP for general
algebras.  It also does not resurrect monotone leaf rotations: `Phi` is
necessarily nonmonotone and is a global reversal of ORT coordinates, not a
composition of three local leaf operations.

## 1. Exact ORT conventions

Number the central simple reflection by `s_0` and the three commuting outer
reflections by `s_1,s_2,s_3`.  The outward right-module projective/AR orbits,
in the deterministic module numbering of the D4 Horn artifact, are

```text
P_1: 1 -> 9  -> 5,
P_2: 2 -> 10 -> 6,
P_3: 3 -> 11 -> 7,
P_0: 0 -> 8  -> 4,                                  (1.1)
```

where an arrow means `tau^{-1}`.  Choose the orientation-compatible ORT word

```text
c_Q = s_1 s_2 s_3 s_0.                              (1.2)
```

The outer letters commute, so their internal order is immaterial.  In type
`D4`, `w_0=-1`, `ell(w_0)=12`, and

```text
w_0 = c_Q^3.                                         (1.3)
```

The twelve positions of (1.3), with their corresponding modules, are

| position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| letter | 1 | 2 | 3 | 0 | 1 | 2 | 3 | 0 | 1 | 2 | 3 | 0 |
| module | 1 | 2 | 3 | 0 | 9 | 10 | 11 | 8 | 5 | 6 | 7 | 4 |

For `w in W(D4)`, let `sigma_Q(w)` be the positions of its leftmost reduced
subword in `c_Q^infinity`.  ORT removes the modules in those positions.  In
particular,

```text
Q_w = {all 12 indecomposables} minus sigma_Q(w),
|Q_w| = 12-ell(w).                                   (1.4)
```

This is exactly the convention in the ORT source
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`:
the projective/AR ordering and leftmost word are specified at lines 453--485,
and the bijection by deleting the corresponding modules at lines 488--500.

For the S side, dualize to the opposite star and use ORT there.  Take the
literal inverse word

```text
c_S = c_Q^{-1} = s_0 s_3 s_2 s_1.                   (1.5)
```

After dualizing back to `mod A`, the module slots in `c_S^3` are the literal
reverse of the final row of the table above:

```text
4,7,6,5 | 8,11,10,9 | 0,3,2,1.                     (1.6)
```

Define

```text
S_y = D(C_{A^op}(I_y)).                              (1.7)
```

Then `S_y` is submodule-closed and again satisfies

```text
|S_y|=12-ell(y).                                     (1.8)
```

The paired verifier below independently reconstructs all 192 Q states and all
192 S states from (1.2)--(1.8), and checks that they are exactly the stored
Horn closure families.

## 2. The arm-hit predicates inside W(D4)

The indecomposables active on the three arrow ideals are

```text
H_1={0,5,8,10,11},
H_2={0,6,8,9,11},
H_3={0,7,8,9,10}.                                   (2.1)
```

Equivalently, in positive-root coordinates an indecomposable is `I_r`-active
exactly when both its central coefficient and its arm-`r` coefficient are
nonzero.

Since `Q_w` is obtained by deleting its sorting positions, `I_r` is **not**
hit precisely when all five positions corresponding to `H_r` occur in
`sigma_Q(w)`.  These positions and their ordered products are

| arm `r` | active positions `B_r` in `c_Q^3` | `u_r` |
|---:|---|---|
| 1 | `{3,5,6,7,8}` | `s_0 s_2 s_3 s_0 s_1` |
| 2 | `{3,4,6,7,9}` | `s_0 s_1 s_3 s_0 s_2` |
| 3 | `{3,4,5,7,10}` | `s_0 s_1 s_2 s_0 s_3` |

Each displayed word is reduced of length five.

On the S side the active positions are

```text
B'_r = {11-p : p in B_r}.                            (2.2)
```

Reading their letters in the reversed word (1.5) gives exactly

```text
product(B'_r) = u_r^{-1}.                            (2.3)
```

Thus the literal arm-ideal predicate on Weyl elements is initially

```text
hit_r^Q(w)=1  iff  B_r is not a subset of sigma_Q(w),
hit_r^S(y)=1  iff  B'_r is not a subset of sigma_S(y).   (2.4)
```

The next section converts (2.4) to the intrinsic Bruhat formulation (0.4).

## 3. The no-hit loci are upper Bruhat intervals

### Proposition 3.1

For every arm `r`:

```text
{w : hit_r^Q(w)=0} = [u_r,w_0]_Bruhat,               (3.1)
{y : hit_r^S(y)=0} = [u_r^{-1},w_0]_Bruhat.          (3.2)
```

#### Proof

If `hit_r^Q(w)=0`, then all positions `B_r` occur in the leftmost reduced
word for `w`.  Their ordered letters form the reduced word `u_r`.  The
subword criterion for Bruhat order therefore gives

```text
u_r <=_Bruhat w.                                     (3.3)
```

This proves containment of the left side of (3.1) in the right side.

Now count both sets without using the desired pairing.  A category does not
hit `I_r` exactly when all its modules are annihilated by `I_r`; these are the
modules of

```text
A/I_r = k(A3 disjoint-union A1).
```

ORT for that disconnected hereditary algebra gives

```text
|{Q no-hit states}| = |W(A3) x W(A1)| = 24*2 = 48.   (3.4)
```

On the Weyl side, for `r=1` the element `w_0u_1` has the reduced word

```text
s_1 s_2 s_3 s_0 s_2 s_3 s_0.
```

The subword recurrence gives the lower-interval polynomial

```text
sum_{x <= w_0u_1} t^ell(x)
  = (1+t)^3(1+t^2)(1+t+t^2)
  = 1+4t+8t^2+11t^3+11t^4+8t^5+4t^6+t^7.           (3.5)
```

Left multiplication by `w_0` reverses Bruhat order, so (3.5) is the relative
rank polynomial of `[u_1,w_0]`.  In particular that interval also has 48
elements.  The other arms have the same calculation by D4 triality.  Hence
the containment in (3.3) is an equality, proving (3.1).

The identical argument in the reversed slots (1.5)--(2.3) proves (3.2).
QED.

The finite recurrence in (3.5), all three 48-element interval equalities, and
their exact rank distributions are rechecked directly in the paired
certificate; (3.4) is also independently visible in the no-hit Horn family.

## 4. Canonical refined boundary bijection

### Theorem 4.1

The map

```text
Phi(Q_w)=S_(w^{-1})                                  (4.1)
```

is a cardinality-preserving bijection which preserves all three labelled
arm-hit predicates simultaneously.

#### Proof

Inversion is an automorphism of Bruhat order and

```text
ell(w^{-1})=ell(w),      w_0^{-1}=w_0.               (4.2)
```

Therefore Proposition 3.1 gives, for every `r`,

```text
hit_r^Q(w)=0
 iff u_r <= w
 iff u_r^{-1} <= w^{-1}
 iff hit_r^S(w^{-1})=0.                              (4.3)
```

Equation (4.2) and the grading (1.4),(1.8) prove preservation of cardinality;
(4.3) proves preservation of the entire vector (0.3).  QED.

This is substantially stronger than matching the single-arm boundary rank
polynomial.  It pairs every one of the eight exact hit patterns rank by rank.
For example, the no-arm-hit profile is

```text
[1,4,6,4,1]=(1+q)^4,
```

while the all-three-hit profile is

```text
[0,0,0,0,1,7,18,25,23,16,9,4,1].                  (4.4)
```

All eight profiles are recorded in the JSON certificate.

## 5. Direct subclosed coordinates: where `w w_0` belongs

There are two valid S parametrizations, and mixing their gradings creates a
false contradiction.

The missing-set coordinate used in Theorem 4.1 is (1.7), graded by
`12-ell(y)`.  ORT also gives the direct subclosed coordinate

```text
x -> C(Pi/I_x).                                      (5.1)
```

The preprojective-ideal duality in the ORT source, lines 1524--1529, and its
subclosed theorem, lines 2585--2600, give

```text
C(Pi/I_x) = S_(w_0 x^{-1}).                         (5.2)
```

Putting `w_0x^{-1}=w^{-1}` in (5.2) gives

```text
x=w w_0,
Phi(Q_w)=C(Pi/I_(w w_0)).                           (5.3)
```

In D4, `w_0=-1` is central, so `w w_0=w_0w`.  The direct category in (5.1)
has size `ell(x)`.  Since

```text
ell(w w_0)=12-ell(w),                               (5.4)
```

(5.3) has the correct rank.

By contrast, if both sides are in the missing-set grading (0.2), the map
`w -> w w_0` reverses rank.  In that convention the correct map is inversion,
not multiplication by `w_0`.

## 6. Why the other canonical guesses fail

1. **Identity.**  It preserves length but loses arm hits on 80 of the 192
   elements.  A minimal length-five witness is

   ```text
   w=u_3=s_0 s_1 s_2 s_0 s_3.
   ```

   Here

   ```text
   hit^Q(w)=(1,1,0),       hit^S(w)=(1,1,1).         (6.1)
   ```

2. **`w_0`-conjugation.**  Since `w_0=-1` is central, this is the identity
   and has the same obstruction (6.1).  Conjugated inversion
   `w_0w^{-1}w_0` is just the successful inversion map.

3. **Left or right multiplication by `w_0` in missing coordinates.**  This
   has the rank reversal (5.4).  It belongs only in the direct S coordinate
   (5.3).

4. **Simple-reflection conjugation.**  It is not globally length-preserving.
   For example, conjugating the central reflection by an adjacent arm sends
   the length-one element `s_0` to the length-three element
   `s_1s_0s_1`.  Exact enumeration finds 88 length failures for each simple
   conjugation.

5. **Cambrian projection.**  Type D4 has only 50 `c`-sortable elements, while
   the ORT family has 192 elements.  A `c`-sortable projection therefore
   discards information and cannot itself be a boundary bijection.  The
   successful map uses the leftmost `c`-sorting word of every Weyl element,
   not only the `c`-sortable subset.

6. **Triality.**  A diagram automorphism composed with inversion preserves
   hit patterns up to the same permutation of the three arms.  Only the
   identity triality preserves the three **labelled** bits as written.

## 7. What survives of braid relations

Inversion intertwines left multiplication on the Q coordinate with right
multiplication on the S coordinate:

```text
(s_iw)^{-1}=w^{-1}s_i.                               (7.1)
```

Therefore all Coxeter relations, including the commuting relations among the
three arm reflections and the length-three braids with the central reflection,
act on the ambient 192 labels and are respected by `Phi`.

They do **not** act on the rank-and-hit refined boundary itself:

- multiplication by any simple reflection changes Coxeter length by `+1` or
  `-1`, hence changes closed-set rank;
- it can cross an arm boundary.  For instance `u_3` is in the arm-3 no-hit
  locus, while cancelling its final `s_3` leaves that upper interval and
  restores the arm-3 hit.

Thus the braid structure survives only as a global left/right Weyl action.
It does not supply independent local leaf rotations or a monotone rotation
braid.

There is also a necessary guardrail on the strength of Theorem 4.1.  It
preserves Boolean hits, not the exact number or set of active indecomposables.
Already `w=s_r` leaves five arm-`r` active modules on the Q side but four on
the S side.  This is compatible with the known nonisomorphic boundary posets.

## 8. Reproducibility and adversarial audit

Run

```text
bash tools/uv-run python experiments/op-invariance/d4_ort_weyl_boundary_probe.py
```

to regenerate

```text
data/op-invariance/d4_ort_weyl_boundary_probe.json
results/op-invariance/d4_ort_weyl_boundary_probe.md.
```

The script:

1. reads the already certified D4 Q/S Horn rules;
2. independently constructs the 192 even signed permutations in `W(D4)`;
3. computes every leftmost ORT sorting word in `c_Q^infinity` and
   `c_S^infinity`;
4. checks equality with both Horn closure families;
5. computes Bruhat order by the reduced-word subword criterion;
6. verifies all three interval predicates, all ranks, and all 192 three-bit
   inversion identities.

Audit points:

- This is not an arbitrary rank matching; the map is the group
  anti-automorphism `w -> w^{-1}` and the predicates are intrinsic Bruhat
  upper intervals.
- The rank convention is (0.2) on both sides throughout Theorem 4.1.
- The direct S coordinate is isolated in Section 5 and uses its different
  grading explicitly.
- The theorem is only for the split hereditary outward D4 class.
- No monotonicity, exact active-set preservation, or general OP mechanism is
  claimed.

## Proposed ledger changes

1. Record Theorem 4.1 as `proved/agent`: on outward hereditary D4, Weyl
   inversion gives a canonical rank-preserving Q-to-S bijection preserving
   all three arm-ideal hit predicates simultaneously.
2. Refine the D4 monotone-rotation dead end: monotone local rotations remain
   impossible, but the boundary equality is explained by a global,
   necessarily nonmonotone inversion map.
3. Record the exact no-hit predicates (3.1)--(3.2) as the upper Bruhat
   intervals generated by the three displayed length-five elements.
4. Record the convention conversion (5.3): in ORT direct subclosed
   coordinates the same pairing is `Q_w -> C(Pi/I_(w w_0))`.
5. Record the braid verdict: inversion intertwines ambient left/right Weyl
   actions, but simple reflections do not preserve rank or the refined arm
   boundary, so this is not a local leaf-rotation braid.
