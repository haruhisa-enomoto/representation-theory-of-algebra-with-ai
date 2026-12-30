Date: 2026-07-15T07:23:42+09:00
Agent: codex
Type: theory
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, relative-exact-structures, hall-reformulations

# Corner amplitude criterion and active-exchange obstructions

## Outcome

There is an exact, efficiently checkable criterion for the hereditary legality
of an active-defect exchange.  It lives in the fixed Auslander algebra, but it
is a **corner-amplitude** condition rather than the homological-coordinate
quotient condition from
`2026-07-15-070224-auslander-amplitude-boundary-and-homological-core-obstruction.md`.

Let `B` be a representation-finite module category, let `G` be the sum of its
indecomposables, and normalize

```text
Gamma = End_B(G)^op.
```

For an additive subcategory `P=add P` containing the ambient projectives, let
`e=e_P` be its idempotent and put `Lambda_e=e Gamma e`.  The maximal relative
exact structure making `P` projective is hereditary if and only if

```text
pd_(Lambda_e) (e Gamma) <= 1.                                  (0.1)
```

Equivalently, writing `S_e=Lambda_e/rad Lambda_e`,

```text
Ext^2_(Lambda_e)(e Gamma,S_e)=0,

Tor_2^(Lambda_e)(D S_e,e Gamma)=0.                             (0.2)
```

For the active exchange, the relevant corner changes by one vertex:

```text
e_M+e_(tau^- Z)  --->  e_M+e_L.                               (0.3)
```

Thus (0.2), not a new full heredity enumeration, is the exact edgewise
legality test.

The formal HRS picture also has a necessary correction.  If `Y=tau L`, then
the swap removes the allowed simple defect `S_Y` and adds `S_Z`.  Removing
`S_Y` can destroy null-homotopies of products made entirely from the common
old defects, even though the starting structure is hereditary.  Hence there
are two logically independent requirements: old two-extensions must still be
trivialized, and the new `S_Z` sector must create no surviving two-extension.
Active occurrence of `S_Z` in one missing-monomorphism defect implies neither.

The mandatory controls show both failures concretely.  On the lollipop, for
one fixed missing submodule `L`, **every** active `Z` gives a nonhereditary
swap.  On the commutative square, even after filtering by active occurrence
and (0.2), one quotient-boundary source reaches two different submodule-
boundary normal forms.  Thus legality does not imply confluence.

## 1. Relative exact structures as Auslander-corner amplitudes

Let `B=mod A` be representation-finite over a field and let `P` be a basic
object containing a projective generator of `B`.  Write `E_P` for the relative
exact structure whose conflations are the ambient short exact sequences

```text
0 -> X -> Y -> Z -> 0
```

on which `Hom_B(P,-)` is exact.  Its projectives are exactly `add P`.

Choose `G` as above.  If `e=e_P`, then

```text
Lambda_e = e Gamma e = End_B(P)^op,
F_P       = Hom_B(P,-),
F_P(G)    = e Gamma                                                (1.1)
```

as left `Lambda_e`-modules, with the canonical handed convention.

### Theorem 1.1 (corner-amplitude criterion)

The following are equivalent.

1. `(B,E_P)` is hereditary.
2. Every `F_P(X)`, `X in B`, has projective dimension at most one over
   `Lambda_e`.
3. `pd_(Lambda_e)(e Gamma)<=1`.
4. `Ext^2_(Lambda_e)(e Gamma,S_e)=0`.
5. `Tor_2^(Lambda_e)(D S_e,e Gamma)=0`.

The statement and proof work over an arbitrary field; division endomorphism
rings cause no change.

### Proof

Because `P` is a generator, restricted Yoneda

```text
F_P:B -> Lambda_e-mod
```

is fully faithful and sends `add P` onto the finitely generated projective
`Lambda_e`-modules.

If `(B,E_P)` is hereditary, each `X` admits an `E_P`-projective resolution

```text
0 -> P_1 -> P_0 -> X -> 0,      P_i in add P.
```

