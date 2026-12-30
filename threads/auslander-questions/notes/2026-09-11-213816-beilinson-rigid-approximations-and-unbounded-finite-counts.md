# Beilinson rigid approximations and unbounded finite relative counts

Date: 2026-09-11T21:38:16+09:00
Agent: /root
Evidence: proved/agent, using the identified Beilinson equivalence and
the enough-projectives theorem. The full written argument was checked by
the constructing agent; no independent audit, owner verification or
publication-novelty certification is claimed.

## What this closes

The natural counterexample attempt is to take an infinite pairwise
Ext¹-orthogonal higher-preprojective family and enlarge its additive
closure until it is functorially finite, while keeping that family
relatively projective. For the ordinary complex Beilinson algebra of
the projective plane, this is impossible even if the enlargement is
allowed to contain arbitrary additional modules.

At the same time, one fixed 15-dimensional algebra has functorially finite
extension-closed subcategories with every positive finite number of
indecomposable relative projectives and injectives. Thus finiteness cannot
be proved by a bound depending only on the ambient algebra. Neither
statement resolves AUS-036.

## Conventions and the family

Work over C. On X=P² put T=O⊕O(1)⊕O(2), B=End_X(T), and A=B^op.
We regard finite right B-modules as finite left A-modules. This fixes the
side of every tensor and Hom below. A is the opposite of the standard
Beilinson quiver algebra: three vertices, three arrows between successive
vertices, and the commutativity relations between length-two paths.
It has dimension 3+3+3+6=15, three simples, and radical cube zero.

The tilting bundle gives mutually inverse equivalences

```text
Phi = RHom_X(T,-): Db(coh X) → Db(mod A),
Psi(N) = N_B ⊗_B^L T.
```

For m≥0 and a closed point x∈X define

```text
P_m = Hom_X(T,O(m)),
R_x = Hom_X(T,O_x).
```

These are modules, not complexes with additional cohomology.
Indeed H^q(P²,O(m-i))=0 for q>0, m≥0, 0≤i≤2, and a point sheaf
has no positive cohomology. The dimension vectors, with coordinates
indexed by O,O(1),O(2), are

```text
dim P_m = ((m+2)(m+1)/2, m(m+1)/2, m(m-1)/2),
dim R_x = (1,1,1).
```

In particular P_0,P_1,... are pairwise nonisomorphic indecomposables.
The equivalence and line-bundle cohomology give, for every a,b≥0,

```text
Ext_A^1(P_a,P_b) = H^1(P²,O(b-a)) = 0,
Hom_A(P_m,R_x) = Hom_X(O(m),O_x) = C.
```

These are the higher-preprojective modules, with twisting by O(3)
giving the inverse higher Nakayama translation. The argument below
uses the displayed definitions and does not depend on that terminology.

The exact geometric input is Herschend–Iyama–Oppermann,
*n-representation infinite algebras*, arXiv:1205.1272v1,
`references/items/arxiv/1205.1272v1/source/arxiv-source.tex`,
lines 599–625 (Beilinson presentation, equivalence and twist), and
890–922 (infinite orthogonal families). Our explicit choice of A=B^op
removes any module-side ambiguity in importing the equivalence.

## Arbitrarily large finite counts

For r≥1 let C_r=add(P_0⊕...⊕P_(r−1)). Pairwise first-Ext vanishing
implies that every exact sequence with endpoints in C_r splits. Thus
C_r is extension-closed, and all its objects are both Ext-projective
and Ext-injective. The indecomposables are precisely the r listed modules.

For any finite module M, bases of Hom_A(M,P_i) and Hom_A(P_i,M)
produce left and right C_r-approximations, respectively. These are finite
bases and there are finitely many i, so C_r is functorially finite.
Both relative counts are therefore exactly r over the same A for all r.
This is a direct consequence of the classical family, not a claim of
novelty for its existence.

The radical-square-zero bound from Claim 27 consequently cannot extend
to a bound depending only on A for radical-cube-zero algebras. The
universal question asks for finiteness separately for each C; the present
construction is consistent with an affirmative answer.

## Rigid modules give vector bundles

Define the ordinary right-exact sheaf functor

```text
L(N) = N_B ⊗_B T = H^0(Psi(N)).
```

It is defined on all finite modules and has coherent values. In particular
L(P_m)=O(m) and L(R_x)=O_x. The induced map

```text
Hom_A(P_m,R_x) → Hom_X(L(P_m),L(R_x))
```

is the identification above: applying Psi identifies the endpoint objects
with sheaves in degree zero, and taking H^0 does not change morphisms
between those endpoints. We do not assert that L is faithful on arbitrary
modules or maps.

**Lemma.** If Ext_A^1(N,N)=0, then L(N) is locally free, possibly zero.

**Proof.** GL₃(C) acts on P² and on the linearized bundle T, hence on
B and A, preserving the three primitive idempotents. Twisting N along
this action gives an algebraic family in the fixed-dimension module
variety. A rigid module has an open base-change orbit. To recall the
criterion, the tangent space of that representation scheme modulo the
tangent space of the base-change orbit is Ext_A^1(N,N), by the
linearized relation equations and the change-of-basis equations.
When this quotient vanishes, local dimension equals orbit dimension
and tangent dimension; the point is smooth and the orbit is open nearby.

