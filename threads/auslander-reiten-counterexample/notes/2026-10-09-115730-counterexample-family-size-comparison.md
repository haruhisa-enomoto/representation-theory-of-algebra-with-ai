# Sizes across the ARC and Tachikawa counterexample family

Date: 2026-10-09T11:57:30+09:00
Agent: /root
Status: proved/agent, using the previously recorded construction and transfers; not independently audited or owner-checked

## Scope and comparison

The owner requested comparison of all recorded counterexamples belonging to
the OpenAI ARC/Tachikawa families, excluding the separate little-finitistic-
dimension construction. This note compares the seed, the current rational
ARC/Tachikawa constructions, and their recorded homological transfers.
It does not assert a global minimum or conduct a new literature census.
All numerical bounds below are over Q with q=2. The existence theorems over
every field containing an element of infinite multiplicative order retain
their previous scope; these numerical bounds are not asserted uniformly
over that entire scope.

The comparison assumes familiarity with finite-dimensional algebras,
projective and injective modules, and Ext. Modules are finite left modules
unless a right module is explicitly specified. D is Q-linear duality.

Use the [current bounded construction](2026-10-09-095909-bounded-tachikawa-algebras.md).
Its ARC algebra is Lambda=[[E,0],[F,E]], of dimension 30448. Its raw ARC
module Z has dimension 164; removing projective summands gives the
nonprojective indecomposable Z_0. Put

    G=Lambda⊕Z_0,
    H=End_Lambda(G)^op,
    A=Lambda⋉D Lambda,
    M=A⊗_Lambda Z_0,
    Gamma=End_A(A⊕M)^op.

The existing proof makes M indecomposable. All of Lambda, H, A and Gamma
are split basic. Here H is a direct ARC transfer, while Gamma is the
previously specified Tachikawa I transfer.

| Algebra | Dimension | Simple types | Gabriel arrows |
|---|---:|---:|---:|
| Seed C | 10 | 2 | 3 |
| ARC algebra Lambda | 30448 | 8 | 59 |
| Direct endomorphism algebra H | at most 35212 | 9 | not counted |
| Self-orthogonal tau-tilting transfer L | at most 35216 | 11 | arrows(H)+2 |
| Symmetric algebra A | 60896 | 8 | between 83 and 89 |
| Tachikawa I algebra Gamma | at most 71193 | 9 | not counted |

The upper bounds for H and L follow below by applying already recorded
transfers before the symmetric trivial extension. Their large matrices
have not been materialized. Exact dimensions of Lambda and A and the
upper bound for Gamma are inherited from the bounded construction.

## 1. Small pathologies already present in the seed

The [seed proof](2026-10-07-202606-signed-seed-and-lifting-obstruction.md),
Sections 1–2, gives a one-dimensional left f-simple s with

    pd_C s=infinity,
    Ext_C^i(s,s)=0 for i>0,
    Ext_C^i(s,C)=Q for i=2 and zero otherwise,
    id_C C=id_(C^op) C=2.

Infinite projective dimension follows because the displayed infinite
projective resolution is minimal and has a nonzero projective in every
degree. Thus C itself refutes the assertion that a self-orthogonal module
over an Iwanaga–Gorenstein algebra has finite projective dimension (IGSO).
It also refutes numerical generalized ARC: the Ext groups against s⊕C
vanish in degrees greater than two, but pd s is infinite.

Its explicit quiver has x:e→e, u:e→f and t:f→e, with traversal-order
relations

    x²=0,    utu=3xu,    tut=6tx.

The [tensor-first note](2026-10-09-094049-tensor-first-tachikawa-core.md),
Section 1, identifies this ten-dimensional presentation. Neither failure
supplies an ARC or Tachikawa II witness: the nonzero Ext_C²(s,C) prevents
this pair from being an ARC counterexample. The intermediate 20-dimensional
twisted trivial extension and 200-dimensional core are likewise not the
recorded ARC or Tachikawa witnesses.

## 2. Several conjectures fail already on Lambda

The inherited proof gives Ext_Lambda^{>0}(Z_0,Z_0⊕Lambda)=0 and
Gorenstein-projectivity of the nonprojective Z_0. Thus G is a
self-orthogonal generator with nine summand types over an algebra with
eight simple types. Its split Lambda-coresolution shows that G is
Wakamatsu tilting. Consequently Lambda refutes:

- ARC and the Gorenstein-projective conjecture;
- Boundedness without a finite-projective-dimension condition;
- the module formulation of Proj=Inj, namely the summand-count assertion
  for Wakamatsu tilting modules;
- maximal self-orthogonality and its projectively Wakamatsu restriction,
  since the regular module has the proper self-orthogonal enlargement G;
- the quasi-generator conjecture, already at a self-orthogonal
  zero-quasi-generator G which is not projective.

The singular-presilting conjecture also fails on Lambda: the nonzero
Gorenstein-projective object Z_0 has no positive self-Hom in the
singularity category. This is the recorded fixed-algebra GPC/SPC
comparison, with its hypotheses supplied here.