Applying `F_P` gives a projective resolution of `F_P(X)` of length at most
one.  This proves `1=>2`.

Conversely, assume `pd F_P(X)<=1`.  Take a projective resolution

```text
0 -> F_P(P_1) -> F_P(P_0) -> F_P(X) -> 0.
```

Full faithfulness lifts it to maps `P_1 -> P_0 -> X`.  Surjectivity of the
last module map says that `P_0 -> X` is a right `add P`-approximation.  It is
an ambient epimorphism because `P` contains a projective generator.  If `K`
is its kernel, left exactness gives

```text
F_P(K) = ker(F_P(P_0)->F_P(X)) isomorphic to F_P(P_1).
```

Full faithfulness gives `K isomorphic to P_1`, so the lifted sequence is an
`E_P`-projective resolution of length one.  Hence `2=>1`.

The module `F_P(G)=e Gamma` is the direct sum of the `F_P(X)` over all
indecomposable `X`, proving `2<=>3`.  Over an artin algebra, a minimal
projective resolution has radical differentials.  Therefore

```text
pd M <= 1  iff  Ext^2(M,Lambda_e/rad Lambda_e)=0.
```

This gives `3<=>4`, and ordinary finite-dimensional duality gives

```text
D Ext^2_(Lambda_e)(e Gamma,S_e)
  isomorphic to Tor_2^(Lambda_e)(D S_e,e Gamma),
```

giving `4<=>5`.  Finally, heredity is equivalent to the existence of
projective resolutions of length one, equivalently to vanishing of relative
`E^2`; see Gorsky--Nakaoka--Palu,
`references/items/arxiv/2303.07134/source/MutationExtricats.tex`, lines
655--956.  QED

### Corollary 1.2 (the exact `E_R` test)

Let

```text
Omega = ind B minus Inj B,
P_R   = add(Proj B union tau^- R).
```

The finite-defect exact structure `E_R` generated by the AR conflations
`delta_X` for `X in Omega-R` equals `E_(P_R)`.  Consequently, for
`e_R=e_(P_R)`,

```text
E_R hereditary
  iff Tor_2^(e_R Gamma e_R)
         (D((e_R Gamma e_R)/rad), e_R Gamma)=0.                (1.2)
```

Indeed, the contravariant defect of an ambient short exact sequence vanishes
on `P_R` exactly when its simple factors avoid the simples `S_X`, `X in R`.
The ambient projectives are automatic zeros, while `S_X` is supported at
`tau^-X`.  This identifies the two exact structures and Theorem 1.1 applies.

An equivalent direct test is the one used in the targeted computations:
for every indecomposable `X`, take a right `add P_R`-approximation
`P_X -> X`.  It is epic, and `E_R` is hereditary exactly when every
indecomposable summand of `ker(P_X->X)` lies in `P_R`.

## 2. Exact defect bookkeeping for one active exchange

Assume `E_R` is hereditary.  Let `L` be a missing submodule of `P_R`, so
`L` is nonprojective and

```text
Y=tau L belongs to Omega-R.
```

Let `Z in R` be an active simple factor for a chosen missing monomorphism and
put

```text
R'=(R-{Z}) union {Y},        Q=tau^-Z.
```

With

```text
M=add(Proj B union tau^-(R-{Z})),
```

the projective walls are exactly

```text
P_R  = add(M,Q),
P_R' = add(M,L).                                                 (2.1)
```

Thus Theorem 1.1 turns legality into the rank-one corner replacement

```text
e_M+e_Q  --->  e_M+e_L.                                        (2.2)
```

This makes clear what active occurrence does and does not provide.  It
selects a candidate `Q` to remove; it gives no projective-dimension statement
for the new corner.

### The common meet and the simple defect actually removed

Set

```text
R_0=R union {Y},
U=Omega-(R union {Y}).
```

Then

```text
allowed simples of E_R   = {S_X | X in U} union {S_Y},
allowed simples of E_R'  = {S_X | X in U} union {S_Z},
allowed simples of E_R0  = {S_X | X in U}.                     (2.3)
```