Consequently the set of g∈GL₃(C) for which the twist of N is isomorphic
to N contains an open neighborhood of the identity. That set is a
subgroup. Its cosets are open, and irreducibility of GL₃(C) prevents
two disjoint nonempty open cosets. Thus every twist is isomorphic to N.

The tensor construction commutes with the group action by the
linearization of T. It follows that g^*L(N)≅L(N) for every projective
linear automorphism g (the inverse convention for twisting is immaterial).
The non-locally-free locus of the coherent sheaf L(N) is a closed
invariant subset of P². Generic freeness makes it proper. Since the
projective linear group acts transitively on P², that subset is empty.
Thus L(N) is a vector bundle. ∎

Only invariance up to isomorphism is used; no choice of compatible
isomorphisms or equivariant structure on N is required. The construction
also avoids any assertion that all rigid derived objects are shifts of
exceptional bundles.

## A factorization obstruction for every rigid approximant

**Proposition.** For every finite rigid A-module N, there is b(N) such
that, for all m>b(N) and all x∈P², every composition

```text
P_m → N → R_x
```

is zero.

**Proof.** By the lemma F=L(N) is locally free. Choose b so that
F^∨(b) is globally generated. Dualizing an evaluation surjection gives
an injection F→O(b)^d for some finite d. Therefore
Hom_X(O(m),F)=0 for m>b. Applying the functor L sends every displayed
composition to a composition O(m)→F→O_x, which is zero. The map on
Hom_A(P_m,R_x) is an isomorphism, so the original composition is zero.
If F=0 the conclusion holds without a bound. ∎

**Corollary.** A contravariantly finite rigid additive subcategory R
of mod A contains only finitely many of the modules P_m.

**Proof.** Fix x and take a right R-approximation f:N→R_x with N∈R.
If R contains infinitely many P_m, choose one with m>b(N). Its nonzero
map to R_x must factor through f, whereas the proposition says every
such factorization is zero. Contradiction. ∎

This is stronger than failure of right approximations within add{P_m}:
the hypothetical rigid approximant N is completely unrestricted.

## Passage to relative projectives

We use the following general fact. If C is functorially finite and
extension-closed in finite modules, then its relative projective
subcategory P(C) is contravariantly finite in the ambient module category.

Here is the proof, with the existence ingredient explicit. Covariant
finiteness and extension closure imply that C has enough relative
projectives. For X∈C, compose the universal extension map
X→Omega X[1] with the shift of a left C-approximation of Omega X,
and take a left-minimal version X→C_0[1]. The triangle
C_0→P→X→C_0[1] is a short exact sequence of modules; its middle
term lies in C. The triangulated Wakamatsu lemma gives
Hom(P,C[1])=0, so P is relatively projective. This is the standard
enough-projectives argument, not a new theorem of this campaign.

For any ambient M now take a right C-approximation C_M→M and a
relative projective deflation P_M→C_M with kernel K_M∈C.
Every map Q→C_M with Q∈P(C) lifts to P_M, since
Ext_A^1(Q,K_M)=0. Hence P_M→M is a right P(C)-approximation.

The existence ingredient is explicitly stated for Artin algebras in
Enomoto, *Maximal self-orthogonal modules and a new generalization of
tilting modules*, arXiv:2301.13498v2, source lines 344–365 and 529,
citing Mohamed, *Relative theory in subcategories*, Colloquium
Mathematicum 117 (2009), 29–63, Proposition 1.1. Its triangulated proof
was also checked in H.E.'s December 4, 2020 article
<https://mathlog.info/articles/1176>, “主定理の証明,” including the
stated triangulated Wakamatsu lemma. That article uses right modules;
the same proof applies to left modules by the opposite algebra.

**Theorem.** For every functorially finite, extension-closed additive
summand-closed C⊆mod A, only finitely many P_m can be Ext-projective
objects of C. In particular no such C can retain an infinite subfamily
of the higher-preprojectives as relative projectives, regardless of
which additional modules are included.

**Proof.** P(C) is a rigid subcategory: its objects lie in C and are
Ext-projective against all objects of C. The general fact makes it
contravariantly finite. Apply the preceding corollary. ∎

Dualizing gives the corresponding obstruction for relative injectives
and the family DP_m over the opposite algebra. No equivalence with
finiteness of all relative objects of an arbitrary C is asserted.

## Finite algebra transfers cannot repair the family either

There is a broader argument over C which does not require the
projective-linear action to extend to a larger algebra.

**Theorem.** Let Gamma be a finite-dimensional complex algebra. Suppose
there are C-linear functors

```
I:mod A→mod Gamma,  H:mod Gamma→mod A,
```

