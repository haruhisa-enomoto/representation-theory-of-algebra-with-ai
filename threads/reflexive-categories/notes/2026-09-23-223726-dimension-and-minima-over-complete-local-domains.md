# Dimension, minimal representatives and shifted simple Ext tests

Date: 2026-09-23T22:37:26+09:00
Agent: /root
Status: proved/agent, with the normal-domain and McKay inputs checked in literature

## Scope

The owner asks whether the minimum theory and its Ext criterion are specific
to dimension zero, and what happens over a complete DVR or in higher
dimension. Two questions must be kept distinct: the class containing a
commutative local ring R itself, and classes of arbitrary algebras finite
over R. A third distinction is between a least compatible representative
and uniqueness of the Morita class of minimal representatives.

All rings are unital. Modules are finitely generated right modules over
two-sided Noetherian rings. Reflexivity uses the regular module. The
categorical completion is Ψ=ref_fp, with finite presentation of both
functor and conjugate. Compatible representatives are embedded through
Yoneda into their common completion, as in claims 38 and 81.

## All ring realizations over a normal domain

Let R be a commutative Noetherian normal domain and E=ref R. For every
nonzero M∈E the functor

    Hom_R(M,−): E ≃ ref End_R(M)

is an equivalence in our regular-module convention. At height one M is
nonzero finite free. Iyama–Reiten Proposition 2.4(2)(i) therefore applies
with Λ=R, initially using R-duality; Proposition 2.4(3) makes End_R(M)
symmetric over R, identifying its regular-module duality with R-duality.
The convention check is in the preceding ring-extension note.

Conversely, if a nonzero ring A satisfies Ψ(proj A)≃E, the image N of
the regular A-module is a nonzero object of E and full faithfulness gives
A≅End_R(N). In particular the ring A acquires a central R-action and is
finite over R. Thus, as abstract rings, all representatives are precisely

    {End_R(N) : 0≠N∈ref R}.

No requirement R∈add N occurs. An equivalence that is not initially
R-linear transports the scalar structure through the endomorphism-ring
identification; a prescribed scalar structure should not be silently fixed.

Source: Osamu Iyama and Idun Reiten, *Fomin-Zelevinsky mutation and tilting
modules over Calabi-Yau algebras*, arXiv:math/0605136v3, Amer. J. Math.
130 (2008), 1087–1149. Local source
`references/items/arxiv/math-0605136v3/source/arxiv-source.tex`, lines
624–663. In particular lines 624–629 specify R-duality, and lines 632–643
state the equivalence and symmetric-algebra assertions.

## Classification of minimal representatives in the complete local case

Assume now R is complete local. The category ref R is Krull–Schmidt:
endomorphism rings of finite R-modules are finite over the complete local
ring, hence semiperfect. An indecomposable M has local endomorphism ring.

**Theorem.** The minimal compatible representatives inside E are exactly

    add M,       M∈ind(ref R).

Their minimal ring Morita classes are the classes of End_R(M), with possible
repetitions as M varies. Every representative contains a minimal one.

**Proof.** Each add M is a representative by the normal-domain theorem.
Because End_R(M) is local, every object of add M is a finite direct sum
of M. Consequently every nonzero full additive summand-closed subcategory
of add M is all of add M, proving minimality. Conversely, a nonzero
representative U⊂E contains a nonzero object and hence one of its
indecomposable summands M. It therefore contains the representative add M.
Minimality forces U=add M. ∎

This class thus always has minimal representatives. It need not have a
least one, nor a unique minimal Morita class.

**Leastness criterion.** The following are equivalent:

1. The class of R has a least compatible representative.
2. ref R=proj R.
3. R is regular and dim R≤2.

For (1)⇒(2), add R is a minimal representative. A least representative
must therefore be add R. But any nonfree indecomposable M gives another
minimal representative add M with add R∩add M=0, by Krull–Schmidt.
Hence there are no such M and every reflexive module is free.

For (2)⇒(3), Ω²_R(k) is reflexive, where k is the residue field. To see
this directly, it is torsionfree and at every localization its depth is
at least min(2,depth R_p), by two applications of the depth lemma. Normality
implies S₂ for R, so Ω²_R(k) is S₂ and reflexive. It is free under (2),
which gives pd_R k≤2. The Auslander–Buchsbaum–Serre characterization
then makes R regular of dimension at most two. This also covers the
vanishing second syzygy in dimension zero or one.

For (3)⇒(2), R has global dimension at most two. A reflexive module is
a second syzygy, obtained by dualizing a finite presentation of its dual.
Dimension shifting makes it projective, and hence free over the local R.
Finally, when E=add R any nonzero representative inside E is all of E,
which proves (2)⇒(1).

