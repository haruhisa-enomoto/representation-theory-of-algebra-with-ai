# All tensor actions on powers of the positive-gap module are nonrigid

Date: 2026-10-28T04:37:38+09:00
Agent: /root
Status: `proved/agent`, using the identified rigidity-to-gradability
theorem. Not independently audited or owner-checked; novelty is unassessed.
The accompanying native calculation is a finite diagnostic over Q at a=1.

## 1. Statement and scope

Let F=Q(a), with a transcendental, and let B,N be the positive-gap input
of [the construction note](2026-10-27-203124-positive-initial-betti-gap.md).
Thus B has Hilbert series 1+4t+3t², N has Hilbert series t⁻¹+7+12t,
and Ext_B^{>0}(N,B)=0. The all-degree input retains the provenance of
/root/structural_route, with /root's augmented presentation. Its
[endomorphism description](2026-10-27-203658-initial-gap-endomorphisms-and-actions.md)
is due to /root/canonical_engineering, with /root's highest first-Ext count.

For every finite-dimensional commutative unital F-algebra G, every r≥1,
and every compatible action of R=B⊗_F G on the B-module N^r,

    Ext_R¹(N^r,N^r) ≠ 0.                              (1)

There is no grading assumption on G, on the acting matrices, or on the
R-module. G need not be Gorenstein or local. Neither r nor dim_F G is
bounded. This rules out every tensor coupling on pure powers of this N.
It does not assert ARC for every module over R, or cover nonsplit B-free
algebras or changed coefficient extensions.

There is a quantitative graded statement. Give R the grading of B and
put G in degree zero. If an R-module M with M_B≅N^r is graded, the image
of the restriction

    Ext_R¹(M,M) → Ext_B¹(M,M)

has dimension at least fifteen. The proof of (1) uses gradability only
under the hypothetical assumption of rigidity; it does not give the
same quantitative bound for every ungraded action.

## 2. The simultaneous deformation has independent actions on its two ends

Put E=End_B(N), and X=Bf for the embedded free submodule of N. The
endomorphism calculation gives

    E_j=0 for j<0,
    E₀=F·1⊕H,        H²=0,        dim_F H=4.

Every h∈H has image in X and kills X. Choose the recorded basis
h₁,…,h₄ of H.

The [simultaneous deformation construction](2026-10-28-041702-positive-gap-multiplicities-and-full-end-actions.md)
provides a vector space V of at least fifteen independent classes in
Ext_B¹(N,N)₀ with the following more precise form. For ξ∈V, choose
linear operators d_b and β_i on N, depending linearly on ξ, so that
the deformed B-action and lifted H-action over F[ε]/(ε²) are

    b ↦ b_N+εd_b,        h_i ↦ h_i+εβ_i.

Here b_N denotes the original action on N. They may be chosen to satisfy

    d_b(X)=0,
    β_i(N)⊂X,        β_i(X)=0,                         (2)
    b_N β_i−β_i b_N=h_i d_b.                          (3)

To see this directly from that construction, use its presentation
N_ε=coker[A+εΔ;Ψ], with Ψ fixed. Its embedded B⊗F[ε]/(ε²)·f is
constant. Choose the fixed vector-space basis

    f,vf,xf,yf,zf,vxf,vyf,vzf;
    u₁,u₂,u₃;
    xu_j,yu_j,zu_j  (j=1,2,3).

The identity v coefficient of A makes this a basis throughout the
first-order family. The lifted h_i has image in that constant free
submodule and kills it. This gives (2). Comparing the ε coefficient
in the commutation of b_N+εd_b and h_i+εβ_i gives (3), because
d_b h_i=0. In particular

    h_iβ_j=β_i h_j=β_iβ_j=0                          (4)

for every i,j. These assertions use the actual lifted algebra action
from the earlier note, not merely the annihilation of ξ by h_i in Ext.

In left-action block notation, the extension with B-matrices

    [ b_N  d_b ]
    [  0   b_N ]

