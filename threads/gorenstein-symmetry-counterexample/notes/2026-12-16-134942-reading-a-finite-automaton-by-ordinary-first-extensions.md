# Reading a finite automaton by ordinary first extensions along one Auslander–Reiten sequence of translates

Date: 2026-12-16T13:49:42+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Work over any field k. Here is a feature of the mechanism that lets
an embedding reproduce all the arrows of the original algebra.
One can make the very same operation read successive pairs of
letters of two words. It measures the ranks of the resulting
matrices by Hom in the coherent heart and by ordinary Ext¹ for
one fixed Gorenstein-asymmetric algebra.

## 1. The finite input and the realization

Let Σ be a finite alphabet of size b. A linear representation of a
weighted finite automaton on pairs of letters consists here of a
finite-dimensional state space V with matrices B_{ij}:V→V for i,j∈Σ
and a final row l:V→k. Use integer matrices and row, reduced to k.
Vary the initial column ξ∈V. Form the b^h by b^h matrices

    D₀(ξ)=(lξ),           D_{h+1}(ξ)=(D_h(B_{ij}ξ))_{i,j∈Σ}.

Thus the entry at a pair of words of length h is the final value
after reading the letters in parallel. Several automata can be used
at once by direct sum with the final rows juxtaposed. Define

    a_h(ξ)=dimₖ ker D_h(ξ).

**Realization theorem.** In the five-level construction one can choose
the presentation with finitely many additional definitions, retaining
the seventeen vertices of its directed algebra A. This works for any
sufficiently large value of the original size parameter. Write F for
the resulting exact fully faithful embedding, T₀ for its multiplicity
matrix, and v,w for the consecutive line vertices 0,1. Let t be the
outside sink. The construction gives a linear family of arrows
y(ξ):v→w, injective as a map of coefficient spaces, and a family
of bricks L_ξ with the following properties.

There is a connected split basic finite-dimensional algebra R with
finite left and infinite right regular injective dimensions. It has
indecomposable nonprojective Gorenstein-projectives G_m, m≥0, of
least syzygy period two, with G_{m+1} the Auslander–Reiten translate
of G_m in that exact category. There is a family N_ξ of ordinary
left R-modules on a fixed vector space with action matrices affine
linear in ξ. Write 𝓗 for the coherent heart, Φ for its twist. Then

    e_m(ξ) := dimₖ Ext¹_R(G_m,N_ξ)
            = dimₖ Hom_𝓗(L_ξ, Φ^{m+1} S_t)
            = (T₀^{m+1})_{vt} − Σ_{h=0}^m (b^h−a_h(ξ)) (T₀^{m−h})_{tt}.   (1)

In particular for rational functions U,V₀ independent of ξ,

    Σ_{m≥0} e_m(ξ) zᵐ = U(z) + V₀(z) Σ_{h≥0} a_h(ξ) z^h,           (2)
    V₀(z) = ((I−zT₀)⁻¹)_{tt},
    U(z)  = (T₀(I−zT₀)⁻¹)_{vt} − V₀(z)/(1−bz).

The G_m and R are fixed for the entire family. In the singularity
category, N_ξ for ξ≠0 is indecomposable up to projective summands,
and its isomorphism class distinguishes the projective parameter [ξ].
More precisely N_ξ has zero positive Ext to R and has exactly one
indecomposable nonprojective summand with multiplicity one.
The formula is unchanged if one discards its projective summands.

These conclusions hold for matrices of initial states Ξ=(ξ_{ij}) of
size s by r as well, apart from the brick, indecomposability and
parameter separation assertions. Use the block matrix
(D_h(ξ_{ij})) with r b^h columns, replace the first term of (1)
by r times itself and b^h by r b^h. The initial state size can
vary with **the same** R and G_m.

## 2. Placing the recursion in the embedding

