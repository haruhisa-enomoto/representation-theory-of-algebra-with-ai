# Artin no-gap through separated algebras and corner replacement

Date: 2026-10-31T07:56:23+09:00
Agent: Codex (GPT-6), constructing agent
Status: proved/agent for the deductions and extensions below; not independently audited or owner-checked. No novelty claim.

## Outcome and provenance

Every Artin algebra with radical square zero satisfies numerical no-gap.
If it is representation-infinite, every positive composition length occurs.
More generally, every Artin algebra A whose quotient A/(rad A)² is
representation-infinite has indecomposables of every positive length.
This extends the previous perfect-field scope of the radical-square-zero
part of Claim 25. It includes mixed characteristic and imperfect residue
fields, without splitness.

The construction is classical: Auslander--Reiten--Smalø, *Representation
Theory of Artin Algebras*, X.2, introductory construction on printed p. 344
and Lemma 2.1 on pp. 345--348. The new-to-this-record deduction combines
that Artin-scope, length-preserving construction with the existing
arbitrary-field hereditary-species theorem. It is not an attribution of the
separated-algebra construction to the recent paper.

A second result extracts and extends the replacement mechanism in Liang
Chen, Zhenxian Chen, Yongyi Wen and Weiheng Xia, *Composition factors and
finite representation type*, [arXiv:2610.38813v1](https://arxiv.org/abs/2610.38813v1).
Under the explicit hypotheses in Section 2, replacing local Nakayama
coefficient rings by truncated skew-polynomial rings preserves all module
isomorphism classes, direct sums and composition vectors. Uniqueness of
indecomposables with given composition factors is not needed. The proof
also permits diagonal components in the complementary nilpotent ideal.
This gives another Artin-scope no-gap class, without a finite-type assumption.

The general no-gap problem remains open here. Section 5 records why the
replacement does not automatically extend to interactions involving two
radical layers, and why passing to associated graded modules is insufficient.

Owner direction (2026-10-31, after discussing applications of the audited
paper to existing repository problems): "OK good, start attacking no-gap".

Interpretation (agent): attack the existing no-gap target using the paper's
replacement mechanism and related nilpotent-quotient constructions; preserve
the established scope and evidence distinctions. No manuscript edit or
independent audit was requested.

All modules below are finitely generated left modules. Length means
composition length. Numerical no-gap means that existence of an
indecomposable of length n implies existence at every positive length ≤n.

## 1. The categorical mechanism

Let Q:C→D be a full, essentially surjective additive functor between
Krull--Schmidt categories, with nilpotent kernel ideal. It induces a
direct-sum-compatible bijection on isomorphism classes and preserves and
reflects indecomposability.

Indeed, an isomorphism in D lifts, together with its inverse, to maps whose
composites differ from identities by elements of a nilpotent ideal. Those
composites are invertible, so the lifted map is invertible. For an object X,
the map End_C(X)→End_D(QX) is surjective with nilpotent kernel. Such a
kernel lies in the Jacobson radical, and the two endomorphism rings are
local simultaneously. Essential surjectivity now proves the assertions.

This mechanism transfers numerical lengths only after a separate length
calculation. It does not assert an equivalence of the original module
categories, or transport selected submodules and quotients.

## 2. Replacement with a semisimple coefficient action

Let R be commutative local Artinian, with maximal ideal m and residue field
k. Suppose an Artin R-algebra A has the following data:

- a unital R-subalgebra B=∏_{i=1}^s B_i, each B_i a local Nakayama algebra;
- a nilpotent two-sided ideal H with A=B⊕H as R-modules;
- J(B)H=0=HJ(B).

Write r_i=rad B_i, D_i=B_i/r_i and ℓ_i for the Loewy length of B_i.
No hypothesis e_iHe_i=0 is imposed. Since mB⊆J(B), both D=∏D_i and H
are finite-dimensional over k. The left and right k-actions agree.

For ℓ_i>1 choose a generator t_i of r_i on both sides. The invertible
D_i-bimodule r_i/r_i² determines a k-automorphism σ_i through

    t_i d = σ_i(d)t_i modulo r_i².

Put B_i⁰=D_i[x_i;σ_i]/(x_i^{ℓ_i}), and put B_i⁰=D_i when ℓ_i=1.
Let B⁰=∏B_i⁰. Retain the same D-bimodule H and its multiplication
μ:H⊗_D H→H, and define A⁰=B⁰⊕H by

    (b,h)(b',h')=(bb', π⁰(b)h'+hπ⁰(b')+hh'),

where π⁰:B⁰→D is the residue map. Associativity follows from the
D-balanced associative multiplication on H and its bimodule identities,
which are inherited from A. The identity is (1,0).
Its radical is J(B⁰)⊕H: this ideal is nilpotent because the two summands
annihilate each other, and the quotient is D.

**Replacement theorem.** There is a direct-sum-compatible bijection
between the isomorphism classes of A-modules and A⁰-modules preserving
composition multiplicities under the identification of simples by D_i.
It preserves and reflects indecomposability and representation-finiteness.

Here is the argument, including the point that permits diagonal H.
For Λ=B or B⁰ let N_Λ be the ideal of maps inducing zero on both top
and socle, and set E_Λ=(mod Λ)/N_Λ. With L=max ℓ_i, one has N_Λ^L=0:
each such map takes r^aV into r^{a+1}V' for every a≥0.

The indecomposable B_i-modules are U_p=B_i/r_i^p, 1≤p≤ℓ_i.
A map U_p→U_q is right multiplication by an element b modulo r_i^q,
where b∈r_i^a and a=max(q−p,0). Its first coefficient is the unique
c∈D_i satisfying b=c t_i^a modulo r_i^{a+1}. Identify the top of U_p
with D_i and its socle with D_i via d↦d t_i^{p−1}. The induced maps are

| Source and target | Map on top | Map on socle |
| --- | --- | --- |
| p<q | zero | d↦d σ_i^{p−1}(c) |
| p>q | d↦dc | zero |
| p=q | d↦dc | d↦d σ_i^{p−1}(c) |

The identical formulas hold over B_i⁰. Consequently the correspondence
U_p↦B_i⁰/(rad B_i⁰)^p and the coefficient c identify the morphism
groups modulo N. The simultaneous top and socle maps determine each
quotient morphism, so this identification respects addition and composition.
Extending by matrices gives an additive equivalence E_B≃E_{B⁰}, compatible
with the top functor to mod D and the inclusion of semisimple D-modules.

An A-module is a B-module V with an action α:H⊗_B V→V satisfying
α(1⊗α)=α(μ⊗1). A map f between two such modules satisfies
fα=α'(1⊗f). Since HJ(B)=0 and J(B)H=0,

    H⊗_B V = H⊗_D top_B V

is semisimple as a left B-module. Maps from a semisimple source are
unchanged by passage to E_B: a map zero on socle is already zero.
Moreover H⊗_B f=0 whenever f∈N_B.

Thus the action functor and its multiplication descend to E_B. Every
action map in E_B lifts uniquely to an actual action map; its associativity
equation lifts because its source H⊗_B H⊗_B V is semisimple. Every
morphism satisfying the quotient action equation lifts to an actual module
morphism for the same reason. The resulting functor from mod A onto this
category of actions in E_B is full and essentially surjective, with kernel
of nilpotence index at most L. The corresponding statements hold for A⁰.

The equivalence E_B≃E_{B⁰} identifies these action categories: it preserves
top, semisimple D-modules and their maps, and hence both H⊗_D top and the
multiplication induced by the same μ. Section 1 gives the asserted
bijection on isomorphism classes. No step used that H is off-diagonal.

Finally, corresponding restrictions have exactly the same multiplicities
n_{ip} of U_p and U_p⁰. Every simple A-module is annihilated by H and
corresponds to one D_i. Exact restriction by e_i therefore gives

    [M:S_i]=length_{B_i}(e_iM)=Σ_p p n_{ip}=[M⁰:S_i⁰].

This proves the required length and composition-vector preservation.

**No-gap consequence.** If every D_i has center exactly k, A has no-gap;
in infinite representation type it has every positive length. Apply the
existing central-division theorem, Claim 23, to A⁰ and transfer back.
If D_i=k for all i, Bongartz's split-field theorem, Claim 1, suffices.
Without this center hypothesis the replacement still preserves the entire
length spectrum, but no-gap for an arbitrary resulting A⁰ is not established.

The exact paper proof used here is Lemma 3.4, local source
`references/items/arxiv/2610.38813v1/source/main_5_.tex`, lines 998–1540.
Its property X is used before the comparison to obtain local Nakayama
corners, zero return products, and radical annihilation of off-diagonal
blocks. Once those structural properties hold, the comparison itself does
not use X. In particular the theorem applies to the original corner
decomposition when

    e_iAe_jAe_i=0 and r_i(e_iAe_j)=0=(e_iAe_j)r_j  (i≠j),

and every e_iAe_i is local Nakayama. The extension above replaces that
particular decomposition by the explicitly assumed B⊕H.

For example, diagonal H is necessary to include
Z/p²Z[ε]/(pε,ε²) with B=Z/p²Z and H=F_p ε. Its replacement is
F_p[x,ε]/(x²,xε,ε²). This example illustrates the mechanism; its no-gap
conclusion is subsumed by the next section.

## 3. Radical-square-zero no-gap for all Artin algebras

Reduce by Morita equivalence and the central product decomposition of the
coefficient ring to a basic Artin algebra A over local R. Let J=rad A,
assume J²=0, and put D=A/J. Since mA⊆J, one has mD=0=mJ.
Thus D and J are finite-dimensional over k=R/m, even if A itself is not
an algebra over any field.

Define the finite-dimensional k-algebra

    T = [ D  0 ]
        [ J  D ].

It is the tensor algebra of the acyclic separated species: two copies of
each division ring D_i, with bimodules e_jJe_i directed from the first
copy to the second. There are no paths of length two. In particular T is
hereditary. Neither separability of D over k nor a section D→A is needed.

A left T-module is a triple (U,V,φ), with U,V finite D-modules and
φ:J⊗_D U→V. Let C be the full subcategory where φ is surjective.
The additive functor

    F:mod A→C,   M↦(M/JM, JM, action)

is full and essentially surjective with square-zero kernel. To see this
without any coefficient splitting, choose a projective cover P(U)→U.
Its radical is canonically J⊗_D U: the map sends j⊗u to jp for any
lift p of u. It is well-defined because J²=0 and is an isomorphism
by tensoring with the projective module P(U). Applying Hom_A(−,V)
to its projective-cover sequence gives a natural identification

    Ext_A¹(U,V) ≅ Hom_D(J⊗_D U,V).                         (1)

The preceding restriction map Hom_A(P(U),V)→Hom_A(JP(U),V) is zero,
since V is semisimple; this explains why (1) is an isomorphism, rather
than a quotient with an omitted term. The identification is natural in
U,V: lifts between projective covers induce J⊗u on their radicals.

Given a surjection φ, push out 0→JP(U)→P(U)→U→0 along φ.
The resulting middle module M has JM=V and top U, so F(M) is the
specified triple. For a morphism (u,v) between two triples, its equation
vφ=φ'(1⊗u) says by (1) that the pushed-out and pulled-back extension
classes coincide. Hence (u,v) lifts to an A-module map. This proves
essential surjectivity and fullness.

The kernel on Hom(M,M') consists exactly of maps with image in JM';
such maps automatically kill JM because J²M'=0. Two composable kernel
maps therefore have zero composite. Equivalently this kernel is
Hom_D(M/JM,JM'). Section 1 now preserves isomorphism classes and
indecomposability, and

    length_A M = length_D(M/JM)+length_D(JM)=length_T F(M).    (2)

Every indecomposable T-module of length greater than one lies in C.
Indeed a D-module complement W to im φ in V splits off the summand
(0,W,0); an indecomposable outside C must therefore be a simple sink
module. Source simples (S,0,0) do lie in C and realize length one.
Consequently A and T have exactly the same set of positive indecomposable
lengths. Their representation types also agree: the only additional
indecomposables of T are the finitely many simple sinks.

Apply the arbitrary-field hereditary-species part of Claim 25 to T.
This proves no-gap for A and realization of every positive length in
infinite type. Central products give the assertion for every Artin algebra:
indecomposables lie in single factors, so the length sets are unions of
initial intervals; an infinite-type factor realizes every positive length.

The full/dense functor and its image are precisely the classical ARS X.2
construction cited above. The local derivative is
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 16957–17227. The original PDF's pages 354–355 (printed 344–345)
were visually checked against the displayed matrix, length equality and
Lemma 2.1(a)–(e); images are under
`references/derived/pages/ars-no-gap-separated/`. The original is
`[local literature archive: an/auslander-reiten-smalo/representation-theory-of-Artin-algebras.pdf]`.

The no-gap conclusion remains labelled proved/agent, because the
arbitrary-field hereditary-species theorem used in this deduction is a
constructing-agent result, not an independently audited theorem here.
Its proof is in the October 12
[hereditary-species note](2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md),
Sections 1–6. Its older Section 7 used a semisimple complement and
therefore stated only the perfect-field radical-square-zero consequence.

## 4. Consequences beyond radical square zero

For any Artin algebra A, inflation from A/J² preserves composition length
and indecomposability. Thus, if A/J² is representation-infinite, A has
every positive indecomposable length. Equivalently this condition is
detected by a non-Dynkin component of the separated species of A/J².
The numerical criterion now has full Artin scope.

Every selfinjective Artin algebra with J³=0 also has no-gap. For the
representation-infinite case, J²⊆soc A. An indecomposable projective-
injective P has essential simple socle I=soc P, and I is a two-sided
ideal in a basic algebra. If I acts nontrivially on an indecomposable M,
some map P→M is nonzero on I, hence injective and split; thus M≅P.
For completeness, I is a two-sided ideal because right multiplication
P→Af either kills I or is a split injection; in the latter case basicness
forces Af=P, and the map preserves I. Thus every nonprojective
indecomposable of a selfinjective basic A is annihilated by soc A.

If A/J² were representation-finite, its quotient A/soc A would be
representation-finite too. Together with the finitely many projectives,
this would make A representation-finite, a contradiction. Hence the
first-layer criterion applies. The representation-finite case is already
covered by the all-Artin finite-type theorem, primary
multiplicative-basis-conceptual-proof:48. This consequence is not a separate
catalog entry: it follows from the stronger quotient criterion and that
existing finite-type theorem.

## 5. Two precise limits of the replacement attack

These are symbolic obstructions to proposed methods, not no-gap
counterexamples, and no computational claim is made.

First, to replace H with J(B)²H=HJ(B)²=0 but J(B)H possibly nonzero,
the analogous action functor would require the first two radical layers.
Consider the proposed ideal N₂ of maps zero on both V/r²V and soc²V,
where soc²V is the submodule killed by r². For Λ=Z/p²Z and
Λ⁰=F_p[t]/(t²), these truncations are the entire module: N₂=0.
The unique indecomposable of length two is the regular module in either
case. Its endomorphism ring has characteristic p² for Λ and p for Λ⁰.
An additive equivalence preserving these length-two modules would induce
an isomorphism of those endomorphism rings, which is impossible.
Thus the two-layer version of this particular boundary-category
replacement is false. This does not rule out a different non-additive
correspondence or a different nilpotent quotient.

Second, even over a split field algebra, radical grading can destroy
indecomposability. Over any field k, take

    A=k[x,y]/(x³,xy,y²).

On a four-dimensional module M with basis a,b,c,d define

    xa=b, xb=c, xd=xc=0;   yd=c, ya=yb=yc=0.

The relations hold and J³=0. Every A-endomorphism has the form

    f(a)=u a+v b+w c,     f(b)=u b+v c,
    f(c)=u c,             f(d)=z c+u d.

Indeed commuting with x first permits an additional d coefficient in
f(a), and an independent d coefficient in f(d); commuting with y forces
the first to vanish and the second to equal u. Hence End_A(M) maps
onto k by f↦u, with nilpotent kernel (its cube is zero). It is local,
so M is indecomposable.

But JM=span(b,c) and J²M=span(c). In gr_J M the action yd=c has
disappeared: y has algebra degree one and c lies two layers below d.
The graded module is the direct sum of the x-chain a→b→c and the
simple generated by d. Thus gr_J M is decomposable. This is an explicit
failure of the proposed indecomposability transport, not a failure of
the split-field no-gap theorem or the existing genuine-cover criterion.

## 6. Remaining target and canonical implications

The perfect-field minimal-infinite configurations left in the ledger
already have J²≠0 and a finite-type first radical quotient. Extending
Section 3 therefore does not remove those configurations. Section 2
applies only when a suitable local Nakayama subalgebra and an annihilated
complement actually exist; the missing-length hypothesis does not supply
those identities.

The next substantive replacement problem is to find a full, essentially
surjective comparison with nilpotent kernel that retains the interaction
maps between successive radical layers and preserves their total
composition length. The two explicit failures above delimit two natural
attempts; they do not establish that every such comparison is impossible.
This is the obstruction reached by the present attack, not a resolution
of universal or perfect-field no-gap.

Canonical implications:

- Strengthen the radical-square-zero and first-radical-quotient assertions
  of Claim 25 to all Artin algebras; retain the hereditary-species assertion.
- Add the reusable replacement theorem and its central-residue no-gap
  consequence as Claim 32.
- Update the ledger with these scopes and the obstruction to two-layer
  replacement. Keep the general representation-infinite campaign open.
- No computational data, new thread, manuscript change, or independent
  audit is part of this checkpoint.