with I fully faithful and a natural isomorphism H I≅id. Every
contravariantly finite rigid additive subcategory of mod Gamma contains
only finitely many I(P_m). Consequently every functorially finite
extension-closed subcategory of mod Gamma has only finitely many
I(P_m) among its relative projectives. No exactness of I or H is
required for this assertion.

**Proof.** There are only countably many isomorphism classes of finite
rigid Gamma-modules. For each total dimension the module variety has
finitely many irreducible components, and every rigid orbit is open
in a component. Two distinct such orbits cannot be open in the same
irreducible component. Taking the union over all finite dimensions
gives countability. This uses the open-orbit criterion above, not any
classification of rigid modules.

For every rigid N form the coherent sheaf

```
F_N = L(H(N))
```

on P² and let t(F_N) be its maximal torsion subsheaf. Its support is
a proper closed subset (possibly empty). The complex projective plane
is not a countable union of proper closed algebraic subsets. Choose
one point x outside all these torsion supports simultaneously. One can
justify this choice using Baire's theorem on P²(C), since each proper
closed algebraic subset has empty analytic interior. No generic module
of infinite dimension is introduced: R_x is a three-dimensional
A-module and I(R_x) is a finite Gamma-module.

The quotient Q_N=F_N/t(F_N) is torsion-free. It embeds in O(b_N)^d
for some b_N,d: choose a surjection O(−b_N)^d→Q_N^∨, dualize it,
and compose with the injection Q_N→Q_N^{∨∨}.
Hence for m>b_N every map O(m)→F_N has image inside t(F_N).
Every map F_N→O_x kills that image by the choice of x.

Since H I≅id, the functor L H sends I(P_m) and I(R_x) to O(m)
and O_x, respectively. It induces an isomorphism on
Hom_Gamma(I(P_m),I(R_x)), by full faithfulness of I and the previously
verified endpoint property of L. Applying L H therefore shows that
every composition I(P_m)→N→I(R_x) is zero once m>b_N, whereas
Hom_Gamma(I(P_m),I(R_x))=C.

A right approximation of I(R_x) by a rigid subcategory would have a
single finite rigid source N. If the subcategory contained infinitely
many I(P_m), one with m>b_N would contradict the factorization
property. The relative-projective assertion follows from the general
contravariant-finiteness argument in the preceding section. ∎

Three standard transfers meet the theorem's hypotheses.

1. **An algebra quotient.** Given any algebra epimorphism pi:Gamma→A,
   take I to be inflation and H=A⊗_Gamma−. Then H I≅id. No algebra
   section is needed. This includes arbitrary nilpotent extensions,
   trivial extensions, and one-point extensions or coextensions having
   A as a quotient. The relation ideal of Gamma can be arbitrary.
2. **An idempotent corner.** Given e∈Gamma with eGamma e≅A, take
   H=e(−) and either I=Gamma e⊗_A− or I=Hom_A(eGamma,−). In each
   case the unit or counit is an isomorphism, so I is fully faithful
   and H I≅id. The induction and coinduction functors have finite
   module values. No flatness of these bimodules is assumed or needed.
3. **A fully faithful exact embedding of module categories.** If
   I:mod A→mod Gamma is any C-linear fully faithful exact functor,
   let U=I(A). Finite projective presentations identify I with
   U⊗_A−, where U has its induced right A-action. The right adjoint
   H=Hom_Gamma(U,−) takes finite modules to finite modules.
   Full faithfulness makes its unit id→H I an isomorphism.

No preservation of rigidity by H is assumed. H(N) may have
self-extensions; the argument uses only countability of the rigid
Gamma-modules and torsion supports of their sheaf images. Conversely,
these statements do not assert that I(P_m) is rigid: if it is not,
it is already ineligible to be relatively projective in a subcategory
containing it.

Uncountability is essential to this proof. It makes no claim about
these arbitrary transfers over finite or countable algebraically closed
fields. For the original complex Beilinson algebra, the earlier group
argument gives the stronger conclusion using every point x.

## Remaining attack

The counterexample strategy based on repairing the standard Beilinson
infinite family is closed over C, including the quotient, corner and fully faithful exact transfers above.
Enlarging the category or using these transfers cannot repair right
approximations while leaving an infinite part of the transported family
relatively projective. A different infinite
rigid family, another ambient construction or a proof controlling
relative projectives in general is still needed.

For the original algebra the ordinary sheaf image of every rigid
approximant is locally free. For the more general transfers, a single point avoids the torsion
supports of all potential rigid approximants.
Both arguments force the relevant negative-twist maps to vanish. A new
construction must escape this factorization obstruction; checking failure
of approximation only inside the original rigid family is inadequate.

There is no numerical computation and no new data output. This result
is a construction obstruction and an unbounded finite-count observation,
not a resolution of AUS-036. The full-resolution goal remains active.

## Canonical implications

- Record the full-resolution mandate, with the owner's unrestricted
  choice of a useful field assumption.
- Retain the two-layer theorem and add the Beilinson family obstruction.
- Do not count the unbounded finite categories as an infinite witness,
  and do not impose a uniform bound in A as a necessary positive route.