Use the [five levels and extra definitions](2026-12-12-gorenstein-symmetry-simplified-proof.md#the-steps-and-their-operators).
We give the changes explicitly. There is no need for an additional
vertex or step. The input to the old step 0→1 on F X is
(H⊗X)⊕X_v, the output (H⊗X)⊕X_w, with X the sum of the old label
spaces. A step letter acts on the common H part and is zero on
the extra blocks. Choose b distinct coordinates of H indexed by
Σ and a further coordinate *. For each basis vector of V reserve
a distinct tag for a defined letter Y_j before assigning unused
tags. Let y_j denote its **old** step arrow 0→1 and y(ξ)=Σ ξ_j y_j.

For the **operator** of the defined letter in F prescribe on the
common part, linearly in ξ,

    Y(ξ) = Σ_{i,j∈Σ} E_{ij} ⊗ y(B_{ij}ξ)  +  E_{**} ⊗ (lξ)e_t.      (3)

In the formula the y's on the right are old arrows, with only the
indicated old input and output labels v,w. The new operator is the
same at every step. To realize these definitions, the old column
G₁ on the first slot already contains every old step arrow indexed
by its tag. For the tag τ of y_j the expression T_{1,τ} G₁ acts
by y_j on the first-tag corner and identically on the remaining
slots in that corner. Multiply on both sides by H-matrix units
placing one such entry in position i,j. Each matrix unit is a
product of position units x_a f_c. For the last term use the
label projection Z_t and the indicated diagonal unit. This uses
the tag as an **index** into G₁. It never requires the operator
being defined on the right side of a definition. The distinction
is precisely the one used for the [paths which reproduce themselves](2026-12-12-gorenstein-symmetry-simplified-proof.md#providing-the-paths).

For completeness these additions preserve the hypotheses of the
derived and ordinary realization. Fix the integer data first. Write
each product and sum by a sequence of binary operations with fresh
defined letters, using separate copies for repeated terms and signs
for subtraction. For a zero use a zero definition. These are just
the long definitions in the presentation, with u as padding.
Their number is bounded independently of the size parameter since
the number of positions is fixed. The step-tag count remains
O(m₀) before padding when the original position dimension is m₀,
and the row bound remains c m₀²+c_B(m₀+1) with c independent of
the number B of coefficient blocks. In fact each new definition
has no free position index. Its incidental slides, tests and
commutations use the same lists as before. Assign the rows and set
the two lengths of coefficient tables **after** these choices.
All new laws fit the zero-one difference convention. The same path
families for old step arrows cover all tags, including the new ones.

In the normalization of assignments each new definition after the
slides is removed by varying its own letter, in definition order.
The column G₁ is an earlier variable and a change of the new
operator cannot change a tag index. This is the
[extra definition step](2026-12-12-gorenstein-symmetry-simplified-proof.md#removing-structural-values)
of the original proof. The linear dependence tests use all the
final line equations, so no independence assumption on the new
definitions enters. The matrix diagram recognition and the
three-term tests use only the unchanged outside units. This verifies
the same hypotheses for the [transfer and lift](2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md)
and the [one-coordinate elimination](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md).
In particular one still has the sphere realization used below.
The old arrows remain linearly independent because every equation
of the ordinary algebra has path length at least two.

## 3. The elementary rank formula

For a matrix Ξ of states denote by Y_Ξ(X) the matrix of old arrows
y(ξ_{ij}) acting from X_v^r to X_w^s. Formula (3) gives, up to
permuting blocks and adding zero rows and columns,

    Y_Ξ(FX) = Y_{BΞ}(X) ⊕ ((lξ_{ij}) ⊗ 1_{X_t}),

where BΞ expands every entry into its b by b array of successor
states. Repeating this identity, the final block at depth h is the
matrix of the D_h on the given states, up to permutations of words.
The remaining old arrows act by zero on a simple. Consequently for
any simple S_j,

    rank Y_Ξ(F^{m+1}S_j)
      = Σ_{h=0}^m rank (D_h(ξ_{ab})) (T₀^{m−h})_{tj}.              (4)

In particular take L_Ξ=coker((Ae_w)^s→(Ae_v)^r), with the map
represented contravariantly by the entries of Y_Ξ. Mapping L_Ξ
into X gives precisely ker Y_Ξ(X). This proves the Hom formula
in (1), including its matrix version, by the [fully faithful heart
embedding](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md). For a single state this is a brick, since
its generator at v spans the entire one-dimensional space there
by directedness. Even L₀=Ae_v is a brick. The family of bricks
here means the indicated collection of cokernels. No constant
dimension is required for these A-modules.

## 4. Ordinary Ext¹

Choose p=2 in the [periodic construction](2026-12-16-124905-periodic-syzygies-with-exponentially-growing-auslander-reiten-translates.md), with d sufficiently
large and odd. Its sphere is S³. Write 𝒮 for the **left** singularity
category of the resulting ordinary algebra R and

    U=T⊗k[t₀],         |t₀|=−2,          P_i=Ue_i.

Here T is the smooth connective tensor algebra before the sphere
product. Denote the image of P_i in 𝒮 by the same symbol.
Write JX for the image of an A-module X in the periodic subcategory.
Under Laurent extension it is X⊗k[t₀,t₀⁻¹]. By the
[comparison with a periodic variable](2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md#1-laurent-extension),

    Hom_𝒮(P_i,JX)=X_i,               Hom_𝒮(P_i[1],JX)=0.             (5)

The first identification takes precomposition by an old arrow to
its actual action on X. Indeed the maps of vertex projectives
come from H⁰U=A and Laurent extension is functorial.
By the [singular maps calculation](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#2-the-graded-maps-in-the-left-quotient)
the Hom between P_i in degree zero is exactly the old algebra
with the projective variance, and all degree-one groups vanish.
This applies to the product as well, with shift d+3. Equivalently
use the same comparison triangle there, since the shifted inverse
dualizing action on vertex projectives still has the given rows.

Choose a common shift j making all P_i[j] represented in 𝒮 by
torsionless finite modules M_i with Ext_R^{>0}(M_i,R)=0. This
is possible by taking sufficiently deep simultaneous syzygies as
[in the ordinary reconstruction](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#3-from-projectives-over-t-to-ordinary-modules).
One more syzygy gives embeddings into projectives. Fix a map
i:M_w→L to a finite projective through which all maps to projectives
factor, by taking a basis of maps to R. It is injective by
torsionlessness. Choose ordinary representatives for the stable
maps M_w→M_v of the basis arrows and extend linearly.

Take N_Ξ to be the cokernel of the injection

    M_w^s → M_v^r ⊕ L^s,           (lift of Y_Ξ, i^s).

It has zero positive Ext to R by the choice of i and the same
vanishing for the M_i. Its dimension is independent of Ξ.
Using a fixed vector-space complement to i(M_w) in L realizes the
cokernel on a fixed vector space with action matrices affine linear
in Ξ. In the quotient one replaces the i(M_w) component by the
negative of the lifted map exactly once. In 𝒮 this module is the
cone of the arrow matrix P_w^s→P_v^r shifted by j.

Take G_m the projective-free Gorenstein-projective representative
of J(Fᵐ S_t)[j]. A common shift does not change the translation
or period assertions. The [relative right Serre formula](2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md)
represents duality against **all** objects of 𝒮 and sends G_m to
G_{m+1}[1], by the chosen parity. Hence

    D_k Ext¹_R(G_m,N_Ξ) ≃ Hom_𝒮(N_Ξ,G_{m+1}),

where D_k is k-duality. Indeed the first extensions are singular maps
in degree one because the source is Gorenstein-projective. Apply
(5) to the cone. The right side is exactly ker Y_Ξ(F^{m+1} S_t),
proving (1) and (2) in full.

## 5. Indecomposability of the target up to projectives

For ξ≠0 take the triangle without the common shift

    P_w ─y(ξ)→ P_v ─a→ Z ─b→ P_w[1].

Mapping P_v into it gives Hom(P_v,Z)=ka, since Hom(P_v,P_w)=0
by directedness and Hom(P_v,P_w[1])=0. Each endomorphism of Z
acts on this line. Those acting by zero have form u b. For each
u:P_w[1]→Z one has b u=0, since End(P_w[1])=k and a section of b
would force y(ξ)=0. Hence the kernel of the action on the line
squares to zero and End(Z) is local with residue k. An isomorphism
between two such cones must carry their a's to one another up
to nonzero scalar, and completion to a triangle isomorphism then
identifies the arrows up to scalar. The slots of V are independent
old arrows, giving the assertion for projective parameters.

The only summands of N_ξ invisible in 𝒮 have finite projective
dimension. Positive Ext to R vanishes, so such summands are
projective, by the last nonzero term of a minimal resolution.
The claim on ordinary summands follows. Since the source is
Gorenstein-projective, removing projective target summands does
not affect (1).

## 6. The limiting rank

Let r₀ be the positive right Perron column of T₀ with sum one,
ρ its positive left row, and λ its eigenvalue. Take λ>b.
The unique normalized matrix rank of the [infinite predecessor
ring](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md) on an element y(ξ) of A is

    rk y(ξ) = (r₀)_t / λ · Σ_{h≥0} (b^h−a_h(ξ)) λ^{−h}.            (6)

This follows from (4) by dividing by dim F^{m+1} S_t and using
Perron convergence. The terms are dominated by a constant times
(b/λ)^h, by the power bound on T₀ and the lower bound on the
denominator. Likewise the limit of λ^{−m} e_m(ξ) is

    ρ_t/ρ(r₀) · (λ(r₀)_v − (r₀)_t Σ_{h≥0} (b^h−a_h(ξ)) λ^{−h}).

For the matrix version make the substitutions following (2).
These are ordinary real ranks of the indicated classes, with
the finite matrix ranks evaluated in the given characteristic.