Checked classical inputs: Stacks Project, tag 0AVB (finite modules over a
Noetherian normal domain are reflexive exactly when torsionfree and S₂),
tag 00OC (finite projective dimension of the residue field characterizes
regularity, with global dimension equal to dimension), and tag 0B3N
(reflexive modules on a regular scheme of dimension at most two are
locally free):

- https://stacks.math.columbia.edu/tag/0AVB
- https://stacks.math.columbia.edu/tag/00OC
- https://stacks.math.columbia.edu/tag/0B3N

**Uniqueness up to Morita equivalence.** There is exactly one minimal
Morita class if and only if every indecomposable reflexive R-module has
rank one.

Indeed a rank-one reflexive M has End_R(M)=R: inside K=Frac(R), its
endomorphisms preserve every M_p at height one, giving End_R(M)⊂∩R_p=R,
and the reverse inclusion is scalar multiplication. If an indecomposable
M has rank r≥2, its endomorphism ring Γ is local and
K⊗_RΓ≅M_r(K), so Γ is noncommutative. A ring Morita equivalent to a
commutative local R has the form M_n(R); locality forces n=1. Thus Γ
is not Morita equivalent to R. The preceding classification proves both
directions.

All representatives in these normal-domain classes are coherent. The
maximum ref R has kernels and cokernels: kernels are module kernels and
cokernels are R-double duals of module cokernels. Use the normal-domain
reflection in Iyama–Reiten, lines 624–625, and coherence descent. Thus
coherent restriction does not change any of the preceding conclusions.

## Dimensions one, two and higher

### DVRs and regular surfaces

For a DVR R, ref R=proj R=add R. Every ring in its class is isomorphic
to M_n(R), n≥1. The same conclusion holds for a regular local ring of
dimension two. Completeness is unnecessary for these two assertions:
finitely generated projective modules over a local ring are free.

### Singular normal surfaces

For a complete normal local surface R, ref R=CM R, where CM denotes
maximal Cohen–Macaulay modules. Thus every indecomposable CM module gives
a minimal representative. If R is singular, no least representative exists
by the criterion above. Unique minimal Morita type is a separate issue.

Let k=C and S=k[[s,t]]. For a cyclic group of order n+1 acting by
diag(ζ,ζ⁻¹), the invariant ring is

    R_n=k[[u,v,w]]/(uv−w^(n+1)),       n≥1.

Auslander's correspondence gives n+1 indecomposable CM modules, all of
rank one because the irreducible representations are characters. Thus
there are n+1 distinct minimal compatible representatives but just one
minimal Morita class, represented by R_n. There is no least representative.

For comparison, take G=Q₈⊂SL₂(C), generated by

    a=diag(i,−i),       b=[[0,1],[-1,0]],

and R=S^G. This is the normal surface quotient of type D₄. The group has
four one-dimensional irreducibles and one two-dimensional irreducible V.
Auslander's correspondence gives five indecomposable CM modules, including

    M(V)=(S⊗_C V)^G,       rank_R M(V)=2.

The rank criterion yields exactly two minimal Morita classes: R and
End_R(M(V)). There are five minimal compatible representatives. In
particular nonuniqueness up to Morita equivalence already occurs in
dimension two.

For the representation facts, Q₈/{±1}≅C₂×C₂ gives four characters, and
the displayed two-dimensional representation is irreducible: the two
eigenlines of a are exchanged by b. Their squared dimensions sum to eight,
so the list is complete. No finite computation is used.

Checked primary source for the module correspondence and ranks: Ryu
Tomonaga, *Cohen-Macaulay representations of invariant subrings*,
arXiv:2403.19282v2. Local source
`references/items/arxiv/2403.19282v2/source/Cohen-Macaulay_representations_of_invariant_subrings.tex`:
lines 130–137 state the classical Auslander result CM(S^G)=add S and
the skew-group endomorphism theorem; lines 1076–1082 prove the needed
endomorphism theorem in the paper's generality; lines 1114–1153 construct
the projectivization/invariants equivalence; lines 1164–1180 identify the
indecomposables M(V) and prove rank_R M(V)=dim_C V. The classical case
here sets l=k=C with trivial field action and a small finite subgroup;
both displayed groups have no nontrivial pseudoreflections.
Public source: https://arxiv.org/abs/2403.19282v2.

### Regular rings of dimension at least three

The explicit construction of claim 84 extends to any regular local ring
R of dimension d≥3. For a regular system of parameters x₁,...,x_d, put

    M=coker(R --(x₁,...,x_d)ᵗ→ R^d).