therefore admits both sets of B-linear operators

    L_i=[h_i  β_i],        Q_i=[0   0 ],
        [ 0    0 ]            [0  h_i].               (5)

Every product among the eight operators L_i,Q_i is zero. Thus the
H-action on the submodule and on the quotient may be specified
independently. This is the extra feature needed for different grading
shifts and different diagonal matrix representations.

## 3. A graded decomposition of the coefficient restriction

Suppose M is a graded B-module whose underlying module is N^r. It has
a graded decomposition

    M≅⊕_d N(d)^{r_d},       Σ_d r_d=r,                (6)

where N(d) shifts each degree by d.

Here is a direct argument. Choose an ordinary split inclusion f:N→M
and retraction g:M→N. Decompose them into homogeneous components.
The degree-zero part of gf=1_N is

    Σ_d g_{−d} f_d=1_N.

The ring E₀=F·1⊕H is local. Consequently at least one product
g_{−d}f_d is invertible. The corresponding homogeneous map f_d splits
off a graded copy of N with an appropriate shift. Its graded complement
has underlying B-module N^{r−1}, by ordinary Krull–Schmidt cancellation.
Repeating proves (6). No compatibility of a preselected ordinary
decomposition with the grading has been assumed.

Order the nonzero shift groups in (6) increasingly. Since E has no
negative degrees, a degree-zero G-action has upper triangular block
matrices in this order: a map from N(d_j) to N(d_i) can occur only
when d_j≥d_i. Its diagonal blocks have entries in E₀. The off-diagonal
blocks may have entries in E₁ and E₂ and are not discarded.

## 4. The extreme blocks give ordinary self-extensions

First assume G is local. If (6) has only one shift, the previous
simultaneous deformation theorem already gives fifteen independent
restriction classes. Suppose there are at least two shifts. Let the
smallest shift group have multiplicity p and the largest have
multiplicity q. Write their diagonal G-actions as

    A(g)=A₀(g)⊗1+Σ_i A_i(g)⊗h_i,
    D(g)=D₀(g)⊗1+Σ_i D_i(g)⊗h_i.

The tensor notation puts the multiplicity vector space first. Reduction
modulo H makes A₀ and D₀ representations of G on F^p and F^q. Choose

    T∈Hom_G((F^q,D₀),(F^p,A₀)),

so that A₀(g)T=TD₀(g) for every g. This Hom space is nonzero: both
modules are nonzero over the same finite-dimensional local commutative
algebra, and a nonzero map from the top of the second to the socle of
the first exists over its residue field.

For ξ∈V with operators d_b,β_i as in Section 2, define two off-diagonal
operators on the whole coefficient module M:

    δ_B(b)_(min,max)=T⊗d_b,
    δ_G(g)_(min,max)=Σ_i A_i(g)T⊗β_i,                 (7)

with every other block zero. Form a proposed self-extension with
matrices [ρ(s),δ(s);0,ρ(s)] on M⊕M. We check both algebra actions
and their commutation, thereby checking all relations simultaneously.

The B-action is valid because d is the cocycle of an actual B-module
deformation. For the G-action, upper triangularity implies that only
A(g) and D(g) can enter products with the block (min,max). The other
blocks, including all intermediate shifts, contribute zero. Equations
(4) and A₀(g)T=TD₀(g) therefore give

    ρ(g)δ_G(h)+δ_G(g)ρ(h)
      =Σ_i [A₀(g)A_i(h)+A_i(g)A₀(h)]T⊗β_i
      =δ_G(gh).                                      (8)

The last equality follows by taking the h_i coefficient of the
multiplicative diagonal action A. For commutation with B, the only
possible nonzero block of the commutator is again (min,max). Its
scalar part vanishes by the intertwining equation for T, and its
remaining part is

    Σ_i A_i(g)T⊗(b_Nβ_i−β_i b_N−h_i d_b)=0          (9)

by (3). Thus (7) defines an actual B⊗G-module self-extension.

Restriction to B has coefficient class T⊗ξ in the indicated extreme
block of Ext_B¹(M,M). Consequently the linear map just constructed
on

    V⊗_F Hom_G((F^q,D₀),(F^p,A₀))

