# The full defect functor remembers the pointing; its faithful quotient loses one syzygy flag

Date: 2026-08-25T13:17:32+09:00
Agent: codex

## Purpose

The current route asked whether the reduced action graph of `K_ξ` contains
the binary defect functional of the pointed radical. There are two different
objects:

1. the full functor `K_ξ` on `mod B`;
2. the faithful action obtained after quotienting `mod B` by `Ann(K_ξ)`.

The full functor does remember the pointed extension: it is recovered from a
minimal projective presentation. The faithful quotient is not
presentation-conservative. It loses exactly an annihilator subfunctor in the
first syzygy. This note proves both assertions and identifies the precise
extra flag that a basis theorem must retain.

## Minimal presentations recover pointed extensions

Let `𝒞` be a finite Hom-finite Krull–Schmidt `k`-category. Write
`fp(𝒞)` for the category of finitely presented covariant functors
`𝒞→mod k`. Its finitely generated projectives are direct sums of
representables `𝒞(X,-)`.

Let

`0→t→^i E→^p Ω→0`

be a short exact sequence in `𝒞=mod B`, and put

`K(X)=im(Hom_B(E,X)→Hom_B(t,X))`.

Applying `Hom_B(-,X)` gives an exact projective presentation

`0→Hom_B(Ω,-)→^{p*}Hom_B(E,-)→K→0`.                       `(53.1)`

### Proposition 53 — Presentation completeness

The full functor `K` determines, up to isomorphism, the sequence `(53.1)`
after cancellation of split identity summands. Equivalently, it determines
the pointed short exact sequence

`0→t→E_min→Ω_min→0`

obtained from `0→t→E→Ω→0` by deleting direct summands on which `p` is an
isomorphism. In particular, the full functor `K_ξ` determines the minimal
pointed extension up to automorphisms of its three terms. When `t` is simple,
it therefore determines the projective class `[ξ]`; together with the fixed
syzygy `Ω=Ω¹_B(s)`, it determines the original class up to the scalar change
corresponding to rescaling the socle generator.

#### Proof

The functor category `fp(𝒞)` is equivalent to the category of finite modules
over the finite-dimensional endomorphism algebra of an additive generator of
`𝒞`. It therefore has projective covers, unique up to isomorphism.

Take the projective cover `P₀→K`, then the projective cover `P₁→ker(P₀→K)`.
This produces a minimal projective presentation, unique up to a commuting
isomorphism. By Yoneda, write

`P₀≅Hom_B(E_min,-)`,  `P₁≅Hom_B(Ω_min,-)`.

The natural transformation `P₁→P₀` corresponds uniquely to a morphism

`p_min:E_min→Ω_min`.

Starting from `(53.1)`, the ordinary cancellation of an isomorphism component
of `p` removes the same representable summand from both projectives. Repeating
this gives the unique minimal presentation above. Conversely, every cancelled
component is a split summand

`U→^1 U`

of `p`; it is disjoint from `ker p=t`. Hence

`t≅ker p_min`,

and the inclusion of this kernel recovers the pointed short exact sequence up
to isomorphism. For `K_ξ`, an automorphism of the simple kernel rescales the
extension class, while cancelled summands carry the zero component. This
gives exactly the asserted projective class and, once the prescribed `Ω` is
restored, the original extension orbit. ∎

Thus the earlier concern that `K_ξ` might forget the pointing is false for
the **full functor**. The loss occurs only in the faithful quotient used by
the action-basis theorem.

## The exact annihilator loss

Let `M:𝒞→mod k` be any finite-dimensional module and put

`I=Ann(M)`,  `𝒞̄=𝒞/I`.

Choose a spectroid of indecomposable objects of `𝒞` and a vector-space basis
`𝔐_x` of every `M(x)` on that spectroid. Form the based free
evaluation functor

`P_𝒞=⊕_{x∈𝒞,,m∈𝔐_x} 𝒞(x,-)`

and the natural epimorphism

`ε_𝒞:P_𝒞→M`,  `f in the (x,m)-summand ↦ M(f)m`.

Let `L_𝒞=ker ε_𝒞`. Define

`P_I=⊕_{x,m} I(x,-)⊂P_𝒞`.

Since every element of `I` acts as zero, `P_I⊂L_𝒞`. The quotient is the
corresponding free evaluation functor

`P_𝒞/P_I≅P_𝒞̄`

for the faithful `𝒞̄`-module `M`.

### Proposition 54 — Annihilator-syzygy exact sequence

