# One ordinary module remembers the self-embedding

Date: 2026-12-16T12:09:21+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use left modules over any field k. Write D for k-duality and
underlined End for endomorphisms modulo maps through projectives.
Use the [five-level construction](2026-12-12-gorenstein-symmetry-simplified-proof.md),
allowing the changes of Euler form and positive powers. Let A=H⁰L,
F the resulting embedding on finite A-modules and T₀ its multiplicity
matrix, with simple images as columns. Take the gluing shift d≥3
sufficiently large, as in the [bounded quotient theorem](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md).
Let R be the final ordinary algebra.

**Reconstruction.** There is a finite left R-module M=⊕ M_i, with one
indecomposable summand for each vertex of A, such that

    Ext_R^{>0}(M,R) = 0,                 thick_{D_sg(R)}(M) = D_sg(R),
    End_underlined_R(M)ᵒᵖ ≃ A,          Ext_R^i(M,M) = 0  (1≤i≤d−2),
    D Ext_R^{d−1}(M,M) ≃ F(A)            as A-bimodules.              (1)

The right action on F(A) comes from right multiplications on A.
The two actions on the dual extension group are specified in §3.
In particular F is recovered by tensoring with the indicated bimodule.
This uses the **marked** module M. No uniqueness of the choice of M
from R is asserted. None of the M_i is Gorenstein-projective.

In the enhanced singularity category the reconstruction is stronger.
With Θ_L the inverse dualizing bimodule and P_f the bimodule of the
derived action f, put

    T = T_L(Θ_L P_f[d−1]).

This is a smooth locally finite connective dg algebra with H⁰T=A.
Both ordinary singularity categories are obtained from this one T:

    D_sg(left R)  ≃ per(left T)  / D_fd(left T),
    D_sg(right R) ≃ per(right T) / D_fd(right T).                     (2)

Here fd means finite total cohomology. Moreover

    τ_{≤0} REnd_{D_sg(left R)}(M)ᵒᵖ ≃ T                              (3)

as dg algebras, with the usual connective truncation. Thus the positive
part of the singular maps starts with F(A) dualized, while the whole
nonpositive part gives the smooth dg algebra.

There is an ordinary right-sided consequence with the very same
multiplicities. Put M_i*=Hom_R(M_i,R), an ordinary right module.
After sufficiently many syzygies there are stable isomorphisms

    Ω^{a+d} D M_j ≃ ⊕_i (Ω^a M_i*)^{(T₀)_{ji}}        (a≫0).        (4)

The splitting is on the right. The module exhibiting the gap and the
matrix in (1) is on the left. The two formulas are related by the two
different quotient maps on singularity categories.

## 1. Killing the two subcategories in either order

