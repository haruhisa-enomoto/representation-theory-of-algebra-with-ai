Date: 2026-07-15T17:33:21+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: full-colon-conservation, noninvertible-morita-context, signed-incidence

# Structural wave nine synchronization: ladder-neutral frames and filtered shadow projectors

## Scope and outcome

This synchronization covers the wave-nine notes

```text
2026-07-15-170225-codex-mandatory-terminal-controls-global-toggle-exclusion.md
2026-07-15-170823-codex-exact-product-dowker-complexes-are-simplices.md
2026-07-15-171251-codex-mandatory-bypass-frame-ladder-neutral-terminal-toggle-theorem.md
2026-07-15-171712-codex-product-defect-pairings-and-semilattice-morita-context-collapse.md
2026-07-15-172746-codex-filtered-closure-projector-morita-equivalence-and-incidence-no-go.md
```

and their named computation artifacts.  The unrelated malformed untracked file
`2026-07-15-08480-chatgpt-independent_new_raw.md` is intentionally excluded.

Two coherent boundaries were reached.

1. The terminal route now has a general sufficient toggle theorem.  A mandatory
   nonwall bypass leg gives an integral sign-reversing contraction when old
   factor-ladder deaths are invariant and a possible new death is shadowed by
   the frame predecessor.  Kupisch `(2,3,4,3)` satisfies the hypotheses on its
   complete named frame slices.  The actual `kC3/J^3` control proves that a
   bare two-summand mesh and Nakayama seriality do not imply the ladder gates.
2. The common-core shadow route now has an exact filtered-projector/Morita
   formulation and a sharper series of no-gos.  It is a tool-bearing
   OP-equivalent formulation: it exposes a concrete external cross operator,
   while equivalence itself is not counted as resolution.  Ordinary Dowker
   incidence, pairwise product defects, the internal semilattice context, and
   unlabelled zeta/Mobius operators cannot supply that operator.  Actual atomic
   channel subspaces `L J_x R` are the first data which recover the missing
   separation on loop/D4/D5, but no conservation differential is yet known.

No graded OP theorem, weak OP theorem, or certified OP counterexample is
claimed.  The universal campaign remains active.

## 1. Mandatory bypass-frame contraction

Let `(a,x,z,b)` be a bypass frame

```text
a -> x -> b,              a -> z -> b,
```

where `x` has no other incident arrows and is not on the projective wall.  On
the full-zone wall slice containing `{a,z,b}`, impose

```text
Dead(C union {x}) intersect C = Dead(C),                 (OD)
x in Dead(C union {x}) implies a in Dead(C).             (FS)
```

The bypass lemma says that adjoining `x` changes neither the predecessor zone,
old-to-old reachability, nor the number of sink SCCs.  Conditions `(OD)` and
`(FS)` then prove, in both directions,

```text
C terminal iff C union {x} terminal.
```

The packet size changes by one while the sink count does not, so the charge
changes sign.  The oriented toggle edges give an integral cubical primitive.
This is a sufficient criterion; no necessity claim for arbitrary successful
toggles is made.  The proof and the universal-top theorem below were
independently rederived and adversarially audited by codex on 2026-07-15.

For Kupisch `(2,3,4,3)`, the exact Q/S frames are

```text
11 -> (7+10) -> 9,       11 -> (4+3) -> 0.
```

The permanent audit checks `(OD)` and `(FS)` on all `100/104` full-zone wall
bases and obtains the already known `16/14` terminal edge pairs.  This is a
named finite-certificate application of the general theorem, not a universal
Nakayama result.

The boundary is sharp at the current controls.  In `kC3/J^3`, terminal mask
`459` has the mesh `6->(2+3)->8` and `Dead={8}`, but adjoining the projective
leg `2` gives mask `463` with empty death set.  Moreover the common
intersection of all terminal packets is only `{6,7,8}`, so the complementary
leg is not globally mandatory.  A mandatory-looking AR diamond controls zones
and SCCs but not positive factor-ladder death.

The separate mandatory-control gate also removes the crossing, loop,
hereditary-D4, and hereditary-D5 controls from the search for a first
post-toggle residue.  Crossing/D4/D5 contract on both shores by the proved
acyclic source-projective mechanism; the AR-cyclic loop contracts by its exact
global coordinates Q:`1,2` and S:`4,5` and has no anchors.  A next actual
terminal discriminator must therefore be AR-cyclic, lack a global coordinate
on at least one shore, and retain a noncontractible anchor-relative residue.

## 2. Universal product cones and pairwise product-defect collapse

For a common core `K`, put

```text
L_A=U J_A,       R_B=J_B V,       W=U J_K V.
```

Since coordinate ideals are idempotent and `J_A subset J_K`, one has

```text
J_A J_K=J_A=J_K J_A.
```

It follows that the maximum shadows `L_K` and `R_K` are universal vertices for
exact-product compatibility:

```text
L_K R_B=W,              L_A R_K=W.
```

Both ordinary Dowker complexes are consequently full simplices, with trivial
reduced homology and tautological Euler characteristic `1`.  This says nothing
about the two shore cardinalities.  Any useful relative construction must
delete the cone points and retain labels lost by binary incidence.