There is a natural short exact sequence

`0→P_I→L_𝒞→L_𝒞̄→0`,                              `(54.1)`

where `L_𝒞̄=ker(P_𝒞̄→M)`.

#### Proof

The evaluation `ε_𝒞` kills `P_I` and hence factors through `P_𝒞̄`. The
induced map is exactly the quotient evaluation `ε_𝒞̄`. Therefore

`L_𝒞/P_I = ker(P_𝒞/P_I→M)=ker(P_𝒞̄→M)=L_𝒞̄`,

which is `(54.1)`. ∎

This is the exact information lost upon making an action faithful. The
ordinary action-basis theorem describes `M` over `𝒞̄`; it does not choose a
coordinate lift of `L_𝒞̄` through the subfunctor `P_I`.

## The annihilator is a trace-killing ideal

For `M=K_ξ`, there is a concrete module-theoretic description of `I`. Define
the **extendable `t`-trace** of a `B`-module `X` by

`T_ξ(X)=Σ_{f∈K_ξ(X)} im f ⊂ soc X`.

It is a semisimple submodule all of whose simple summands are isomorphic to
`t`.

### Proposition 55 — Trace realization of the faithful quotient

For every `B`-module `X`, evaluation induces a natural isomorphism

`K_ξ(X)⊗_k t ≅ T_ξ(X)`.

Every morphism `a:X→Y` restricts to a map

`T_ξ(a):T_ξ(X)→T_ξ(Y)`

which corresponds under this isomorphism to `K_ξ(a)⊗1_t`. Consequently

`Ann(K_ξ)(X,Y)={a:X→Y | a(T_ξ(X))=0}`.                 `(55.1)`

Thus `(mod B)/Ann(K_ξ)` is precisely the image category of the restriction
action on the extendable traces.

#### Proof

Because `B` is basic over an algebraically closed field, `t` is absolutely
simple and its isotypic part in every socle is a direct sum of copies of `t`.
Under the standard identification

`Hom_B(t,t^r)⊗_k t ≅ t^r`,

evaluation identifies every vector subspace of `Hom_B(t,X)` with the
corresponding `t`-isotypic submodule. Applied to `K_ξ(X)`, this gives the
first assertion and the definition of `T_ξ(X)`.

Naturality of `K_ξ` says that `af∈K_ξ(Y)` whenever `f∈K_ξ(X)`. Therefore
`a` maps the trace of `X` into the trace of `Y`, and evaluation gives the
displayed compatibility with `K_ξ(a)`. Finally,

`K_ξ(a)=0 ⇔ af=0 for every f∈K_ξ(X) ⇔ a(T_ξ(X))=0`,

which is `(55.1)`. ∎

The Roiter–Sergeichuk basis therefore chooses partial-permutation bases for
the restriction maps between the `T_ξ(X)`. The missing annihilator lift is
exactly the choice of representatives of those restriction maps in the full
spaces `Hom_B(X,Y)`, compatible with composition and with the minimal
presentation of Proposition 53.

## What a multiplicative action basis does provide

Assume bases of the morphism spaces of `𝒞̄` and the vector spaces `M(x)` have
been chosen so that every basis morphism sends a module basis vector to zero
or to a module basis vector. At an object `y`, the free evaluation space
`P_𝒞̄(y)` has basis vectors

`[b|m]`,  with `b:x→y` a morphism-basis element and `m∈𝔐_x`.

The identity columns `[1_y|n]`, `n∈𝔐_y`, map bijectively onto the basis of
`M(y)`.

### Proposition 56 — Pointwise zero/collision syzygies

For every object `y`, `L_𝒞̄(y)` has the following basis:

- `[b|m]` when `M(b)m=0`;
- `[b|m]-[1_y|n]` when `M(b)m=n∈𝔐_y`;

where in both cases `b` ranges over the nonidentity morphism-basis elements.

If the morphism basis is also normed under category composition, then a basis
morphism acts on these syzygy vectors by zero, by a signed single basis
vector, or by the difference of two basis vectors.

#### Proof

Relative to the displayed bases, every column of `ε_𝒞̄(y)` is zero or a
standard basis vector. The identity columns give one fixed pivot column for
each output basis vector. Subtracting the appropriate pivot from every other
nonzero column, and retaining each zero column, gives the stated kernel basis.

Now suppose the category basis is normed and let `c:y→z` be a basis
morphism. A zero generator `[b|m]` goes to zero or to `[cb|m]`; in the latter
case `M(cb)m=M(c)M(b)m=0`, so this is again a zero generator.

