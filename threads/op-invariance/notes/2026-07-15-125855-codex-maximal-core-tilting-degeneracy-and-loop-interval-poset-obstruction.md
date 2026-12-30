Date: 2026-07-15T12:58:55+09:00
Agent: codex
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: weak-op-rank-free-full-hulls
Related strands: hereditary-tilting, image-closed-lattice, relative-Yoneda

# The maximal common-core tilting bridge degenerates, and the loop intervals are not poset-isomorphic

## Outcome

The most literal O12 mechanism is refuted on the requested exact controls.
The classical one-tilting equivalence attached to a common core does not in
general restrict to a two-sided functorial bijection between

```text
[Fac(Inj B),I_K]_(ImCl(B))
and
[Sub(Proj B),P_K]_(ImCl(B)).                              (0.1)
```

There are two independent reasons.

1. Universally, at the maximal core `K=Omega`, the relative exact structure
   is split and its one-tilting bridge is the regular-module Morita identity.
   It contains no HRS tilt capable of exchanging the two different lower
   filters in (0.1).
2. On the actual `loop_two_exits` algebra, the two maximal intervals have the
   same `52` elements and the same rank profile, but their inclusion posets
   have respectively `132` and `127` Hasse covers.  They are therefore not
   isomorphic even as ungraded posets.  No additive equivalence with an
   interval-preserving quasi-inverse can induce the desired bijection.

This is a mechanism obstruction, not a failure of Boundary OP.  The two
interval cardinalities and rank profiles still agree.  A successful
common-core proof must use non-pointwise incidence, Möbius, or aggregate
tilting data rather than the literal image of each interval subcategory under
an equivalence.

## 1. Maximal-core degeneration

Let

```text
Omega=ind B-Inj B
```

and take the maximal common core `K=Omega`.  Since inverse AR translation is
a bijection from the noninjective to the nonprojective indecomposables,

```text
I_Omega=add(Inj B union Omega)=add(ind B),
P_Omega=add(Proj B union tau^-Omega)=add(ind B).          (1.1)
```

### Theorem 1.1 (maximal-core tilting degeneration)

The relative exact structure `E_Omega` is split.  If `G` is a basic additive
generator of `mod B` and

```text
H_Omega=End_B(G)^op,
T_Omega=Hom_B(G,G),                                      (1.2)
```

then `T_Omega` is the regular `H_Omega`-module up to the fixed handedness
convention.  Its classical one-tilting derived equivalence is a Morita
identity, and its HRS torsion pair is the trivial one.

### Proof

Equation (1.1) makes every object both `E_Omega`-projective and
`E_Omega`-injective.  Every conflation therefore splits.  Under the relative
Yoneda functor `Hom_B(G,-)`, the tilting object is the endomorphism regular
module itself.  Thus its endomorphism-side equivalence is the usual Yoneda/Morita
identification, with no nontrivial degree-one HRS component.  QED.

The maximal member of the cumulative common-core identities is exactly the
Boundary-OP interval comparison.  Theorem 1.1 shows that the tilting object is
least informative precisely at this maximal member: it fixes the common top
but does not exchange `Fac(Inj B)` with `Sub(Proj B)`.

## 2. Functorial interval transport would preserve the Hasse diagram

### Lemma 2.1

Let `L_Q,L_S` be two collections of full additive subcategories ordered by
inclusion.  Suppose an additive equivalence `F` and a quasi-inverse `G`
transport every member of `L_Q` into `L_S` and every member of `L_S` back into
`L_Q`, by taking the additive closure of the images of their objects.  If the
two induced assignments are mutually inverse, then they are an isomorphism of
inclusion posets.  In particular they preserve the number of Hasse covers and
the incoming/outgoing cover-degree profile.

### Proof

Objectwise image is monotone:

```text
C subset C'  implies  add F(C) subset add F(C').         (2.1)
```

The quasi-inverse gives the reverse monotonicity after applying the inverse
assignment.  Hence the assignments preserve and reflect inclusion.  Poset
isomorphisms preserve covers and all cover-degree data.  QED.

This lemma applies to the proposed literal restriction of the relative
Yoneda/one-tilting equivalence, or to an HRS return with an interval-preserving
quasi-inverse.  It does not apply to a signed linear transform of incidence
modules or to a nonmonotone cardinality pairing.