We use the notation of the [bounded localization proof](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md#3-serre-duality-descends-to-a-quotient-onto-the-same-category).
In the smooth proper category 𝓒 with Serre equivalence S and Λ=S⁻¹,
write 𝓤=per left R, 𝓥₀=(Λ𝓤)^⊥, 𝓦=S𝓥₀=𝓤^⊥, and

    r : 𝓒 → 𝓑=Dᵇ(R-mod),           q : 𝓒 → per T.

The first is localization by 𝓦. The second is q₀Λ for q₀ localization
by Λ𝓤, so q kills 𝓤. The full category 𝓦 identifies with D_fd(T)
under q. On 𝓤 the first map identifies 𝓤 with the perfects. The
localization q is onto without adding summands since K_{−1}(𝓤)=0.
Indeed the Bass presentation of K_{−1} reduces modulo the nilpotent
radical by nil-invariance of K₀ on the polynomial and Laurent polynomial
rings. On the split semisimple quotient the answer is zero since finite
projectives over the corresponding one-variable rings over k are free
on each basic factor. Apply nonconnective localization and the dense
subcategory theorem, as in [the compact quotient argument](../../gorenstein-symmetry-proof/notes/2026-12-04-151440-gorenstein-symmetry-at-excess-one-and-nonsingular-cartan-matrix.md).

Consequently killing both 𝓤 and 𝓦 gives precisely the first equivalence
in (2). For the other side put H=Θ_T⊗_T−, h=H[d], let v be right adjoint
to h, and write 𝓘 for the bounded complexes of finite left injectives.
We have

    r S ≃ N r,        N=DR⊗_R−,               q Λ ≃ H q.

The first equality is (5) of the bounded localization proof, the second
is the [projection formula on the ambient quotient](2026-12-16-105550-recovering-the-quotient-by-injectives-from-the-tensor-algebra.md#1-a-general-lemma-on-a-smooth-proper-category).
Thus 𝓑/𝓘 kills S𝓤 and 𝓦 in 𝓒. Apply Λ first and then q to identify
this quotient with

    per T / thick(H D_fd(T)).

Under perfect duality RHom_{Tᵒᵖ}(−,T), the finite right modules
correspond exactly to H D_fd(left T), since for a finite left module Z
one has H Z≃RHom_{Tᵒᵖ}(DZ,T) by the perfect diagonal. In particular
this subcategory is thick. Dualizing on both sides gives the second
equivalence in (2). Under the identifications the two maps out of
the left singularity category become

    per T / D_fd(T) ⇉ per T / H D_fd(T),
    identity on 𝓑  ↦  H,               N on 𝓑  ↦  identity.          (5)

Indeed an object rX is sent to qΛX in the first case and to qΛSX
in the second. Here D_fd(T)⊂H D_fd(T) since h v=1 and v preserves
finite objects.

For context, the description of a singularity category by the quotient
of perfect dg modules by finite ones has a close antecedent for ordinary
idempotent corners in [Kalck–Yang](https://arxiv.org/abs/1803.08192v1),
local `arxiv-source.tex` lines 926–962. The present identification uses
a smooth proper ambient category and specifies both arrows (5).
The same quotient occurs in the construction of higher cluster
categories by Amiot and Guo, see [Guo](https://arxiv.org/abs/1005.3564v2),
local `arxiv-source.tex` lines 114–145, 250–272. Here v is fully
faithful with proper image. The Calabi–Yau hypothesis of that theorem
is absent.

## 2. The graded maps in the left quotient

Write 𝓠=per T / D_fd(T) on the left. For P,Q∈per T there is a natural
triangle

    D RHom_T(HQ,P) → RHom_T(P,Q) → RHom_𝓠(P,Q) → .                  (6)

To prove it, put 𝓥=D_fd(T) and write E_P=RHom_T(P,−)|𝓥. For Z∈𝓥
there is a natural equivalence

    RHom_T(Z,Q) ≃ D RHom_T(HQ,Z) = D E_{HQ}(Z).                     (7)

For finite Q, use H ⊣ v[d] and the right Serre duality v[d] on
𝓥, proved in the [tensor algebra calculation](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md#2-the-projection-and-the-serre-pairing).
More explicitly RHom_T(HQ,Z)≃RHom_T(Q,vZ[d]), which pairs with
RHom_T(Z,Q) by composition and the Serre trace. For general Q truncate
it below −m. It is bounded above and locally finite, so these lower
truncations belong to 𝓥. In each fixed degree the first Hom stabilizes
because Z is perfect and the second because vZ[d] is bounded below.
This proves the claim with the same pairing.

As in [the computation of the dual localization](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md#2-dualizing-the-quotient-of-a-smooth-proper-category),
the fibre of the quotient map on Hom is the derived tensor

    D E_{HQ} ⊗_𝓥 E_P.

Its evaluation into D RHom_T(HQ,P) is an equivalence. The dual map is
full faithfulness of P↦E_P on the opposite of per T by Koszul duality.
The values of E_P and E_{HQ} are finite and the graded maps between
perfects are locally finite, so all double duals here are valid degree
by degree. This proves (6).

Write P_i=T e_i for the vertex projectives. We have

    hP_j ≃ ⊕_a P_a^{(T₀)_{ja}}.                                    (8)

Indeed h on inductions is induced from g, the left adjoint of f. On
the L-projectives g has exactly these rows by the vertex formula.
In (6) for X=P_i, Y=P_j the first term is in degrees ≥d, the second
in degrees ≤0. Thus in all degrees n,

    Hom_𝓠(P_i,P_j[n]) =
        Hⁿ(e_i T e_j)                               for n≤0,
        0                                            for 1≤n≤d−2,
        D Hom_T(hP_j,P_i[d−1−n])                     for n≥d−1.     (9)

The nonpositive comparison is induced by the dg quotient functor.
Applied to the sum of the P_i, it gives (3) for that generator, as
an algebra statement. No multiplicative splitting of (6) is required.

## 3. From projectives over T to ordinary modules

Realize the finitely many P_i in the ordinary left singularity category
by (2). After a single common shift, they are all finite modules M_i
with Ext_R^{>0}(M_i,R)=0. Indeed truncate bounded-above projective
resolutions far enough to the left and use finite left regular injective
dimension. Remove all projective summands. For these representatives

    Hom_𝒮(M_i,M_j[n]) =
       Hom_underlined_R(M_i,M_j)       for n=0,
       Ext_R^n(M_i,M_j)                for n>0,                     (10)

where 𝒮=D_sg(left R). This follows from the evaluation triangle
for singular maps since M_i* is a module, M_i* ⊗ᴸ_R M_j is in
nonpositive degrees, and the degree-zero evaluation has image the maps
factoring through projectives. The shift has no effect on the graded
endomorphism algebra or its dg model. Each M_i has stable endomorphism
ring k by (9) and directedness of A, hence is indecomposable after the
removal. The entire direct sum generates since T generates per T.

Write P=⊕P_i=T. At degree d−1, (9) identifies D Ext_R^{d−1}(M,M)
with Hom_T(hP,P). Via h ⊣ v this is

    Hom_T(P,vP) = H⁰(vP) ≃ F(A),

using restriction of v to L and H⁰T=A. This identification is
bimodule-linear. To spell out the conventions, write R_a for right
multiplication by a∈A on P in degree zero and use the corresponding
stable maps on M. For ξ in the dual of the positive extension group put

    (a ξ b)(x) = ξ(R_a x R_b).

Both actions on x factor through stable maps by the two vanishings
Ext_R^{>0}(M,R)=Ext_R^{>0}(R,M)=0. By naturality of (6), if ξ corresponds
to y:hP→P, this action sends y to R_b y h(R_a). On its adjoint P→vP
this is postcomposition by v(R_b) and precomposition by R_a. Under
evaluation at 1 the actions are exactly the left A-action and F(R_b).
This proves (1) and (3), including the identification of the tensor
functor X↦F(A)⊗_A X with F by finite presentations.

For instance the [coherent category, rank and twist](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md)
can now be read from the following ordinary graded algebra using just M:

    T_{End_underlined(M)ᵒᵖ}(D Ext_R^{d−1}(M,M)).

For the original embedding one can pass to its source corner and
[recover the stability charge by the two poles](2026-12-16-114129-one-forbidden-pair-of-letters-and-the-two-poles-of-the-hilbert-series.md).
This last description concerns the original twist. Replacing the
embedding by a power gives the corresponding Veronese grading.

## 4. The right modules and the two orthogonals

In (5) the image of M_j under the first arrow is the image of H P_j
up to the common shift. By (8) it is the sum of the images of M_i
under the second arrow, shifted by −d, with multiplicities (T₀)_{ji}.
In 𝓑/𝓘 the second arrow uses N M_i ≃ D M_i*. Apply k-duality to get

    D M_j ≃ ⊕_i (M_i*[d])^{(T₀)_{ji}}           in D_sg(right R).

This proves (4) by stabilization. Explicitly maps of modules in the
singularity category are the direct limit of stable maps of their
simultaneous syzygies. Take representatives of the isomorphism and
its inverse and go far enough for the two identities to hold. Further
syzygies preserve the stable identities.

To see that every M_i is outside the Gorenstein-projectives, use the
[intrinsic orthogonality test](2026-12-16-120843-a-comparison-triangle-for-opposite-tails-of-singular-maps.md). Under (5) the relevant targets
include every compact K∈ker h. For such K we have

    RHom_𝓠(P_i,K) ≃ RHom_T(P_i,K)

by (6). If these were all zero for a given i, the module D(e_i T)
would be right orthogonal to all compact K by k-duality. The compact
kernel generates the large kernel by the [induced tests](2026-12-16-105550-recovering-the-quotient-by-injectives-from-the-tensor-algebra.md#4-a-presentation-a-retract-and-the-degree-two).
It would follow that D(e_i T)∈im v on D(T). Its degree-zero cohomology
D(e_i A) would belong to im F by the vertex formula, also for unbounded
inputs. A finite-dimensional image forces finite-dimensional input.

But no indecomposable injective of A is in that image. It suffices
to treat the original F since powers have smaller images. At vertices
i≠t the injective D(e_i A) vanishes at the terminal vertex t, whereas
F is strictly positive on nonzero objects. For i=t the terminal
dimension is one, forcing any preimage to have total dimension one
by the common copy at t. Its image would have source dimension one.
The source dimension of D(e_t A) is greater than one by the independent
label units from p to t. This contradiction proves the claim.

As another consequence neither vanishing test for cluster tilting
with this generator and range 1,…,d−2 suffices to characterize add M.
Take a nonzero target with eventual positive vanishing and shift it far
enough to the right in the argument Hom_𝒮(M,−[i]) to make all these
groups zero. It can also be made to have zero maps from M in degree
zero, so cannot belong to add M. For the other direction shift a
nonzero source of eventual negative vanishing so that Hom_𝒮(−,M[i])
vanishes throughout the same range including zero. Both kinds of
objects exist by the [two localizations](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md).
This distinguishes the example from the Calabi–Yau situation described
in §1.

## 5. A short obstruction after finding M

Independently of the origin of R, suppose the left regular injective
dimension is finite. Suppose M is a sum of nonprojective finite left
modules M_i with Ext_R^{>0}(M_i,R)=0 and local stable endomorphism rings,
and (4) holds with a nonnegative matrix having a row of sum at least
two. Then the other regular injective dimension must be infinite.

Indeed if both regular dimensions were finite, field duality would
interchange the two singularity categories contravariantly since
bounded complexes of injectives and perfects would coincide. The
derived regular dual would also do so. For the latter, resolve by
bounded-above finite projectives and use bounded injective dimensions
on both sides to see biduality. More explicitly it holds for perfect
truncations. The omitted tails in degrees ≤−m have duals in degrees
≥m whose duals in turn have upper bound id(R_R)−m. Thus the comparison
is invertible in every fixed degree. On M_i the regular dual is M_i*
by the Ext hypothesis. By (10) each M_i is nonzero indecomposable in
the left singularity category. Both dualities must therefore give
nonzero indecomposables, contradicting the row of (4) after passing
to the right singularity category. This is an obstruction for any
such modules, with no need to calculate the infinite dimension itself.