Lambda is 1-Iwanaga–Gorenstein. Here is the needed short justification.
For a triangular algebra with self-injective diagonal E and side-projective
F, the components of each indecomposable injective are E-projective.
For the upper component of an injective of the second kind, use
Hom_E(F,DE)=DF and right projectivity of F. Every triangular module
(U,V,a) with projective E-components has a projective presentation

    0→(0,F⊗U)→(U,F⊗U,id)⊕(0,V)→(U,V,a)→0.

Thus injectives have projective dimension at most one. The same argument
on the opposite algebra bounds both regular injective dimensions by one.
Lambda is not self-injective: F is nonzero on every primitive projective,
so a module (U,0) with nonzero indecomposable projective U is injective
but not projective. Both injective dimensions are therefore one.

It follows that the same G refutes IGWTC, the assertion that Wakamatsu
tilting modules over Iwanaga–Gorenstein algebras are tilting. Its
nonprojective Gorenstein-projective summand has infinite projective
dimension. It also supplies Enomoto's Conjecture 4.11 counterexample:
take U=Lambda and T=G. A complete projective resolution gives the proper
add(U)-coresolution of T, while U belongs to add(T) and hence admits the
required proper add(T)-resolution. U is tilting and T is not.

The exact-category Proj=Inj equality and ENO-005 fail over the same
ambient Lambda. In the extension- and summand-closed category

    E_G={X: Ext_Lambda^{>0}(G,X)=0},

surjective right add(G)-approximations have kernels in E_G. Its
Ext-projectives are exactly add(G). Embeddings into ambient injectives
have cokernels in E_G by dimension shifting, and its Ext-injectives are
exactly add(D Lambda). Thus there are nine projective types and eight
injective types, and both finite generators/cogenerators exist.

None of these arguments refutes finite-pd Boundedness: the extra
self-orthogonal summand has infinite projective dimension.

## 3. A smaller endomorphism receiver for Wakamatsu and Nakayama variants

The bounded-construction note proves

    dim Z=164,
    dim Hom_Lambda(Z,Lambda)=4572,
    dim End_Lambda(Z)≤28.

Replacing Z by its direct summand Z_0 cannot increase these Hom
dimensions. Hence

    dim H≤30448+164+4572+28=35212.

There are nine simple types because G has the eight distinct projective
summands and Z_0, whose endomorphism residue field is Q.

For the direct Wakamatsu transfer, use
[the recorded generator construction](../../homological-implications/notes/2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md),
Section 5, with module sides reversed. It makes G a projective Wakamatsu
tilting RIGHT H-module with eight summand types. In particular it is not
tilting. This refutes WTC and its pd=0, pd≤1 and completable restrictions,
and finite-pd Proj=Inj, over H. The module is a summand of the regular
module's additive closure, so the tilting-completion hypothesis is satisfied.

For a direct standard-left GNC/SNC witness, apply Hom_Lambda(G,-) to an
injective resolution of G. Self-orthogonality makes this an injective
resolution of the regular left H-module. Its terms are in add(DG):
Hom_Lambda(G,D Lambda)=DG, and DG is H-injective because G is a
projective right H-module. Exactly eight injective types are available
in add(DG), whereas H has nine. The simple socle S of the omitted
indecomposable injective satisfies

    S≠0,    dim S=1,    Ext_H^i(S,H)=0 for every i≥0.

This is a GNC and SNC counterexample on H itself. Their dual formulations
use H^op and keep all size counts. The recorded fixed-algebra,
opposite-side tilting-complement implication also gives failure of
finiteness of projective almost-complete tilting complements, hence of
general almost-complete tilting complements, over H on the appropriate
side. This uses the field-preserving complement result recorded in
homological-implications:26 and 82; it does not give an expanded list of
all the complements.

H is not asserted to have infinite dominant dimension or to refute
Tachikawa I. Those require the separate Gamma construction below.

## 4. The tau-tilting and idempotent transfers

Apply the [two-added-vertex transfer](../../homological-implications/notes/2026-09-16-185647-artin-base-strong-nakayama-tau-tilting-transfer.md)
to the left H-module S above. Its algebra is

    L=[[H,S,0],[0,Q,Q],[0,0,Q]],

where the product through the two off-diagonal displayed blocks is zero.
It has dimension dim H+4≤35216 and eleven simple types. The recorded
module is self-orthogonal and tau-tilting with a nonzero square-zero
annihilator, so it is not 1-tilting. Since S is simple, this construction
adds exactly two arrows to the Gabriel quiver of H. No count of the
arrows of H is available.

Idempotent Nakayama has a presentation caveat. Its standard Wedderburn
context requires a full complementary idempotent, so one cannot simply
label the basic H and its Z_0 vertex as such a context. An explicit
receiver is

    K=End_Lambda(Lambda⊕G)^op.

