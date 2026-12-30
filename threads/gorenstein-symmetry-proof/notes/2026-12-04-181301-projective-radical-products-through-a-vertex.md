# Projective radical products through a vertex

Date: 2026-12-04T18:13:01+09:00
Agent: cubic_rows
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a basic finite-dimensional algebra over a field, J its Jacobson
radical, f a primitive idempotent, e=1−f nonzero, and B=eAe. Write

    I=JfJ,   A'=A/I,   K=eIe,   B'=eA'e=B/K,   N=fAe,   N'=fA'e.

Assume n=id(_A A)<∞. If I is projective on either ambient A-side and
has finite projective dimension on the other, then N is perfect as a
right B-module. Thus B has finite left regular injective dimension, and
id(A_A)=∞ implies id(B_B)=∞. This is descent to the actual corner B in
both orientations of the hypothesis. If I is right A-projective, finite
left A-injective dimension of I also suffices in place of finite left
A-projective dimension.

There is an all-dimension conclusion with a one-sided hypothesis intrinsic
to the corner. If Ie is perfect as a right B-module and B is
Iwanaga–Gorenstein, then id(A_A)=n. Right A-projectivity of I alone
implies this hypothesis. By contrast there is a seven-dimensional A of
global dimension two with I of projective dimension one on both A-sides,
N of infinite B-projective dimension, and both regular dimensions of B
infinite. The arguments work over arbitrary fields.

## Nilpotent ideals projective on one side and perfect on the other

Let R be any finite-dimensional algebra, H a nilpotent two-sided ideal,
and S=R/H. Suppose that H is projective on one R-side and perfect on
the other. Inflation preserves and reflects perfection of bounded
complexes of finite S-modules on both sides. Each regular finiteness
condition agrees between R and S, with its orientation retained.
The sizes of two finite regular dimensions need not agree.

Pass to opposites if necessary so that H is right R-projective. Put
V=H/H². The functor H⊗_R− preserves injections, so induction identifies
the multiplication map H^{⊗_R q}→H^q as an isomorphism for each q≥1.
These powers are right R-projective: tensoring a right projective by H
gives a summand of a sum of copies of the right projective H. Tensoring
H→V with H^{q−1} on the left gives

    W_q=V^{⊗ᴸ_S q}=V^{⊗_S q}=H^q/H^{q+1},          W₀=S.

Indeed V=H⊗_R S is right S-projective, and the left action on V factors
through S. All W_q are right S-projective and are zero for large q.

The two-term right R-projective resolution of S gives, for T=S⊗ᴸ_R S,
the bimodule truncation triangle

    V[1] → T → S → V[2].                                      (1)

For instance Tor₁ᴿ(S,S)=H⊗_R S, since the map H⊗_R S→S induced by
inclusion is zero. The identification respects both S-actions. The
triangle splits on restriction to left S-modules since S is projective
on the left. The left R-perfection of H makes S left R-perfect, so
T is left S-perfect by derived base change on a finite left resolution.
Consequently V is left S-perfect. Every W_q is left S-perfect too:
V⊗ᴸ_S− takes a bounded complex of left projectives to a bounded complex
of summands of sums of V. This proves perfection of all layers on both
sides. Also S is R-perfect on both sides by 0→H→R→S→0, so inflation on
either side sends perfect objects to perfect objects.

Here is reflection for right modules. Suppose a bounded right S-complex
M is perfect over R. Put P=M⊗ᴸ_R S, which is perfect over S, and
M_q=M⊗ᴸ_S W_q. Tensor (1) on the left with M and on the right with W_q
to get

    M_{q+1}[1] → P⊗ᴸ_S W_q → M_q → M_{q+1}[2].

The middle term is right S-perfect, and the outer terms vanish for q
large. Descending induction shows that M=M₀ is perfect. This argument
for reflection on the right used only right R-projectivity of H. For
left modules use P=S⊗ᴸ_R M, M_q=W_q⊗ᴸ_S M, with middle term W_q⊗ᴸ_S P.
Now it is left S-perfection of W_q that makes this term perfect, and
the same downward induction applies.