is injective after restriction to B. Its image has dimension at least
fifteen. No condition on the intermediate action blocks was needed
beyond the triangularity forced by the grading.

For general finite-dimensional commutative G, decompose it into its
local factors. The central idempotents have degree zero, so the
corresponding summands of M are graded. Each nonzero summand has
coefficient restriction N^s for some s>0, by Krull–Schmidt. Apply the
local argument to one such summand and include its self-extensions
into those of M. Their restrictions to B remain nonzero. This proves
the quantitative graded statement.

## 5. Removing the grading assumption

Suppose an ordinary action on N^r were rigid. Extend F to an algebraic
closure K. Finite-dimensional Ext commutes with this field extension,
so M_K is rigid over R_K. The input N is absolutely indecomposable,
and the displayed End structure and deformation space persist over K.

Give R_K=(B_K)⊗_K(G_K) the B-grading, with G_K in degree zero.
The rigidity-to-gradability theorem of Amiot and Oppermann gives a
compatible grading on M_K. This theorem does not require the degree-zero
algebra to be semisimple. Section 4 then produces a nonzero first
self-extension over R_K, a contradiction. This proves (1).

The precise literature input is Claire Amiot and Steffen Oppermann,
*The image of the derived category in the cluster category*,
[arXiv:1010.1129v1](https://arxiv.org/abs/1010.1129v1).
The local source `references/items/arxiv/1010.1129v1/source/arxiv-source.tex`
sets the algebraically closed field convention at line 264 and states
the rigid-module gradability corollary at lines 490–497. It is a
statement for finitely generated Z-graded algebras and finite-dimensional
modules. The local catalog and these source hypotheses were checked;
the earlier thread use of this result retains its recorded status.
No independent audit of its published proof is claimed.

## 6. An explicit direction and finite mixed-action check

One concrete class in V is obtained by replacing a with a+ε in A and
in the four rows φ_i defining h_i. It is nontrivial: a gauge direction
with zero x and z coefficients would require a matrix commuting with
X and Z; their common centralizer is scalar, whereas ∂A/∂a has a
nonzero y coefficient. In the fixed basis of Section 2, this class is

    d_v(u₃)=−yu₁,      d_x=d_y=d_z=0,

and d_v is zero on the other basis vectors. The correction rows are

    φ₁′=φ₂′=0,
    φ₃′=(0,24(v−3z),−112x),
    φ₄′=(0,2x,−y).

Let g₁(f)=u₁ and g₁(u_j)=0. In native row-action convention, take the
R=B[t]/(t⁴) module M=N(1)⊕N with t-matrix

    [ h₂   g₁ ],
    [  0   h₃ ]

and place β₃ in the extreme block of its self-extension correction.
The standalone native program checks the resulting 80-dimensional
extension of this 40-dimensional module over the 32-dimensional ring,
at the rational specialization a=1. It also checks all products among
the independent left and right H-actions in (5). The coefficient
extension is nonsplit: the restriction image from Hom_B(W,N) to
End_B(N) has dimension 59, while adjoining the identity raises the
rank to 60.

This finite example checks the formulas; the monogenic acting algebra
was already excluded by a separate theorem and is not a new candidate.
The new result is the proof for all tensor factors and multiplicities.
The [manifest](../../../results/commutative-auslander-reiten/initial-gap-extreme-blocks.md)
records the program, certificate and exact finite scope. No rational
specialization is certified for the infinite regular-target Ext tail.

## Canonical implications

Every pure power N^r is now excluded over every tensor product B⊗G
with finite-dimensional commutative G. Neither mixing grading shifts,
using higher-degree endomorphism entries, choosing an ungraded action,
nor enlarging G escapes this result. Further use of these powers must
leave the tensor construction, for example through a genuinely nonsplit
finite free B-algebra; mixed or changed coefficient modules remain
separate possibilities. No ARC counterexample or universal proof has
been established, and the full Noetherian local campaign remains active.