It has rank d−1, is free away from the maximal ideal and has depth d−1
at that ideal, hence is reflexive and nonfree. A lifted endomorphism A
satisfies Av=vb. Modulo m², independence of the parameters forces A mod m
to be scalar, so End_R(M) is local by Nakayama and the Hopfian property.
It is generically M_{d−1}(Frac R), hence is not Morita equivalent to R.
This works in mixed characteristic as well. For d=3 and a power series
ring, it is the earlier Ω²(k) construction.

Thus even a regular complete local ring has multiple minimal Morita
classes from dimension three onward. For an arbitrary complete normal
local ring of dimension at least three, the leastness criterion still
excludes a least representative; no general classification of all ranks
of its indecomposable reflexives is asserted here.

## The simple Ext recipe already changes over a DVR

Fix a field k, a nonzero basic finite-dimensional k-algebra B and

    R_d=k[[t₁,...,t_d]],       Λ=R_d⊗_k B,       d≥0.

View each right B-simple S_i and left B-simple L_i as a Λ-module via
Λ/(t₁,...,t_d)Λ=B. They exhaust the simples on the respective sides.

The central regular sequence t₁,...,t_d gives

    Ext_Λ^q(S_i,Λ)=0                                  (q<d),
    Ext_Λ^(d+j)(S_i,Λ)≅Ext_B^j(S_i,B)                 (j≥0),

and the analogous formula for left modules.

**Proof.** The Koszul resolution gives Ext_Λ^q(B,Λ)=0 for q≠d and
Ext_Λ^d(B,Λ)≅B as B-bimodules. The change-of-rings spectral sequence
Ext_B^p(S_i,Ext_Λ^q(B,Λ))⇒Ext_Λ^(p+q)(S_i,Λ) has a single nonzero
row, giving the asserted isomorphisms. Apply the opposite argument on
the left. ∎

Define K_d(Λ) to contain the primitive labels with nonzero Ext in degree
d or d+1 from the corresponding right or left simple into the regular
module. Then K_d(Λ)=K(B), the original degree-0,1 support of claim 16.

**Constant-family corner criterion.** For e=Σ_{i∈T}e_i,

    (−)e: ref Λ ≃ ref(eΛe)    ⇔    K_d(Λ)⊆T.

The proof uses both canonical centralizer maps. Since R_d is flat over k,
Hom between finite B-modules commutes with extension to R_d. Thus the
two centralizer maps for (Λ,e) are the scalar extensions of those for
(B,e), and they are isomorphisms exactly when the original maps are.
For rings finite over the central Noetherian R_d, the same duality
calculation as in claim 16 identifies the two-centralizer condition with
the corner reflexive equivalence: it makes Λe reflexive over eΛe and
identifies Λ with End_eΛe(Λe), so the enlargement theorem applies. The
converse follows by full faithfulness and reflexivity of the image of Λ.
All relevant modules are finitely presented on both sides here.

Hence the passing corners form the same Boolean interval as for B, and
the least passing corner is R_d⊗_k B_min. This is a statement about corners
of the given Λ. It is not a least-ring theorem for the entire equivalence
class: B=k and d≥3 gives precisely the regular-ring obstruction above.

For a concrete failure of the unshifted test in dimension one, take

    B=k(1→2→3),       Λ=k[[t]]⊗_k B,       e=e₁+e₃.

All Hom groups from simples into Λ vanish, since Λ is t-torsionfree.
The right Ext¹ support is {3}, since soc B consists of copies of S₃;
the left support is {1}. Thus the unshifted recipe selects {1,3}.
But the distinct projectives e₂Λ and e₃Λ become isomorphic after
restriction to eΛe: both restrict to the projective at vertex 3. Thus
restriction cannot be an equivalence on reflexives. The shifted degrees
1,2 detect the missing middle vertex, as the criterion proves.

For d≥2, all the original degree-0,1 simple Ext groups vanish, so that
recipe would select the zero corner for every nonzero Λ of this form.

## Boundaries and canonical implications

Claim 85 classifies minimal compatible representatives in the class of
a complete Noetherian normal local domain, gives the exact leastness
criterion, and distinguishes Morita uniqueness by ranks. Claim 86 records
the Ext shift and the constant-family corner criterion, including failure
of the unshifted recipe already over a DVR. Claim 84 retains its explicit
local endomorphism construction, now with the regular d≥3 extension.

These results do not classify minima for arbitrary orders over a complete
DVR, nor assert that every such class has or lacks a unique minimum.
The exact shifted criterion proved here is for the constant families
R_d⊗_k B. Normality of the commutative ring in the first part is essential
to the proof and has not been dropped for singular one-dimensional rings.
