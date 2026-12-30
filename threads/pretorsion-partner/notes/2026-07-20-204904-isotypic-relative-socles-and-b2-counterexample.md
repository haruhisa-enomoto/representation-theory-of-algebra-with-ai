Date: 2026-07-20 20:49:04 JST
Agent: codex
Type: correction, proof, and certified counterexample
Strand: fixed-half AR-seed geometry

# Isotypic relative socles and the nonsplit `B₂` counterexample

## Correction

The final open-status sentence in
`2026-07-20-201923-ar-seed-circuits-and-relative-socles.md` is too broad.
The exact common-kernel criterion is indeed formally weaker than simple
relative socles, and that strictness is realizable over an arbitrary base
field.  Thus

```text
fixed-T distributive
⇒ every soc r_W(X) simple
```

is **refuted** in general.

What remains true is a sharp positive replacement:

```text
fixed-T distributive
⇒ every soc r_W(X) is isotypic.                      (0.1)
```

The counterexample realizes exactly the remaining multiplicity obstruction.
It is a nonsplit `F₄/F₂` species with four indecomposables, in which
`soc r_W(P)=S₂²` but the fixed-half lattice is distributive.  Two quotient
coordinates separating the two socle lines have the same indecomposable seed
type, so they form a cone, not a junction.

The `2,108/2,108` agreement in the stored census remains correct in its stated
split `GF(2)` scope.  It is no longer evidence for an unrestricted converse;
it points instead to a possible split-field refinement, which is not settled
here.

## 1. Cone restriction

Retain the notation of claim 60:

```text
T=Gen M,
W=t_T(τM),
B=ind(T∩Cogen W),
E=ind T\B,
R_X=r_W(X).
```

Suppose `X,Y∈E` and `X≼_T Y`.  By definition there is a monomorphism

```text
h:X→W^a⊕Y^b.                                        (1.1)
```

Every `W`-coordinate of `h` kills `R_X`.  If `f:X→Y` is a `Y`-coordinate and
`g:Y→W` is arbitrary, then `gf:X→W` also kills `R_X`; hence

```text
f(R_X)⊆r_W(Y)=R_Y.
```

Restriction of (1.1) therefore gives a monomorphism

```text
R_X→R_Y^b.                                          (1.2)
```

In particular, every simple isomorphism type occurring in `soc R_X` also
occurs in `soc R_Y`:

```text
supp_simp soc R_X ⊆ supp_simp soc R_Y.              (1.3)
```

There is deliberately no multiplicity inequality in (1.3), because the
power `b` is unrestricted.

## 2. Distributivity forces isotypicity

Assume the natural fixed-`T` partner lattice is distributive.  Suppose
`soc R_X` contains two nonisomorphic simple types.  It is then nonsimple, so
claim 60's proper-quotient dichotomy, with junctions excluded, gives an
indecomposable proper quotient `Y∈E` such that

```text
X≺_T Y,
length Y<length X.                                  (2.1)
```

By (1.3), `soc R_Y` still contains both simple types and is nonsimple.  Apply
(2.1) again.  Iteration preserves both types while strictly decreasing
positive composition length, which is impossible.  This proves (0.1).

Consequently, the simple-relative-socle converse is valid under the local
squarefreeness hypothesis

```text
every soc r_W(X) has no repeated simple summand.     (2.2)
```

Indeed, an isotypic squarefree nonzero semisimple module is simple.  The dual
argument shows that a distributive fixed-second-half lattice has isotypic
relative tops `top(X/t_V(X))`; squarefree relative tops make the dual simple-top
criterion necessary and sufficient.

For `T=mod A`, so `W=0`, implication (0.1) specializes to a known result of
Apolonia Gottwald: in an abelian length category with distributive lattice of
subobject-closed subcategories, every indecomposable has socle `S^m` for one
simple `S`.  See *The Lattice of Subobject Closed Subcategories and Colocal
Type*, arXiv:1710.06027v3, source
`references/items/arxiv/1710.06027v3/source/arxiv-source.tex`, label
`LemSoc`, lines 422--436.  The argument above is the relative-AR-base version.

## 3. The nonsplit `B₂` algebra

Let

```text
k=F₂,
K=F₄,
```

and take the five-dimensional triangular `k`-algebra

```text
    [ K  K ]
A = [ 0  k ],                                        (3.1)
```

where the upper-right `K` has its natural `(K,k)`-bimodule structure.  Work
with finite-dimensional right `A`-modules.  Such a module is equivalently a
triple

```text
(X,Y,f),                                             (3.2)
```

where `X` is a right `K`-space, `Y` is a right `k`-space, and

```text
f:X⊗_K K≅X→Y
```

is `k`-linear.  Morphisms are pairs of component maps commuting with `f`.

Choose a nonzero `k`-linear functional `ℓ:K→k`.  The indecomposable modules
are exactly

```text
S₁=(K,0,0),
S₂=(0,k,0),
Q =(K,k,ℓ),
P =(K,K,id).                                         (3.3)
```

### Completeness of the list

Start with any `k`-linear map `f:K^n→Y`.

1. A complement of `im f` in `Y` splits off copies of `S₂`.
2. A maximal `K`-subspace of `ker f`, together with a `K`-complement in
   `K^n`, splits off copies of `S₁`.
3. It remains to treat a surjection whose kernel `L` contains no nonzero
   `K`-line.

Choose `θ∈K\k`.  Then

```text
L∩θL=0:                                              (3.4)
```

