# Three simples, arbitrary relations and a failure of both numerical approximation tests

Date: 2026-12-24T04:20:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work over any field k. Given a finite presentation of a unital
associative algebra R, let M_k(R) be the [matrix rank space](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md).
Nonemptiness means that the relations can be satisfied on nonzero
finite-dimensional spaces with arbitrarily small errors in rank
divided by dimension, with identity fixed. The zero ring is allowed
as input.

**Theorem.** There is a connected split basic algebra A with three
simples, Loewy length ≤6 and both little and big finitistic dimensions
≤2 on either side, with the following properties. Use the
[four tests](2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md) on A.

| Test | Necessary and sufficient condition |
| --- | --- |
| Arbitrary totally acyclic minimal complex, nonzero | R≠0 |
| Finite windows with arbitrarily small relative homology | M_k(R)≠∅ |
| Arbitrarily long exact finite windows | R has a nonzero finite-dimensional module |
| Nonzero totally acyclic minimal complex with finite terms | R has a nonzero finite-dimensional module |

Test the projective dual in every row. The first row also means
failure of virtual Gorensteinness. In the last row one can take a
period-one complex. In the second row only rate 1 occurs in the
corresponding nonzero cone. In addition, for V=thick(A⊕DA),

    B(V,V)=0   on the left,         B(DV,DV)=0   on the right.         (1)

Here B uses the [ordinary profiles with zero Ext¹ sizes](2026-12-24-032113-when-the-limit-detects-failed-approximation-syzygy-is-invertible.md).
Thus both normalized tests using approximants **in** the subcategory
fail, even when the unrestricted rank cone in the second row is
nonzero. These examples separate restrictions on approximants from
vanishings imposed only on their limits.

Over ℚ and over every finite field the first, second and combined
last two rows are separately undecidable. This holds even with the
other two answers fixed so that both outcomes are possible. For the
normalized row the question concerns the unrestricted cone. Compare
the [fixed singularity categories construction](2026-12-24-023958-virtual-gorensteinness-is-undecidable-even-with-fixed-singularity-categories.md)
for the other normalization.

## 1. The three levels