## 3. Exact loop obstruction

For `loop_two_exits`, the maximal coordinate core is

```text
K=Omega=1991.                                             (3.1)
```

Proposition 4.1 of
`2026-07-15-122924-codex-rank-forgetting-divergence-common-core-and-tilting-intervals.md`
identifies the two intervals in (0.1) with the inclusion posets of all
`c`-fixed and `d`-fixed coordinate states.  These coordinate identifications
preserve inclusion: on the S side this uses the bijection `tau^-`.

The exact interval statistics are

```text
number of elements:       Q=52,  S=52;
Hasse covers:             Q=132, S=127;
coordinate-rank profile:  1,6,12,13,10,6,3,1 on both sides.  (3.2)
```

The difference already appears at coordinate rank three.  Writing a state
profile as `(incoming covers,outgoing covers): multiplicity`, one gets

```text
Q: (2,2):6, (2,4):6;
S: (2,2):3, (2,3):6, (2,4):3.                            (3.3)
```

Equations (3.2)--(3.3) certify that the two intervals are not poset-isomorphic.
Lemma 2.1 therefore rules out every two-sided equivalence-induced transport
of their whole subcategory intervals.  In particular, the regular tilting
equivalence from Theorem 1.1 cannot become the desired map by merely choosing
Yoneda labels or standard HRS truncation.

The permanent certificate is

```text
experiments/op-invariance/common_core_tilting_interval_obstruction.py
data/op-invariance/common_core_tilting_interval_obstruction.json
results/op-invariance/common_core_tilting_interval_obstruction.md
```

with command

```bash
uv run python experiments/op-invariance/common_core_tilting_interval_obstruction.py
```

It records every interval state and every Hasse cover.  All proper loop cores
have equal cover counts in this certificate; no poset-isomorphism theorem is
claimed for them.

## 4. Crossing and exact scope

Crossing does not trigger this discriminator.  Its core `6168` intervals have
`4/4` elements and `4/4` covers, while its maximal core `7961` intervals have
`24/24` elements and `48/48` covers.  Equal cover counts do not construct a
tilting-induced map, so crossing remains neutral for the present obstruction.

The loop result is stronger than failure of a guessed coordinate permutation:
it prohibits every inclusion-preserving interval equivalence, regardless of
labels.  It is narrower than a no-go for the common-core route itself.  The
following remain possible:

1. use nonmaximal tilting bridges to derive recursive relations among interval
   cardinalities rather than objectwise bijections;
2. construct a signed transform between the two interval incidence modules;
3. prove the Möbius-local cumulative identities without any interval map;
4. use a nonmonotone rank-preserving pairing, provided it is defined by
   additional categorical data and not advertised as an induced equivalence.

Thus target-strength remains an active tool-bearing formulation, but its
correct mechanism cannot be a direct HRS/Yoneda transport of every predecessor
subcategory.

## Status

- `proved/agent`: maximal-core tilting degeneration, Theorem 1.1, and the
  functorial interval-poset Lemma 2.1.
- `verified-computationally`: the complete crossing/loop common-core Hasse
  data, including the loop maximal `132/127` obstruction.
- `refuted`: a universal two-sided equivalence-induced, inclusion-preserving
  bijection between the whole truncated image-closed intervals.
- `open`: aggregate/common-core interval cardinality and rank balance;
  nonmaximal tilting recursion; an incidence-module or Möbius transform;
  Boundary OP, weak OP, and graded OP.

## Proposed ledger changes

1. Extend row 71/O12 with the maximal-core degeneration theorem:
   `E_Omega` is split and `T_Omega` is the regular Morita-identity tilting
   module, so the maximal Boundary-OP interval receives no nontrivial HRS
   exchange from this bridge alone.
2. Record the exact `loop_two_exits` countercertificate: the two maximal
   intervals have equal `52`-element rank profiles but `132` versus `127`
   Hasse covers, hence are not inclusion-poset-isomorphic.
3. Mark a direct two-sided functorial/HRS/Yoneda transport of whole interval
   subcategories as `refuted`; do not infer a failure of interval cardinality
   balance or Boundary OP.
4. Refocus the live tilting route on nonmaximal recursive identities or signed
   incidence/Möbius transforms, where no pointwise or order-preserving
   interval bijection is required.