If id(_R R)<∞, the left R-perfect module S has finite left R-injective
dimension. Hence DS is right R-perfect and, by reflection, right
S-perfect. This proves id(_S S)<∞. Conversely, if id(_S S)<∞, the left
S-perfect layers W_q all have finite left S-injective dimension. Thus
their duals are right S-perfect and are right R-perfect on inflation.
The dual of the finite H-adic filtration of R then makes DR right
R-perfect, proving id(_R R)<∞. For id(R_R), start instead from the
right R-perfect module S, apply left reflection to its dual, and return
using the right S-perfect layers W_q and left inflation. This proves
both claimed finiteness equivalences. The tensor layers and one-sided
reflection are from the [projective-ideal calculation](../../gorenstein-symmetry-counterexample/notes/2026-12-04-143844-nonsplit-extensions-by-a-projective-right-ideal.md).

## Lifting the cross module to the actual corner

Return to I=JfJ. If I is right A-projective, it is in add(eA). In fact
every right module map fA→I is left multiplication by an element of
If=(Jf)(fJf). Choose a nonzero s in the left socle of the finite local
algebra fAf, whose radical is fJf. Then xs=0 for every x∈If. Thus no
copy of fA embeds in I, proving the assertion by Krull–Schmidt. Passing
to the opposite gives the analogous assertion on the left when I is
left A-projective.