In particular, the exchange **removes `S_Y=S_(tau L)` and adds `S_Z`**.
The common smaller structure has

```text
P_R0=add(M,Q,L).                                                (2.4)
```

This is the correct HRS/defect diagram.  It is not enough to say only that
`S_Z` is restored.

### Proposition 2.1 (the two independent Yoneda requirements)

Let `j:E_R0 -> E_R'` be the inclusion of exact structures.  It induces a
natural map of relative Yoneda groups

```text
j^2:E_R0^2(-,-) -> E_R'^2(-,-).                                (2.5)
```

Then `E_R'` is hereditary if and only if both of the following hold.

1. **Old-sector null-homotopy replacement:** `j^2=0`.
2. **New-sector exhaustion:** `j^2` is surjective.

Equivalently, every two-extension built in the common `U`-sector is still
trivial after replacing `S_Y` by `S_Z`, and every two-extension involving
the enlarged `S_Z`-sector reduces to a common-sector class.

### Proof

An exact/extriangulated category is hereditary exactly when its Yoneda
`E^2` bifunctor is zero.  Thus `E_R'` hereditary implies that (2.5) is both
zero and surjective.  Conversely, a zero surjection has zero target, so the
two conditions imply `E_R'^2=0`.  QED

Although formally short, this criterion isolates the logical gap in the
active-defect proposal.  Heredity of `E_R` says that the analogous map

```text
E_R0^2 -> E_R^2
```

is a zero surjection: adjoining `S_Y` supplies all required
null-homotopies and creates no surviving products.  It gives no reason that
adjoining the different simple `S_Z` does the same.  In particular, the
problem is not merely the vanishing of new products with `S_Z`; deleting
`S_Y` can make an old `U-U` product nonzero.  Relative heredity is not
monotone under passage to a smaller exact structure.  Gorsky--Nakaoka--Palu
give an explicit hereditary-`A3` example where a smaller relative exact
structure has a nonzero Yoneda product, at the same source lines 975--998.

The corner Tor test (1.2) checks both clauses of Proposition 2.1 at once.

## 3. This is not the homological-coordinate `Tor_2`

For a coordinate idempotent `e`, the homological quotient locus introduced in
the companion Auslander note tests

```text
B_e=Gamma/Gamma e Gamma,
Tor_2^Gamma(B_e,B_e)=0.                                        (3.1)
```

The hereditary exact-structure locus tests instead

```text
Tor_2^(e Gamma e)(D((e Gamma e)/rad),e Gamma)=0.               (3.2)
```

The base rings and modules in (3.1) and (3.2) are different.  Equation (3.1)
is a homological-epimorphism condition on a quotient.  Equation (3.2) is a
one-sided amplitude condition for restriction from the full Auslander
category to a corner.  Taking opposites turns it into the corresponding
condition on `Gamma e`; it does not identify it with (3.1).

Therefore edgewise preservation of the homological-coordinate locus is not,
without an additional comparison theorem, the heredity-preservation lemma
needed by active-defect straightening.  The common homological core remains a
potential ambient reformulation, but its `Tor_2` test cannot replace (3.2) by
notation alone.

## 4. Lollipop: all active choices can fail for a fixed missing object

Consider the representation-finite lollipop algebra

```text
1 -a-> 2,      x:2->2,      ax=0,      x^3=0.
```

The following exact QPA calculation uses zero-based module indices.  The
indecomposables, in the oracle order, have dimension vectors

```text
0:(1,1),  1:(0,3),  2:(1,0),  3:(1,3),
4:(0,1),  5:(0,2),  6:(1,2).
```

The projectives are `{0,1}`, the injectives are `{2,3}`, and

```text
tau(2)=1, tau(3)=5, tau(4)=0, tau(5)=6, tau(6)=4.              (4.1)
```

Take

```text
R={4,5},        P_R={0,1,3,6}.
```

The injective boundary `Inj union R` is quotient-closed, hence `E_R` is
hereditary.  Both `L=4` and `L=5` are missing submodules of `P_R`.

