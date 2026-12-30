# Quantitative transfer on a neighborhood defined by all the labels

Date: 2026-12-20T05:21:34+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument at the 2026-12-19 Démonet campaign. The lead
suggested allowing an anisotropic neighborhood determined by label
projections. Use [the slope cutoffs](2026-12-20-050612-two-sided-slope-cutoffs-in-the-simple-target.md) and the local integral
coverage in the minimum model of Claims 71 and 95. For the common limit
use 2026-12-13-005445-the-common-limiting-weight-on-the-two-sides-of-the-simple-target.
This is a necessary condition in every branch of the minimum model.

Let θ be the strict separator. Take a fixed δ>0 small enough that the
closed cube of radius 2δ at θ avoids zero and belongs to the open cone
of local integral coverage. For 0<r<δ set

    K_r={x : ‖x‖∞≤δ, |x[Y]|≤p(Y)/2 + r d(Y) for every label Y}.

Here p(Y)=|θ[Y]|, d(Y)=dimₖ Y, and x[Y] means evaluation of the
weight on the composition vector. This is a symmetric convex body
containing the cube of radius r at zero. In its defining inequalities
one can equivalently use all members of t and all members of f, since
each has a filtration by labels of the corresponding sign.

Use A=A(3r), D_A=d(A), C=C_A=(d(e_i A e_j)) in the old B coordinates.
Write b_L(A)=−θ[{}_B A] and b_R(A)=θ[D(A_B)] where D is k-duality.
Their common limit is denoted by b. The slope-stage result gives

    r D_A → 0,                 q=θᵀCθ=o(r).                       (1)

## Statements

Uniformly for x,y∈K_r one has

    |xᵀ C y| = O(r),        |(θ+x)ᵀ C (θ+y)| = O(r).              (2)

The bounds improve to o(r) if b=0. In particular C(K_r) lies in
O(r) times the polar body of K_r, and similarly for Cᵀ.

Suppose g is integral with g/s∈θ+K_r, s>0, and P_g is a two-term
presilting of this class in degrees −1,0 over B. Write a_i for the
multiplicities of the distinct indecomposable summands. Then

    Σ_i a_i² ≤ dim End(A⊗_B P_g) ≤ O(r) s²,                        (3)

with o(r) in place of O(r) if b=0. End here is in the homotopy
category. For the smaller cube ‖g/s−θ‖∞≤r one always has the stronger

    Σ_i a_i² ≤ o(r) s².                                           (4)

In particular there is no sequence of integral g and positive s→∞
with ‖g−sθ‖∞=O(1/s). The error can have either sign in any coordinate.

## The induced complexes

Take g/s∈θ+K_r. Write M_g=H⁰(P_g), and write N_g for the k-dual of
the cokernel of the projective dual differential. Thus for all Y

    g[Y]=hom_B(M_g,Y)−hom_B(Y,N_g).                               (5)

Indeed the first space is the kernel and the dual of the second the
cokernel of the map obtained by applying Hom(−,Y) to the differential.
The second space vanishes on Fac M_g and the first on Sub N_g, where
Fac and Sub use finite direct sums. In particular M_g has strictly
positive g-weight on every nonzero quotient, and N_g has strictly
negative g-weight on every nonzero submodule.

Every nonzero quotient of A/B on the left has positive g-weight by
the choice of A. Every nonzero submodule of D(A/B) for the right
action has negative g-weight. Thus

    Hom_B(A/B,N_g)=0,           Hom_B(M_g,D(A/B))=0.

For example a nonzero map in the first space would give an image of
both signs. It follows that P_g^A=A⊗_B P_g is presilting by the
triangle for B→A and adjunction, as in the finite-image argument in
2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.
Indeed Hom(P_g,(A/B)[1])=0 by (5) and the calculation of the
cokernel, so the same vanishing holds with (A/B)⊗_B P_g in place of
A/B by its two terms. We use no injectivity hypothesis on the induced
differential.