Use the [three-level presentation](2026-12-24-021805-approximation-failures-and-arbitrary-systems-of-matrix-relations.md#2-from-relations-to-seven-maps)
of R. First convert to quadratic relations, allowing lower terms,
by adding letters for products. Eliminate any nontrivial affine
linear consequence in their linear span by solving for a letter,
substituting and taking row bases again. Stop once the homogeneous
quadratic parts are independent. If a nonzero constant is encountered,
use instead the separate zero-input convention below. These are
finite linear operations, with no decision needed on whether the
presented algebra might be zero for some other reason.

Use vertices 0,1,2 and arrows z_i and x_{a,i} from i to i+1 for
i=0,1 and each generator a. Impose

    x_{a,1} z₀ = z₁ x_{a,0}

and the homogenized relations, replacing a product ab by
x_{a,1} x_{b,0}, a by z₁ x_{a,0}, and 1 by z₁ z₀. Add N≥1
free arrows **only** from 1 to 2, in no relations. Call the
algebra Γ, its numbers of arrows p,q in level order and the
number of independent relations r. Choose N large enough that

    p+q−r−3 > 2r(1+p+r).                                               (2)

Use covariant diagrams of left modules, with projectives P_j=Γe_j.
The two marks P_{i+1}→P_i given by z_i are monomorphisms. For the
first use independence of the pure quadratic parts to exclude any
relation involving only paths ending on the right in z₀. Indeed
once the original relations are removed the z₁ x_{a,0} components
force the remaining coefficients to be zero. The second assertion
is immediate. Let L be the sum of their cokernels.

A Γ-module Y is called local here when z₀,z₁ are isomorphisms.
Equivalently RHom_Γ(L,Y)=0. Identifying its vertex spaces gives
precisely an action of

    R'=R *_k k⟨u₁,…,u_N⟩.

This works in any k-linear additive category. R and R' have the
same three representation existence properties, using the
retraction sending the new letters to zero. If R≠0 then R' is
infinite-dimensional, as one sees by mapping the first new letter
to a central variable over R.

Use E=Γ[ε]/(ε²) and A=Γ⋉(Γε⊕L⊗ₖ DL) from the
[construction without a new vertex](2026-12-24-041804-building-the-approximation-problem-into-the-algebra-without-a-new-vertex.md). The global
dimension of Γ is at most two by its levels. Its radical has cube
zero. This proves the size bounds and connectedness follows from
the connected split basic quotient Γ with nilpotent kernel. For
the separate zero-input convention take Γ to be the path algebra
of 0→1→2 and L=Γ. The quotient in (3) below is zero, so all tests
are negative and (1) holds.

## 2. The generator of the quotient

By the cited construction the quotient Δ_A by projectives and
injectives is

    Dᵇ(E-mod)/thick(E⊕DE⊕L).                                           (3)

Its Hom spaces between inflations from Γ are orbit sums for [1]
on Dᵇ(Γ-mod)/thick(L). The marks identify the three projectives
in that base quotient, and shifts by [1] give isomorphic
objects after inflation. Hence the image P of P₀ generates Δ_A
under triangles and is isomorphic to P[1]. The marked relations
give a unital homomorphism

    (R')ᵒᵖ → End_{Δ_A}(P).

It is a split embedding. In the base quotient evaluate into the
Γ-diagram on the left regular R'-module with its commuting right
action. This cohomological functor descends because the diagram
is local. At P₀ it gives the right regular module, so it splits the
action in the opposite endomorphism ring. For the orbit sum use
the direct sum of all shifts of this cohomological functor and
let a homogeneous arrow act by its translate on each component.
At P₀ only the zero component is nonzero, giving the same splitting.
In particular the endomorphism ring is infinite-dimensional if
R≠0. If R=0 the relations force 1_P=0, so Δ_A=0. The
[counting and virtual Gorenstein criteria](2026-12-24-002328-how-large-a-minimal-approximation-must-be.md)
now give the first row and the assertion on virtual Gorensteinness.

The exact-window and rank-quotient functors of
[Section 4 of the four tests](2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md#4-exact-finite-diagrams-and-examples)
give the necessity of the representation conditions in the other
rows by restriction to P. A nonzero homological functor must be
nonzero there since P≅P[1] generates. Similarly the size at P of a
nonzero eigenrank is positive and forces rate one.

## 3. Realization

Use E-modules as differential Γ-modules (X,∂) with ∂²=0, and write
H(X)=ker ∂/im ∂. An E-projective is a disk on a projective.
The [differential calculation](2026-12-24-022738-three-ways-that-projectives-and-injectives-can-fail-to-generate.md#3-differential-modules)
gives

    U∈W^{⊥₁}  ⇔  U|_Γ injective and H(U) local,                         (4)

where W=thick(E⊕DE⊕L), on using the two-term projective resolutions
of the marks. More explicitly a folded mark resolution maps to the
stalk of its cokernel with acyclic cone, and every acyclic differential
module is perfect by finite global dimension of Γ. Thus using the
stalk L in W is equivalent to using the two folded marks.

A nonzero finite local Y gives such a U by folding its injective
resolution. The differential changes sign under shift, and is
conjugate to its negative by the alternating signs on the terms.
Consequently after removing injective summands this is period one
under cosyzygy. It remains nonzero by its homology. Use D on
modules and then induction in (3) of the construction without a
new vertex to get an ordinary period-one right Gorenstein-projective.
Dualize its exact periodic complex by Hom_A(−,A) for the left side.

If M_k(R)≠∅ take a local diagram Y with vertex size one in a
matrix rank quotient. Lift to genuine finite Γ-modules Y_i by
the correction for finite-dimensional algebras. Fold their finite
injective resolutions using the fixed bounded functorial construction
of the differential calculation. The dimensions remain bounded in
the scale used at the vertices. Formula (4) holds also in the rank
quotient in the sense of zero Ext sizes. The calculation uses the
two signs of the differential, the kernels and cokernels of the
two marks and the exact sequences of Hom complexes into terms
injective over Γ. All are fixed finite tests on the family.
After removing the injective summands the remaining sizes stay
bounded away from zero, since H has positive size. This gives
a nonzero right B(all,DW) by D. Transport by (3) of the cited
construction and apply the common-cone theorem. This proves all
the rows of the table.

For undecidability apply the construction to the three lists in
[Section 2 of the word reduction](2026-12-24-023958-virtual-gorensteinness-is-undecidable-even-with-fixed-singularity-categories.md). It uses the
torsion-free sofic group input of Kühne–Yashfe
([arXiv:2206.03465v3](https://arxiv.org/abs/2206.03465v3)) and the
finite-quotient word input in Bridson–Wilton
([arXiv:1401.2273v3](https://arxiv.org/abs/1401.2273v3)), with the
hypotheses and verifications there. The construction from the
presentation, including (2), uses finite arithmetic only.

## 4. What homology from W must satisfy

We prove (1) over E, which suffices by the comparison of the two
restricted cones. We give some details on differential modules
to handle the difference between small errors and exactness.
For finite Γ-modules Z,Y put

    e_j(Z,Y)=dim Ext^j_Γ(Z,Y),       χ=e₀−e₁+e₂.

Use the dimension vectors z,y indexed by 0,1,2. Then

    χ(Z,Y)=Σ z_i y_i − p z₀ y₁ − q z₁ y₂ + r z₀ y₂,
    e₂(Z,Y) ≤ r z₀ y₂.                                                 (5)

Indeed the resolution of the source simple has terms P₀,P₁^p,P₂^r
in homological order, by independence of the relations and the sink
at 2. The other simples have projective dimensions at most one.
Use composition series in both variables.

Let Y be a local Γ-module in a rank quotient, with size one at each
vertex. Interpret (5) by lifting to genuine finite Y_j and dividing
by their scale in the second variable. For each fixed differential
module U∈W,

    e₁(H(U),Y)=0,          e₀(H(U),Y)=e₂(H(U),Y).                       (6)

To see this map U into a folded Γ-injective resolution of Y, taking
the differential mapping complex with the usual alternating signs.
In detail, for ordinary differential modules the Hom complex in
degree n is Hom_Γ of the underlying modules with differential
f↦∂ f−(−1)^n f∂. Unfold the resolution of Y in this calculation,
filtering by its three columns, 0 to 2. The first page computes
Hom_Γ(H(U),I^a) on the individual injectives I^a. The second page
in every row is Ext^a_Γ(H(U),Y). The target homology is zero
in all degrees since the source U belongs to W, by (4) and the
mapping-complex calculation there, including the opposite sign.
Equivalently the mapping complex is exact on the generators E,
DE and the two folded marks, and on short exact sequences of
sources it gives a short exact sequence of complexes. This argument
uses only finitely many operations for each fixed U and so works
in the coefficient category. The middle column survives while
the only possible higher differential connects columns 0 and 2.
This proves (6).

We need two more consequences of the same finite filtration. For
a finite differential module I' injective over Γ and an ordinary
Γ-module Z,

    e₁(Z,H(I')) ≤ dim H Hom_Γ(Z,I') ≤ Σ_{a=0}² e_a(Z,H(I')).           (7)

Here Z has zero differential and H takes degree zero. Replace Z
by a folded projective resolution. The cone is acyclic, hence of
finite projective dimension over E. Mapping it into I' gives zero
homotopy groups. Indeed the mapping complex is exact on disks and
takes short exact sequences of sources to short exact sequences.
The filtration by projective degree now proves (7). Dually for a
differential module X projective over Γ and stalk Y,

    dim H Hom_Γ(X,Y) ≤ Σ_{a=0}² e_a(H(X),Y).                            (8)

Both estimates use the same entries in every row before the higher
differentials. They concern ordinary finite pairs and can therefore
be used also when dimensions vary.

## 5. The incoming test

Suppose B(DW,DW)≠0 on the right. By duality take injective-free
finite left modules U_i∈W with normalized Ext¹ from every member
of W zero in the limit. We may take them injective over Γ. Indeed
apply two E-cosyzygies and discard injective summands. The resulting
profile is nonzero by invertibility on this cone, and restriction of
E-injectives to Γ gives injectives. The same argument below with
syzygies gives the analogous reduction on the left.

The H(U_i) now give a nonzero local module in the coefficient
category, with the normalization by |U_i|. Locality follows by
testing the two folded marks in (4). For nonvanishing note that
an injective-free differential module on an injective has differential
zero on the socle. Otherwise a disk on an indecomposable injective
splits off, by lifting the two socle summands and projecting onto
the image as for minimal complexes. More explicitly, choose a simple
socle summand on which ∂ is injective. On its injective hull the
map is still injective by essentiality, and the hull and its image
are disjoint since their socles are. Together they give an injective
disk. Thus Hom_Γ(Γ/rad Γ,U_i) has zero differential and dimension
bounded below by a positive multiple of |U_i|. By (7) the size
of H(U_i) cannot tend to zero.

Use this local module scaled at a vertex as Y in (6). For each i
we obtain χ(H(U_i),Y)≥0. Divide by |U_i| and take the limit in i.
If the common vertex size of H(U_i) in this scale is t>0, (5)
gives (3−p−q+r)t≥0, contrary to (2).

## 6. The outgoing test

Suppose B(W,W)≠0 on the left. This time take projective-free
finite X_i∈W projective over Γ, with zero normalized Ext¹ into W
in the limit. Normalize by |X_i|. Apply the Nakayama equivalence
ν on the underlying Γ-projectives including the differential. Put

    Z_i=H(X_i),                Y_i=H(ν X_i).

The differential modules ν X_i have injective underlying modules,
are injective-free and have dimensions uniformly comparable to |X_i|.
Indeed the equivalence preserves disks and reflects disk summands.
Thus Y_i have nonzero limiting size by the preceding socle argument.
They are local in the limit. To see this, since the underlying
X_i are projective, Ext¹_E(X_i,L) is the homology of the mapping
complex from X_i into the stalk L, by splitting over Γ. Its dual
is the homology from L into ν X_i, by Nakayama duality including
the differential. Hence its negligible size tests precisely
invertibility of both marks on Y_i in the limit, by the two-term
resolutions of L. Let t>0 be the resulting common vertex size,
and use as Y the corresponding local diagram scaled to one.

For each fixed i we compare dimensions into Y_j and out of Y_j.
By (8), (6) and (5) the limit in j of the dimension of
H Hom_Γ(X_i,Y_j), divided by the scale of Y_j giving size one
at a vertex, is at most

    2 e₂(Z_i,Y) ≤ 2 r dim (Z_i)₀.

By Nakayama duality it equals the corresponding limit from Y_j
into ν X_i. This is at least the limit of −χ(Y_j,Y_i) in that
scale, by (7). Divide now by |X_i| and take the limit in i. The
lower bound becomes (p+q−r−3)t. The estimates concern iterated
limits with j first, so the test (6) always has one fixed source.

Finally (Z_i)₀ is the homology of Hom_Γ(P₀,X_i), equivalently
of Hom_Γ(ν P₀,ν X_i). Here ν P₀ is the source simple. Its resolution
in (5) bounds the homology by

    dim (Y_i)₀ + p dim (Y_i)₁ + r dim (Y_i)₂

by the same filtration as (7), or by the resolution's term
filtration alone. The preceding two bounds consequently give

    (p+q−r−3)t ≤ 2r(1+p+r)t,

contrary to (2). This finishes the proof.