For `L=4`, one has `Y=tau L=0`.  The defect of the minimal missing
monomorphism has both `S_4` and `S_5` as active factors.  Nevertheless both
active exchanges fail Theorem 1.1:

```text
Z=4: R'={0,5}, P_R'={0,1,3,4};
     a right P_R'-approximation of X=5 has kernel 6 notin P_R'.

Z=5: R'={0,4}, P_R'={0,1,4,6};
     a right P_R'-approximation of X=2 has kernel 5 notin P_R'. (4.2)
```

Thus the assertion

```text
for every chosen missing L, some active Z preserves heredity
```

is false.  Active-defect occurrence does not even guarantee one legal choice
after `L` has been fixed.

The same state also shows that the route is not dead.  For `L=5`, the only
active factor is `Z=5`, and

```text
R'={4,6},        P_R'={0,1,5,6}
```

does satisfy the kernel/corner criterion.  Therefore a successful rule must
select the missing object and the active factor jointly.

The calculation was independently rerun in this session using the exact
factor-dimension and right-approximation tests in the campaign scratch
workspace.  The coordinator is promoting the matching experiment/data/result
package; the displayed module metadata, active factors, and kernel witnesses
are the minimal local certificate.

## 5. Active plus hereditary still does not imply confluence

On the commutative-square algebra

```text
1->2, 1->3, 2->4, 3->4,      (1->2->4)=(1->3->4),
```

the exact `GF(2)` control has 70 hereditary masks.  After retaining only
formal exchanges whose chosen `Z` is an actual active defect and whose target
passes the kernel/corner criterion, the graph has 68 directed edges and 14
undirected components.  Every quotient-boundary source reaches at least one
submodule-boundary state, but the quotient-boundary source

```text
R={7,10}
```

reaches both

```text
{1,3}       and       {3,10},                                 (5.1)
```

which are distinct submodule-boundary states of the same rank.  In fact nine
quotient-boundary sources have more than one active normal form (seven even
when one retains only edges decreasing the raw submodule-defect count).

Consequently, active occurrence plus hereditary legality supplies neither a
canonical endpoint nor critical-pair confluence.  A deterministic extra mark,
an acyclic matching, or a signed aggregate boundary argument is still needed.
This does not refute the existence of such additional structure; it refutes
automatic confluence of the unmarked legal graph.

## 6. Route assessment

The equivalent exact-structure formulation has produced independent leverage:

1. hereditary legality is a single corner-amplitude `Tor_2` test inside the
   fixed Auslander algebra;
2. the simple defect removed by the exchange is now explicit;
3. the lollipop proves that active selection must include the missing object,
   not only the active composition factor;
4. the commutative square proves that legality does not solve ownership or
   confluence.

The next useful theoretical question is therefore narrower than the original
straightening lemma: characterize, in the idempotent recollement for
`e_M+e_Q` and `e_M+e_L`, when the corner module `(e_M+e_L)Gamma` has amplitude
one.  A one-vertex change-of-corner exact sequence or Schur-complement formula
could decide legality without recomputing all relative resolutions.  Only
after that should one seek a marked acyclic matching on the legal graph.

## Proposed ledger changes

- Add the proved corner-amplitude criterion (0.1)--(0.2) as the exact
  characterization of the hereditary locus used by active-defect exchange.
- Correct the HRS bookkeeping: the swap removes `S_(tau L)` and adds `S_Z`;
  heredity requires replacement of old null-homotopies as well as vanishing
  of the new sector.
- Record the lollipop obstruction: for source `R={4,5}` and fixed missing
  `L=4`, both active choices fail heredity, while the alternative `L=5`
  has one legal active swap.
- Record the commutative-square obstruction after the coordinator pairs the
  permanent computation: active-plus-hereditary exchange is nonconfluent,
  with source `{7,10}` reaching distinct sinks `{1,3}` and `{3,10}`.
- Keep the active-defect route open, but replace generic heredity preservation
  and automatic confluence by the one-vertex corner-amplitude problem plus a
  separately marked matching/ownership problem.