Write M_g^A,N_g^A for the analogous modules at A. Then

    M_g^A=A⊗_B M_g,              N_g^A=Hom_B(A,N_g)⊆N_g,

by tensor-Hom adjunction on the two projectives and evaluation at 1.
The inclusion uses the first vanishing above. Also M_g^A is a
quotient of M_g by the second vanishing. Every nonzero indecomposable
summand of P_g stays nonzero under induction by injectivity of the
projective K₀ map and the nonzero class of any nonzero indecomposable
presilting. This proves the first inequality of (3).

## Bounds on both shifted Homs

Take also h/t'∈θ+K_r with h integral and t'>0. The negative shifted
Hom has dimension at most s t' r² D_A. Indeed this Hom is

    Hom_{Bᵉ}(M_g ⊗ₖ D N_h, A).                                   (6)

Maps into the negative shift are ordinary maps from the cokernel
into the kernel, with no homotopy ambiguity. The kernel for P_h^A
is Hom_{Bᵒᵖ}(D N_h,A) by the two projectives. This proves (6)
by adjunction.

Let Z⊂A be the sum of the images of the bimodule maps in (6). As a
left module Z lies in Fac M_g and in f. Thus H=Hom_B(M_g,Z) is a
right module of dimension g[Z]≤s r D_A, using (5) and the definition
of K_r on f. The space (6) is Hom_{Bᵒᵖ}(D N_h,H). The right module H
embeds into finitely many copies of A by evaluation on a basis and
therefore belongs to D t. Let V be the sum of the images of all
maps D N_h→H. It belongs to Fac(D N_h) and to D t. Apply (5) on
the opposite side to the shifted projective dual of P_h, of class −h.
The dimension of (6) is −h[D V]≤t' r d(V), proving the claimed bound.

The positive shifted Hom has dimension at most

    4 s t' r (3 b_L(A)/2 + 2 r D_A).                             (7)

Indeed this space has dimension hom_A(M_h^A,N_g^A)=hom_B(M_h,N_g^A)
by the same two-term calculation as (5). First

    d(N_g^A)=hom_B(M_g,A)−g[{}_B A]
             ≤ s (3 b_L(A)/2 + 2 r D_A).

To see the inequality, take the sum of images of M_g→A. This is in
Fac M_g and in f, so hom_B(M_g,A)≤s r D_A just as above. The other
term is bounded using A∈f.

Take the sum W of images of M_h in N_g^A. Every submodule U⊆N_g
satisfies g[U]≤0. Thus its t-radical U' satisfies θ[U']≤2r d(U')
by applying the bound to U' and using K_r. It follows that
h[U']≤4 t' r d(U') and h[U/U']≤t' r d(U/U') by the two signs.
Apply this to W⊆N_g and use W∈Fac M_h to obtain

    hom_B(M_h,N_g^A)=h[W]≤4 t' r d(N_g^A),

as desired.

## Euler forms and integral approximation

The two bounds give

    gᵀ C h/(s t') ≥ −r² D_A − 4r(3 b_L(A)/2 + 2r D_A)

by the Euler pairing. This extends to arbitrary real normalized
arguments θ+x,θ+y with x,y∈K_r by interior approximation and continuity.
The four left sides obtained using ±x and ±y sum to 4q. Thus (1)
gives both bounds of (2), by addition and subtraction. The improvement
when b=0 follows from (7). As the positive shifted Hom vanishes on the
diagonal, the endomorphism dimension equals gᵀ C g plus the negative
shifted Hom dimension. This proves (3).

For ‖x‖∞≤r the mixed terms xᵀ(C+Cᵀ)θ are o(r) since Cθ and −Cᵀθ
have the same vector limit. Also |xᵀ C x|≤r² D_A=o(r). Thus
(θ+x)ᵀ C (θ+x)=o(r), proving (4). For the last assertion take
r=c/s² with c>0 bounding s‖g−sθ‖∞. A nonzero integral class in
this cube would force a positive integer to be bounded by o(1).
