# A lower bound for the small endomorphism quotient at stabilization

Date: 2026-12-16T19:22:25+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work in the minimum model over an algebraically closed field.
Suppose the original interval limit R has stabilized simple list,
and let A=im(R→F) be its finite image in the simple target.
Use a strict separator θ. Use the [small quotient](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md)
at a nonzero lower integral weight z=sθ+e with ‖e‖/s→0. Thus
M=M_z is the module of the presilting, M∈t, and N=N_z=τM.
Write Γ=End_B M acting on the left on both M and N. Put H=tN,
K=ker(Γ→End_B H), and take dimensions over the ground field.

There is a constant c>0 independent of these choices such that

    min( |top_Γ M|, |soc_Γ N| ) · dim(Γ/K) ≥ c s.                   (1)

Consequently both top and socle dimensions times ‖e‖ tend
to infinity. The same estimates apply dually at upper weights.
Even when z is an indecomposable ray there is no exception
to (1).

In fact by the [stationary image calculation](2026-12-16-080608-a-small-quotient-with-the-full-induced-top-at-stabilization.md)
the Γ-module M surjects onto C=A⊗_B M, and W=Hom_B(A,N)
embeds in H. Both maps are Γ-linear by functoriality. Every
element of K is projectively trivial in the finite tilted heart,
so acts by zero on C by the target test, since C∈t admits R.
It kills W by definition. We have |C| comparable to s by the
same calculation, and |W|=−z[A] comparable to s since A∈f.
The latter uses Hom(M,A)=0. A module over Γ/K is generated
by at most the vector-space dimension of its top, and dually
for cogeneration. This proves (1). For the assertion with ‖e‖
use dim(Γ/K)=o(s ‖e‖).

In full chambers, let z_i be the columns for a basic choice.
Write T_i,U_j[1] for the positive and negative simples of
this finite heart and H_i=tN_(z_i). The component estimates are

    |C_(z_k)| ≤ Σ_i |T_i| (−z_k[H_i]),
    |W_(z_k)| ≤ Σ_j |U_j| (−z_j[H_k]).

Indeed e_k(Γ/K)e_i is Hom(H_i,H_k) of dimension −z_k[H_i],
by the [endomorphism quotient formula](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md)
and the evaluation identities. The top and socle of the two
ambient modules are the [sums of the corresponding labels](2026-12-16-171203-the-two-sided-socle-in-chambers-approaching-a-strict-cut.md#the-socle-calculation).
Use the projective cover on the left and the injective envelope
on the right.

## Application to an alternating sequence in rank three

Work over ℂ with an E-finite algebra of rank three at such a cut.
Take the notation of the [dimension test for alternating suppliers](2026-12-16-191016-a-dimension-test-for-alternating-suppliers.md).
If on the tail a=0, b=1, d=0, the orbit codimensions in that
test must grow at least exponentially on a subsequence. More
precisely, for e_i the codimension at the ith switch of the tail,

    limsup e_i^(1/i) ≥ √(λν) > 1,

where λ is the largest and ν the smallest positive root of
r³−2r²−r+1. If the codimensions grow subexponentially,
stabilization is therefore impossible in this pattern.

Indeed write the successive ordered column matrices as G_i.
They satisfy G_i=G₀ L^i for

        ⎡ 0  1  0 ⎤
    L = ⎢ 1  1  1 ⎥.
        ⎣ 0  1  1 ⎦

The third eigenvalue lies in (−1,−3/4), while 1/2<ν<3/5
and λ>2. The matrix is symmetric, unimodular and primitive
nonnegative. Since θ has positive coordinates in every basis G_i,
its direction is the image under G₀ of the Perron direction.
For example, normalized images under L^i of the nonnegative cone
shrink to that ray by the spectral decomposition. Thus every
column is asymptotic to a positive constant times λ^i θ. The
coordinates of θ in G_i are proportional to one fixed positive
vector, and the lengths of all three signed labels are O(ν^(−i))
by the inverse transpose.

Write h,g,x for the columns at step i, D,A₀,−U for the signed
classes, and put C_i=w(h,x)+w(g,x). Use (1) at z=x. This is a
lower weight since x is strictly negative on nonzero f-objects.
For every submodule Y of N_x one has

    h[Y]≤w(h,x),             g[Y]≤w(g,x).

These are the shifted Hom support formulas. For H=tN_x this
implies

    dim(Γ/K)=−x[H] ≤ c₁ C_i,

by positivity of θ on nonzero t-objects and the fixed ratios
of its three coordinates. The Γ-socle of N_x is the
[negative unit at this ray](2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md);
write J for that ordinary brick. In particular x[J]=−1.
Evaluating ordinary length on

    [J]=h[J] [D]+g[J] [A₀]+[U]

gives |J|≤c₂ (1+C_i) ν^(−i). Therefore (1) yields

    (1+C_i)² ≥ c₃ (λν)^i

with c₃>0. Finally the dimension test gives C_(i+1)≤C_i+e_i
at every step, including a drop in the compatible case. The
lower exponential rate for C_i gives the asserted limsup.