Let e select the first Lambda summand. Its complement selects the
generator G and is full. The quotient K/KeK is
End_Lambda(Z_0)/[add Lambda], up to opposite, and the inherited complete
self-Ext calculation identifies it with Q. Under the Morita equivalence
between K and H it is the simple S from Section 3. Thus all its regular
Ext groups, including degree zero, vanish. This supplies exactly the
Wedderburn context in
[the recorded INC formulation](../../homological-implications/notes/2026-07-21-062422-idempotent-and-yamagata-branches.md).
Its dimension satisfies

    dim K≤4·30448+2·164+2·4572+28=131292.

K has nine simple types but is not basic: the displayed generator has
seventeen indecomposable summands, with repeated projectives. Its basic
Morita representative is H; forgetting the repeated summands also loses
the displayed full-complement idempotent context. These are bounds for
the stated construction, not optimized bounds for INC contexts.

## 5. Conjectures requiring the symmetric and dominant-dimension receivers

The existing A=Lambda⋉D Lambda has dimension 60896, eight simple types,
and a nonprojective self-orthogonal module M of dimension at most 4736.
This is the smallest recorded rational Tachikawa II construction in
this thread. It also refutes ARC/GPC and the numerical/maximality
statements above within the smaller class of symmetric algebras.

The existing Gamma has dimension at most 71193 and nine simple types.
It is nonselfinjective with infinite dominant dimension and satisfies
Ext_Gamma^{>0}(D Gamma,Gamma)=0. Consequently it refutes Tachikawa I,
ordinary Nakayama, Auslander–Gorenstein, the weaker finite-pd-injective-
terms assertion, and the quantitative Yamagata bound. For Yamagata one
may take a nonselfinjective block without increasing either size bound.
The same example defeats every finite-stage Auslander–Gorenstein test.

It also refutes the Gorenstein bimodule conjecture and the all-n
torsion-free Auslander–Reiten-sequence conjecture, by the recorded
fixed-algebra equivalence with NC(Gamma) or TC1(Gamma), both of which
fail. These are homological-implications:12, and do not require a new
algebra. The previously recorded projective-injective Wakamatsu
counterexample remains available on Gamma; Section 3 is smaller when
projective-injectivity of the Wakamatsu module is not required.

The [external consequence inventory](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)
also records universal delooping/derived-delooping consequences. The
later [structure thread](../../homological-counterexample-structure/LEDGER.md)
records derived and relative-category consequences. No separately
optimized bound quivers for all these transfers are counted here.
In particular a universal equivalence alone does not assign the input
algebra's dimension to its output. The mirror-reflective stratifying-
ideal application retains its recorded independent-audit gap.

## 6. Arrow counts

The core E has thirteen arrows. The
[projective-cancellation note](2026-10-09-105849-tachikawa-ii-minimality-obstructions.md),
Section 5, gives the E-bimodule top multiplicity matrix of F:

    T=[[5,2,2,1],[2,3,1,2],[2,1,3,2],[1,2,2,2]].

Its entries sum to 33. Since
rad Lambda=[[rad E,0],[F,rad E]], the off-diagonal part of its radical
modulo radical square is F/(rad E·F+F·rad E). Thus Lambda has
2·13+33=59 arrows.

For any split basic algebra B, the extra arrows in B⋉DB are dual to
the two-sided socle of B: the additional radical quotient is
DB/(rad B·DB+DB·rad B). For Lambda, the diagonal contributions to its
two-sided socle vanish. Indeed F is faithful on both E-sides, because
each indecomposable projective occurs with positive multiplicity on
each side. The two-sided socle is therefore the E-bimodule socle of F.

The same cancellation note gives that socle's multiplicity matrix as

    [[2,1,1,1],[1,2,1,2],[1,1,2,2],[1,2,2,0]]
      +diag(2−r_1,2−r_2,2−r_3,2−r_4),

where 0≤(r_1,r_2,r_3,r_4)≤(1,2,2,1) componentwise. Its dimension is
30−sum r_i, between 24 and 30. Thus A has between 83 and 89 arrows.
This is a bound, not a determination of the selected lifts' ranks.

The relations of Lambda and A remain specified by the finite indexed
matrix construction. Their full expanded lists and minimal numbers of
relations have not been calculated. Endomorphism transfers can change
which maps are irreducible; the arrow counts of H and Gamma cannot be
inferred just by adjoining a vertex to the old quiver.

## Canonical implications

The smallest recorded actual ARC/GPC algebra in the current rational
construction is Lambda of dimension 30448, with 59 arrows. Several
numerical, maximality and Wakamatsu-over-Gorenstein consequences already
occur there. Direct transfer to H improves the available WTC and GNC/SNC
bounds to 35212, and the tau-tilting bound to 35216. Tachikawa II remains
60896; Tachikawa I remains bounded by 71193. The ten-dimensional seed
already supplies the weaker IGSO and numerical-GARC failures.

This is a size comparison and application of recorded mechanisms, not a
new minimization campaign or a minimum theorem. No GAP or new module
computation was run, no new data/ output was produced, and no manuscript
was edited. The inherited finite Python QPA certificates retain exactly
their recorded scope.