For a collision generator with `M(b)m=n`, its image is

`[cb|m]-[c|n]`.

If `cb=0`, associativity gives `M(c)n=0`, so this is the negative of a zero
generator. If `cb=d≠0` and the common output is `q`, then

`[d|m]-[c|n]`

is the difference of

`[d|m]-[1_z|q]` and `[c|n]-[1_z|q]`.

The identity cases are tautological. This proves the final assertion. ∎

The pointwise kernel therefore has exactly the same zero/collision geometry
as the binary multiplication kernel in Proposition 51. What is not supplied
is a lift through `(54.1)` which is simultaneously compatible with category
composition and with cancellation to the minimal presentation. As a bare
vector-space problem the lift is immediate: choose representatives of the
quotient morphism basis and adjoin any basis of the annihilator. Since the
annihilator acts by zero, the same column reduction gives zero/collision
bases upstairs. The hard condition is functorial multiplicativity, not linear
splitting.

## The annihilator has finite radical depth

Discard the indecomposable objects `X` with `K_ξ(X)=0`, whose identities lie
in the annihilator, and let `𝒞⁺` be a spectroid of the remaining support.
Write `R=rad 𝒞⁺` and `I=Ann(K_ξ)|_{𝒞⁺}`.

### Proposition 57 — Nilpotent trace-killing filtration

The ideal `I` is contained in `R` and is therefore nilpotent. More precisely,
for

`I_r=I∩R^r`

there is a finite filtration

`I=I₁⊇I₂⊇⋯⊇I_N=0`

such that

`R I_r+I_r R⊂I_{r+1}`.                              `(57.1)`

Consequently every layer `I_r/I_{r+1}` is a semisimple bimodule over
`𝒞⁺/R`; over the present algebraically closed field it is simply a direct sum
of endpoint `k`-spaces.

#### Proof

For an indecomposable support object `X`, an endomorphism in `I(X,X)` cannot
be invertible: an invertible endomorphism induces an invertible, hence
nonzero, map on `K_ξ(X)`. Since `End(X)` is local, `I(X,X)` lies in its
radical. Every morphism between two distinct objects of a spectroid is
radical. Hence `I⊂R`.

The radical of a finite Hom-finite spectroid is the block radical of a
finite-dimensional algebra and is nilpotent, say `R^N=0`. This gives the
finite filtration. Because `I` and every `R^r` are ideals,

`R(I∩R^r)+(I∩R^r)R⊂I∩R^{r+1}`,

which is `(57.1)`. The radical therefore acts trivially on both sides of each
successive quotient, proving semisimplicity. ∎

Choose representatives of the quotient action basis and bases of all layers
`I_r/I_{r+1}`. Their union is a basis of every full morphism space. The
composition problem then separates cleanly. Modulo `I`, the only possible
defect is the reduced rank-two/two-prime defect already isolated in the
action-basis theorem. Once that quotient defect is closed—automatically on
the endpoint-chain subcategories of claim 4—products of quotient
representatives acquire only corrections in `I₁`. Multiplication of an
`r`th-layer correction by a radical morphism moves it into `I_{r+1}`.
Thus the new annihilator part of every composition defect is triangular in a
finite filtration. At the last nonzero layer it is a socle-valued binary
functional of the same form as Proposition 51, now possibly with several
endpoint coordinates.

## The minimal projective cover has one marked vector per source

Let

`P₀=⊕_a Hom_B(E_a,-)→K_ξ`

be the minimal projective cover obtained from Proposition 53. Its generators
are vectors `v_a∈K_ξ(E_a)`; for the pointed extension they are the nonzero
components of the inclusion `t→E_min`.

### Proposition 58 — Square-free marked source reduction

The indecomposable modules `E_a` are pairwise nonisomorphic, and each source
occurs once. The class of `v_a` spans the top of `K_ξ` at `E_a`. Moreover, a
triangular module basis may be chosen with `v_a` as its first vector.

For any multiplicative action basis on the faithful quotient, the quotient
first syzygy of this minimal cover is therefore generated pointwise by zero
columns and collisions among the images of one marked vector at each source.

#### Proof

The multiplicity of `Hom_B(X,-)` in a minimal projective cover is the
dimension of the functor top

`K_ξ(X) / Σ_{f:Y→X\ radical} im K_ξ(f)`.

This quotient is a quotient of the local top

`K_ξ(X)/(rad End_B(X))K_ξ(X)`.

