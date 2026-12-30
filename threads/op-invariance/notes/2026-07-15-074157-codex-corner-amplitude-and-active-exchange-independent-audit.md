Date: 2026-07-15T07:41:57+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, relative-exact-structures, hall-reformulations

# Independent audit of the corner-amplitude and active-exchange package

## Verdict

The mathematical core of
`2026-07-15-072342-corner-amplitude-criterion-and-active-exchange-obstructions.md`
passes an independent hostile audit.  The Auslander-corner handedness is
correct, the five hereditary-amplitude criteria are equivalent, the
finite-defect specialization uses the correct translate, the common-meet
Yoneda map has the stated direction, and the corner `Tor_2` test is genuinely
different from the homological-coordinate quotient `Tor_2` test.

The lollipop and commutative-square calculations were independently
reconstructed.  They certify exactly the two stated obstructions.  Two scope
qualifications should remain explicit in canonical reuse:

1. the recorded QPA calculations are over `GF(2)`; no arbitrary-field or
   algebraically-closed base-change statement follows without a separate
   transport argument;
2. Proposition 2.1 is a correct formal decomposition of the zero-target
   condition, but by itself it is tautological: the new content is the corner
   criterion and the examples, not an independent description of the image
   or kernel of the Yoneda map.

Neither qualification weakens the claimed `GF(2)` obstructions or the
arbitrary-field corner theorem.

## 1. Handedness and restricted Yoneda

Put

```text
E=End_B(G),             Gamma=E^op,
Lambda=e Gamma e,       P=eG.
```

Then

```text
e Gamma e = (eEe)^op = End_B(P)^op.
```

Precomposition makes `Hom_B(P,X)` a right `End_B(P)`-module, hence a left
`Lambda`-module.  Under `Gamma=E^op`, the underlying abelian group `e Gamma`
is `Ee`; the latter is `Hom_B(P,G)`, with right `eEe`-action by
precomposition.  Therefore

```text
Hom_B(P,G) = e Gamma
```

as a **left** `e Gamma e`-module.  Thus the note has neither an `e Gamma` /
`Gamma e` swap nor a left/right projective-dimension swap.

Because `P` contains a projective generator, `Hom_B(P,-)` is fully faithful.
One direct proof of fullness is to test a module homomorphism on the ambient
projective-generator summand of `P`; maps from that summand jointly generate
`P`, and compatibility with `End_B(P)` then forces the transformation to be
postcomposition with a unique morphism in `B`.  The same summand shows that a
map whose restricted-Yoneda image is epic is an ambient epimorphism.

## 2. The five corner criteria

Let `E_P` consist of the ambient short exact sequences on which
`Hom_B(P,-)` is exact.  Right `add P`-approximations are epic because `P`
contains an ambient projective generator, so this exact category has enough
projectives, exactly `add P`.

If `E_P` is hereditary, the length-one projective-resolution criterion for a
hereditary exact category with enough projectives gives

```text
pd_Lambda Hom_B(P,X) <= 1
```

for every `X`.  Conversely, take a projective presentation of
`Hom_B(P,X)` of length one.  Full faithfulness lifts it to

```text
P_1 -> P_0 -> X.
```

The last map is ambient epic.  If `K` is its kernel, left exactness and
surjectivity after applying `Hom_B(P,-)` give

```text
Hom_B(P,K) = ker(Hom_B(P,P_0)->Hom_B(P,X))
           = Hom_B(P,P_1).
```

Full faithfulness reflects the resulting isomorphism, so `K` lies in
`add P`.  This is the required length-one `E_P`-projective resolution.

Since `G` contains every indecomposable,

```text
Hom_B(P,G)=e Gamma
```

is the direct sum of all modules just tested.  This verifies the equivalence
with `pd_Lambda(e Gamma)<=1`.

For an artin algebra, a minimal projective resolution has radical
differentials.  If its degree-two projective is nonzero, it has a nonzero map
to `Lambda/rad Lambda`, and all adjacent cochain differentials vanish on that
semisimple target.  Hence, over an arbitrary field,

```text
pd_Lambda M <= 1
iff Ext^2_Lambda(M,Lambda/rad Lambda)=0.
```

Finite-dimensional duality then gives

```text
D Ext^2_Lambda(e Gamma,S)
  = Tor_2^Lambda(DS,e Gamma).
```

This independently verifies all five clauses of Theorem 1.1.  The cited
Gorsky--Nakaoka--Palu source really does identify heredity with vanishing of
the Yoneda `E^2` bifunctor and, in the presence of enough projectives, with
length-one projective resolutions (`MutationExtricats.tex`, lines 684--764).

## 3. Finite-defect specialization and the common meet

Index the AR sequence beginning at a noninjective `X` by

```text
0 -> X -> E_X -> tau^-X -> 0.
```

With the package's naming convention, its contravariant simple defect `S_X`
is supported at `tau^-X`.  Evaluation of a finite-length defect functor is
exact, so it vanishes on `tau^-R` exactly when none of the simples `S_X`,
`X in R`, occurs.  Ambient projectives are automatic zeros.  Consequently