otherwise `0≠v=θu` with `u,v∈L`, and the `k`-span of `u,v` is the `K`-line
`Ku⊆L`.  Hence every `k`-basis of `L` is `K`-linearly independent: after
writing coefficients in the basis `{1,θ}` of `K/k`, a nontrivial `K`-linear
relation would give a nonzero element of `L∩θL`.

Extend a `k`-basis of `L` to a `K`-basis of `K^n`.  Relative to that basis,
the quotient map decomposes into blocks

```text
K→K/k≅k
```

and identity blocks `K→K`.  These are respectively `Q` and `P`.  Thus (3.3)
is complete.  Direct endomorphism calculation gives

```text
End(S₁)=K,
End(S₂)=k,
End(Q)=k,
End(P)=K,                                            (3.5)
```

so all four listed modules are indecomposable and `A` is
representation-finite.  All nonzero functionals `K→k` give isomorphic copies
of `Q`, because multiplication by `K×` identifies their kernel lines.

## 4. The distributive Cogen geometry

Take

```text
T=mod A.
```

The indecomposable projectives are `P` and `S₂`, so the basic Gen-minimal
generator is `M=P⊕S₂`.  Therefore

```text
τM=0,
W=0,
Z₀=0,
r_W(X)=X.                                            (4.1)
```

The socles are

```text
soc S₁=S₁,
soc S₂=S₂,
soc Q=S₂,
soc P=S₂².                                           (4.2)
```

In particular, `soc r_W(P)` is not simple.

Nevertheless, `P` is cogenerated by the single indecomposable type `Q`.
Choose a `k`-basis `ℓ₁,ℓ₂` of `Hom_k(K,k)`.  There are `a₁,a₂∈K` with
`ℓ_i(x)=ℓ(a_i x)`.  The component maps

```text
at the K-vertex: x↦(a₁x,a₂x),
at the k-vertex: x↦(ℓ₁(x),ℓ₂(x))                    (4.3)
```

define a monomorphism

```text
P→Q².                                                (4.4)
```

The second component of (4.3) is an isomorphism of two-dimensional
`k`-spaces, and the first is injective.

Direct Hom calculations give the singleton Cogen closures

```text
cl(S₁)={S₁},
cl(S₂)={S₂},
cl(P) ={S₂,P},
cl(Q) ={S₂,P,Q}.                                     (4.5)
```

There are no additional collective dependencies.  The simple `S₁` occurs in
the socle of no other indecomposable.  The module `P` cannot embed into a
semisimple target.  Finally, no map from `Q` into a sum of `P,S₁,S₂` can be
monic: compatibility forces every component at the `k`-vertex to vanish.

Thus the seed order is

```text
S₂≺P≺Q,

S₁ isolated.                                         (4.6)
```

Every Cogen-closed set is an order ideal and conversely.  Hence

```text
L_S(A)≅Idl(chain₃ disjoint-union point),             (4.7)
```

an eight-element distributive lattice.  By claim 59, for `T=mod A` this is
exactly the natural fixed-`T` partner lattice.  Equations (4.2) and (4.7)
refute the unrestricted simple-relative-socle converse.

## 5. Why quotient descent collapses to a cone

Every simple submodule of `soc P=K_k` is a one-dimensional `k`-line `U⊆K`.
The quotient is

```text
P/U=(K,K/U,q_U)≅Q.                                  (5.1)
```

Indeed, choose `a∈K×` with `aU=k`; multiplication by `a` on `K` and its
induced map `K/U→K/k` give an isomorphism.  For distinct lines `U,V`, the
diagonal quotient map is monic:

```text
P→P/U⊕P/V≅Q².                                       (5.2)
```

Although (5.2) has two coordinate quotients, both have the same indecomposable
isomorphism type.  The minimal seed set is therefore the singleton `{Q}`:

```text
P≺_T Q,
length Q<length P.                                  (5.3)
```

This is precisely the multiplicity loss allowed by (1.2): `S₂²` embeds into
two copies of the simple socle of `Q`.  Rooted circuits use sets of seed
types, not coordinate multiplicities, so repeated `Q` coordinates produce a
cone rather than a junction.

## 6. Machine certificate and audit

The exact verifier

```text
bash tools/uv-run python experiments/pretorsion-partner/pretorsion_relative_socle_b2_counterexample.py
```

enumerates all component matrices over `F₂`, checks `F₄`-linearity and the
morphism square, and computes all Hom sets, endomorphism division tests,
socles, singleton closures, and closed sets.  It also verifies that the three
epimorphisms `P→Q` have the three distinct kernel lines in `S₂²` and that
every pair is jointly monic.  The machine-readable certificate is
`data/pretorsion-partner/pretorsion_relative_socle_b2_counterexample.json`.

The mathematical classification, closure calculation, and exact verifier
were independently audited by two agents, with no correction.  The
cone-restriction/isotypicity theorem was independently audited separately.

The counterexample is genuinely nonsplit: `End(S₁)=F₄` over `F₂`.  It does
not resolve whether simple relative socles are necessary for distributivity
for split representation-finite algebras, in particular over an
algebraically closed field.

## Canonical implications

- Add a new claim recording cone restriction, isotypicity, and the certified
  nonsplit counterexample.
- Correct claim 60 and the ledger: general necessity is refuted, while the
  split/algebraically-closed refinement remains unresolved.
- Retain the stored `2,108`-case agreement at exactly its verified split
  `GF(2)` scope.