By finite spacing and claim 2, `K_ξ(X)` is uniserial over the local ring
`End_B(X)`, so its local top has dimension at most one. Every projective-cover
multiplicity is therefore at most one. Minimality says that the generator
`v_a` has nonzero functor-top class, so it spans that top.

Take any multiplicative action basis and let `m_a` be its top vector at
`E_a`. Both `m_a` and `v_a` generate the same uniserial
`End_B(E_a)`-module. Hence `v_a=u_a m_a` for a unit
`u_a∈End_B(E_a)`. Transport the bases by these object automorphisms: replace
the module basis at an object `X` by `u_X` times that basis and replace every
morphism basis element `f:X→Y` by

`u_Y f u_X⁻¹`,

taking `u_X=1` away from the marked sources. All action matrices and all
composition constants are unchanged, while the top vector at `E_a` becomes
exactly `v_a`. The sources are distinct, so these choices do not conflict.
Proposition 56 applied only to these marked projective-cover columns gives
the last assertion. ∎

This removes the large free presentation from the actual theorem. The
annihilator-aware lift needs to control only finitely many marked source rows,
one for each distinct summand of `E_min`, through the nilpotent filtration of
Proposition 57.

## A minimal warning example

Take the one-object category with endomorphism algebra

`R=k[ε]/(ε²)`

and its simple module `M=k`, on which `ε` acts by zero. Then

`I=Ann(M)=(ε)` and `R/I=k`.

Over the faithful quotient, the free evaluation `k→k` is an isomorphism and
its first syzygy is zero. Over the full category, the evaluation `R→k` has
kernel `(ε)`, and the minimal projective presentation contains multiplication
by `ε`. Thus passing to the faithful quotient erases a genuine presentation
relation even in this smallest representation-finite example.

## Consequence for the normalization campaign

Apply the propositions to `M=K_ξ` and `𝒞=mod B`.

- Proposition 53 says that the full functor determines the pointed radical up
  to the harmless scalar change of its simple kernel, and hence determines
  the projective binary defect functional `[φ]` after a normed basis of `B`
  is chosen.
- The Roiter–Sergeichuk theorem supplies a reduced multiplicative action basis
  only after passage to `𝒞̄=𝒞/Ann(K_ξ)`.
- Proposition 56 gives a zero/collision basis for the quotient first syzygy.
- Proposition 54 says that recovering the pointed radical requires lifting
  that basis through the annihilator subfunctor `P_I` and then minimalizing
  the presentation.

The correct next theorem is therefore not “read `φ` from the reduced action
graph.” It is the following flagged strengthening:

> **Annihilator-aware presentation theorem.** For the factorization
> annihilator of a representation-finite minimal socle extension, the
> zero/collision basis of the faithful quotient syzygy lifts, compatibly with
> composition, through `(54.1)` to a presentation whose minimalization gives the binary `0/1`
> functional of Proposition 51, except for the isolated characteristic-two
> loop-square fold.

This is the same formal obstruction as the nonfaithful source-extension
problem: in both cases the action theorem solves a faithful quotient and the
remaining task is to lift a chosen coordinate basis through its annihilator.
The two routes should henceforth be treated as one flagged ideal-lifting
problem.

## Literature boundary

Gabriel–Roiter §4.12 formulates constrained space bunches and a reduction
algorithm, while Roiter–Sergeichuk proves the ordinary faithful
multiplicative-action theorem. A focused local and public search did not
identify a theorem asserting the annihilator-aware presentation lift above.
This negative search is not evidence that none exists; it records only why
the flagged lift remains a campaign theorem rather than a cited input.

## Canonical implications

- The full functor `K_ξ` is a complete invariant of the minimal pointing up to
  its intrinsic socle rescaling; no new invariant is needed.
- The faithful action graph alone is insufficient: it omits exactly the
  annihilator subfunctor in `(54.1)`.
- The annihilator is intrinsically the ideal of maps killing the extendable
  `t`-trace, so the lift can be phrased as a relative trace-representative
  problem.
- On nonzero support the annihilator is radical and nilpotent, with semisimple
  successive layers; every composition defect can be treated by finite
  radical-depth induction.
- The minimal projective cover has distinct sources and only one marked top
  vector at each source.
- The minimal-socle and nonfaithful-source gates are instances of one
  annihilator-aware syzygy-lifting problem.
- Any computational attack must retain the full presentation and annihilator
  flag, not only the faithful quotient's rank-two matrices.