```text
E_R = E_(P_R),
P_R = add(Proj B union tau^-R),
```

with the handedness and translate stated in Corollary 1.2.

For an exchange

```text
R'=(R-{Z}) union {Y},       Y=tau L,
R_0=R union {Y},
U=Omega-(R union {Y}),
```

the allowed simple sets are respectively

```text
E_R:   U union {S_Y},
E_R':  U union {S_Z},
E_R0:  U.
```

Thus `E_R0` is the actual meet under inclusion, and the identity exact
functor gives the natural map

```text
j^2:E_R0^2(-,-) -> E_R'^2(-,-).
```

The target vanishes exactly when this map is both zero and surjective.  This
is logically correct and cleanly distinguishes loss of old null-homotopies
from exhaustion of classes created after adjoining `S_Z`.  It should not be
read as an independent computable image/kernel theorem: without more input,
“zero and surjective iff the target is zero” is formal.  The cited hereditary
`A3` example at `MutationExtricats.tex`, lines 975--998, does verify the
load-bearing warning that a smaller relative exact structure need not remain
hereditary.

## 4. The two `Tor_2` tests are different

For the same coordinate idempotent, the homological quotient test is

```text
Tor_2^Gamma(Gamma/Gamma e Gamma, Gamma/Gamma e Gamma)=0.
```

The relative-heredity test is

```text
Tor_2^(e Gamma e)(D((e Gamma e)/rad), e Gamma)=0.
```

The first is a two-sided self-`Tor` condition over the full Auslander algebra;
the second is a one-sided projective-amplitude condition for the restriction
module over the corner.  Passing to opposites changes the latter to the
corresponding condition on `Gamma e`; it does not turn its corner algebra or
its modules into those of the quotient test.  No comparison between the two
is being smuggled into the active-exchange argument.

## 5. Independent reconstruction of the lollipop witness

Using the zero-based oracle order, the rerun gives

```text
Proj={0,1},       Inj={2,3},
tau(2)=1, tau(3)=5, tau(4)=0, tau(5)=6, tau(6)=4.
```

For `R={4,5}`, the class `Inj union R` is quotient-closed, and the exact
kernel test independently confirms that `E_R` is hereditary.  Its projective
wall is `{0,1,3,6}`.  For the minimal left approximation of `L=4`, evaluation
of the contravariant defect at `tau^-Z` gives both active labels `Z=4,5`.
The two targets fail heredity exactly as stated:

```text
Z=4: R'={0,5}, P_R'={0,1,3,4};
     target X=5 has approximation kernel containing 6.

Z=5: R'={0,4}, P_R'={0,1,4,6};
     target X=2 has approximation kernel containing 5.
```

For the alternative `L=5`, the unique active label is `Z=5`; the target
`R'={4,6}`, with wall `{0,1,5,6}`, passes every kernel test.  The next legal
edge is

```text
{4,6} -> {0,6}       via (L,Z)=(4,4),
```

and `{0,6}` is submodule-boundary.  Thus the data refute legality for every
active factor after fixing `L=4`, while also showing that joint selection of
`L` and `Z` can succeed.

## 6. Independent reconstruction of commutative-square nonconfluence

The full `GF(2)` rerun gives exactly

```text
70 hereditary masks,
68 distinct directed legal-active edges,
14 undirected components,
24 quotient-boundary masks,
24 submodule-boundary masks.
```

Every legal edge was filtered twice: `Z` occurs in the contravariant defect
of the minimal left approximation, and the target passes all right-
approximation kernel tests.  The quotient-boundary source `R={7,10}` has the
following two explicit paths:

```text
{7,10} -> {3,10}                     labels (L,Z)=(9,7),

{7,10} -> {1,7} -> {1,3}             labels (8,10), then (9,7).
```

Both `{3,10}` and `{1,3}` have submodule-closed relative projective walls, so
they are distinct sinks of the same rank.  More globally, nine quotient-
boundary sources have multiple submodule-boundary normal forms, seven even
after retaining only edges that strictly decrease the raw submodule-defect
count.  The displayed source alone already proves nonconfluence of the
unmarked legal-active graph.

This is exactly a `GF(2)` certificate.  A claim that the same masks give an
algebraically-closed-field obstruction would additionally require an
exhaustion/base-change argument for the indecomposables, Hom ranks, and defect
ranks.  None is needed for the correctly scoped finite-field statement.

## Proposed ledger changes

- Admit the arbitrary-field corner-amplitude criterion and finite-defect
  specialization as `proved/agent`, independently reproved by codex on
  2026-07-15.
- Admit the lollipop fixed-`L` legality failure and commutative-square
  nonconfluence only at the exact `GF(2)` computational scope of the paired
  verifier.  Preserve the explicit paths and kernel witnesses above.
- Describe Proposition 2.1 as correct formal Yoneda bookkeeping, not as an
  independently effective image/kernel classification.
- Do not identify the corner-amplitude `Tor_2` test with the homological-
  coordinate quotient `Tor_2` test without a new comparison theorem.