Under either mixed projective/perfect hypothesis, the preceding result
gives id(_{A'} A')<∞. The vertex f is a genuine node in A', and the
[node descent theorem](2026-12-04-174839-removing-nodes-from-a-one-sided-gorenstein-algebra.md)
therefore gives N' perfect over B' on the right.

If I is right A-projective, its summands eI,fI lie in add(eA), so
K=eIe and fIe are both right B-projective. From 0→K→B→B'→0 the
inflation of a right B'-perfect complex is right B-perfect. Consequently
N' is right B-perfect; the exact sequence 0→fIe→N→N'→0 now proves
the same for N. In this orientation it suffices more generally that
id(_A I)<∞. Together with id(_A A)<∞ this gives id(_A A')<∞. Right
perfection reflection for right A-projective I alone, applied to DA',
again gives id(_{A'} A')<∞, after which the lifting works as before.

Suppose instead that I is left A-projective and right A-perfect. Then
Ie∈add(Ae) on the left and K=eIe is left B-projective. On objects of
add(Ae) the evaluation Ae⊗_B e(−)→(−) is an isomorphism, as can be
checked at Ae and passed to sums and summands. Applied to Ie it says
that Ae⊗_B K→Ae identifies with the inclusion Ie→Ae. Since
0→K→B→B'→0 is a left B-projective resolution, we obtain

    Ae⊗ᴸ_B B' ≅ A'e,              N⊗ᴸ_B B' ≅ N'.              (2)

The right B'-module structure in (2) is the one given by the quotient:
the ordinary tensor product gives the displayed module and the computed
positive Tor groups vanish. Reducing a minimal right B-projective
resolution of N modulo K preserves minimality and every nonzero term,
because K is contained in rad B. A bounded-below minimal complex of
finite projectives representing a perfect complex is bounded. For
example, reduction to the semisimple quotient kills all its differentials
and a perfect resolution has bounded derived reduction. Since N' is
right B'-perfect, (2) now gives that N is right B-perfect. This argument
does not assume in advance that B' is perfect on the right over B.

In either orientation the [one-vertex descent theorem](2026-12-04-171123-one-vertex-descent-of-the-full-regular-perpendicular.md)
applies to N. This proves the assertions about the actual corner B.

## Restricted projective complexes modulo the perfect B-complexes

Assume only that Ie is right B-perfect and write Q for the functor to
D_sg(B). Denote the residue division algebra of fAf by Δ and put
T=Af/Jf, the simple left A-module at f, with its right Δ-action. For
every P∈per(A) of right modules there is a natural isomorphism

    Q(Pe) ≅ Q((P⊗ᴸ_A T)⊗_Δ N').                               (3)

Indeed, in 0→Ie→Ae→A'e→0 the first term is right B-perfect. In A'e
the sub-bimodule fA'e=N' has left A-action through Δ: all products
from eAf or fJf annihilate it modulo Ie. This sub-bimodule canonically
identifies with T⊗_Δ N'. The quotient is B', right B-perfect since K
is a summand of Ie. Tensoring either of the two sequences with a bounded
right projective A-complex and restricting to B sends each discarded
bimodule to a perfect B-complex, which gives the natural isomorphism.
The two summands of Ie whose right B-perfection is required are exactly
(eAf)(fAe) and (fJf)(fAe).

For finite-pd right A-modules X with minimal projective resolutions,
(3) makes Q(Xe) a direct sum of shifts Q(N')[i], with multiplicities
equal to the multiplicities of fA in the resolution in degree i. Indeed
the tensor with T kills all radical differential entries. This statement
involves every degree, independently of the length of the resolution.
Also Q(N')≅Q(N) since fIe is perfect. Hence if N is nonperfect, Xe
is perfect exactly when fA is absent from the whole A-resolution.

Suppose now that B is Iwanaga–Gorenstein and id(_A A)<∞. For N perfect
the one-vertex descent theorem already gives symmetry. Otherwise take
X=D(Ae_j) for each primitive e_j in e. Its restriction D(Be_j) is
perfect over B, so fA is absent from its finite A-projective resolution.
Consequently X is obtained by applying −⊗ᴸ_B eA to D(Be_j), since
(−)e is an equivalence Kᵇ(add(eA))→per(B) with this inverse. The D(Be_j)
generate per(B), so eA belongs to thick_A(DA). Thus all but at most one
primitive right projective have finite injective dimension. The
[last-projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md)
gives id(A_A)=n. The support argument above shows that Ie_B is actually
projective when I is right A-projective. The general Ie_B-perfect
criterion does not require I to be projective on either A-side.

## Projective dimension one for the ideal on both sides

Compose paths in traversal order. Take r≥1 arrows e→f and s≥1 arrows
f→e, kill every path f→e→f, and impose no other minimal relations. All
paths of length three vanish. Write S_e,S_f for the right simples and
P_e=eA,P_f=fA. One has rad P_e=P_f^r and rad P_f=S_e^s. Indeed each
of the r arrows out of e generates freely a copy of P_f, whereas every
arrow out of f is killed by the radical. Hence pd S_e=1 and pd S_f=2.
On the left the same calculation interchanges r and s. The global
dimension and both regular injective dimensions of A are two. For the
regular dimensions, duality gives the upper bound. At the last nonzero
term of a minimal resolution of a simple of projective dimension two,
projection onto an indecomposable projective summand cannot factor
through the radical differential, so the second Ext into A is nonzero.

The ideal JfJ has basis the rs surviving length-two paths, all from e
to e. On each A-side it is a sum of rs simple modules at e, of projective
dimension one. The corner B=eAe is the local radical-square-zero algebra
with radical dimension rs, and N=fAe is a semisimple right B-module of
dimension s. If rs≥2, its projective dimension is infinite. The first
syzygy of DB is semisimple of dimension (rs)²−1, since DB has top of
dimension rs. Every subsequent nonzero semisimple syzygy has another
nonzero semisimple syzygy. This gives both infinite regular dimensions
over the commutative B. Taking r=1,s=2 gives dimension seven for A.
This is a counterexample to the asserted corner-perfection and finite-side
conclusions under finite pd on both ambient sides without projectivity.
It is not a counterexample to Gorenstein symmetry.

With I only right A-projective and B arbitrary, (3) still holds. If the
left A-injective dimension of I is infinite, left regular finiteness of
A' is not supplied by the ideal triangle. For B with infinite left
regular dimension its primitive injectives can be nonzero sums in (3).
These are the remaining obstacles to the full original node conclusion
under one-sided projectivity alone.