Even exact product-subspace labels remain too coarse.  After deleting both
tops, loop shadows `1985,1987,1989` have identical complete profiles
`(L_A R_B)_B`; mixed D5 has many analogous duplicates, beginning
`492546,492562`.  Thus every pairwise scalar `phi(LR)` and every invariant of
the embedded quotient `W/LR` is left-degenerate on a named hard control.
Dimension, defect, exponential-defect, and product-poset-Mobius matrices all
have strict rank deficiency.

There is also a field-independent internal-context no-go.  Mobius
diagonalization gives `kF_K isomorphic to k^(F_K)`.  The two shadow quotient
algebras are direct summands supported on the c-fixed and d-fixed states; the
supports meet only at `K`.  Their natural tensor context is `k p_K` and every
higher Tor vanishes.  This exact semilattice-algebra statement is compatible
with the abstract commuting-closure `2/1` witness and therefore cannot force
neutrality.

The first richer words are

```text
L_A J_x R_B,            x in K.
```

Their full embedded-subspace profiles separate both shores on loop `1991`,
maximal D4, and mixed D5 `519186`, but only `5/5` of `20/20` profiles on
crossing.  Scalar channel dimensions still have very low rank.  This is exact
leverage for a higher representation-labelled complex, not a pairing or count
proof.

## 3. Filtered closure projectors: the surviving equivalent formulation

Let `V_K=Q[F_K]` and let `C,D,T` linearize `c,d`, and the constant map to `K`.
Then

```text
p=C-T,                  q=D-T
```

are orthogonal idempotents.  Explicit filtered bases are

```text
im p = span{e_A-e_K:A c-fixed, A!=K},
im q = span{e_B-e_K:B d-fixed, B!=K}.
```

With the descending rank filtration, the leading degrees are `|A|` and `|B|`.
Therefore:

- weak exact-core balance is equivalent to Murray--von Neumann equivalence of
  `p,q` in `End_Q(V_K)`;
- graded exact-core balance is equivalent to their equivalence in the
  descending-rank-filtered endomorphism algebra.

Concretely, one seeks filtered cross maps

```text
x=p x q,       y=q y p,       xy=p,       yx=q,
```

which give `p-q=[x,y]` and hence coefficientwise trace cancellation.  This is
target-strength but tool-bearing: a specified representation-theoretic
operator and its partial inverse would independently prove the equality
without a pointwise shadow matching.

The sharp formal and exact boundaries are:

- every cross corner inside `Q[C,D,T]` is zero;
- filtered upper zeta has universally zero cross corners;
- on loop `1991`, lower zeta/Mobius cross ranks are `2/1` and `0/0`, against
  relative dimensions `7/7`;
- on mixed D5 `519186`, the corresponding ranks are `8/8` and `8/8`, against
  `41/41`.

Thus unlabelled closure/incidence inversion cannot produce even a weak partial
equivalence on the hard controls.  The precise surviving lemma is to construct
a filtered external operator from inclusions and boundary maps among the
actual `L J_x R` channel subspaces, adding deeper words or AR/boundary labels
where crossing remains unseparated.

## 4. Permanent evidence and verification

The computation packages are:

```text
terminal_mandatory_controls_exclusion.{py,json,md}
terminal_mesh_frame_ladder_neutrality.{py,json,md}
fixed_sandwich_shadow_compatibility.{py,json,md}
closure_projector_incidence_context.{py,json,md}
```

under `experiments/op-invariance/`, `data/op-invariance/`, and
`results/op-invariance/`.  They record exact commands, conventions, source
hashes or source slices, and finite scopes.  The coordinator reran all four
verifiers, Python byte-compilation, the maintained test suite, and
`git diff --check` at this checkpoint.  The fixed-sandwich and projector
calculations use exact `GF(2)` stable subspaces and exact rational ranks; the
formal ideal, semilattice, bypass, Dowker, and projector theorems have their
stated field-independent scopes.

## Proposed ledger changes

1. Extend row 70 with the proved/agent mandatory bypass-frame theorem and its
   independent audit; describe `(OD)/(FS)` as sufficient gates.  Record the
   `100/104` Kupisch frame-slice certificate and the `kC3/J^3` bare-mesh
   obstruction.
2. Refocus O10 from finding a mesh shape to deriving `(OD)/(FS)` from a
   categorical factor-Hom/boundary condition, or finding an actual AR-cyclic
   sector with no global coordinate or mandatory bypass after anchors.
3. Extend row 72 with the universal product cones, Dowker-simplex no-go,
   pairwise full-product-profile obstruction, and rank-one semilattice tensor
   context.  Retain the exact `L J_x R` channel separation only as leverage.
4. Add the filtered orthogonal-projector/Morita formulation under row 72/O12.
   It remains active precisely because it supplies an external-operator gate;
   do not count its equivalence to graded/weak balance as completion.
5. Refocus O12 on constructing a representation-labelled filtered cross
   operator from actual channel subspaces, with deeper crossing data as
   needed.  Closure-generated, unlabelled zeta/Mobius, binary-product, and
   pairwise product-defect mechanisms are now closed at their exact scopes.
6. Add checklist warnings for treating `(OD)/(FS)` as necessary, treating a
   mandatory mesh as ladder-neutral, reading universal Dowker cones as shore
   balance, or mistaking profile separation/filtered equivalence for a
   constructed conservation differential.
