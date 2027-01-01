# Arbitrarily large grade from an ordinary singularity category with its injective object

Date: 2027-01-01T02:15:14+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

For a nonzero finite-dimensional algebra A over a field k write
T_A=Dᵇ(mod-A)/per(A) on **right** modules, q_A for the quotient,
S_A=A/rad A and D for k-dual. Mark the object q_A(DA), where
DA is the injective cogenerator on the right. For a finite right
module M put

    grade M = inf { i≥0 | Ext^i_A(M,A) ≠ 0 },

using infinity for the empty set.

**Theorem.** The following condition is intrinsic to the ordinary
k-linear triangulated category with this one marked object, up
to shift and additive closure.

    For every m there is a nonzero finite right module of grade >m.       (1)

The quantifier permits a single module of infinite grade. More
precisely, if F:T_A→T_B is k-linear exact with thickly generating
image and F(q_A DA) belongs to add(q_B DB)[s] for one integer s,
then (1) for B implies (1) for A. In particular it forces the
little left finitistic dimension of A to be infinite.

The proof only requires the ordinary functor on a fixed list
of injective resolutions at a time. The marked-object assumption
can be relaxed by using the actual probes as in §3.

## 1. The intrinsic criterion

Let V be the category of sequences of finite-dimensional
k-spaces, with componentwise linear maps modulo eventual
agreement. This is split abelian by taking kernels, cokernels
and splittings termwise. A zero object is an eventually zero
sequence. Use cohomological indexing in this note.

The criterion for (1) is existence of a nonzero covariant
k-linear homological functor H:T_A→V with

    H(Y[j])=0 for j sufficiently negative for each Y,
    H(q_A DA[j])=0 outside one degree.                                   (2)

The first assertion requires a bound on the degrees for each
fixed object. Equality to zero in a fixed degree means eventual
vanishing of that sequence, and the cutoffs may depend on
the degree.

Indeed for modules M_i of grade >i use the sequence
Hom_{Dᵇ}(M_i,−). It kills every fixed perfect complex by finite
generation from shifts of A, so factors through T_A. It is
bounded below on each fixed complex, and has the required
concentration on injectives in degree zero. It is nonzero
on DA since every M_i is nonzero.

Conversely normalize the exceptional degree in (2) to zero and
write H^j(M)=H(q_A M[j]). The lower bound on right modules can
be taken uniform by the composition series and the finite list
of simples. For a right module M choose an exact sequence

    0 → M → I → M' → 0

with I finite injective. In each negative degree j the boundary
gives H^j(M)≅H^{j−1}(M'). Iterate using the uniform lower bound.
Thus H^j vanishes on all modules for j<0, and H⁰ is left exact.
The sequence H⁰(DA) must be nonzero, since otherwise all degrees
on injectives vanish and the same dimension shifting works for
every j, contradicting nonvanishing.

By the finite multiplication table H⁰(DA) gives on a tail the
dual of a sequence of finite right modules C_i. Explicitly the
action is by End_A(DA), and evaluation on the injective
cogenerator gives

    H⁰(I) ≃ (Hom_A(C_i,I))_i

naturally on finite injectives by matrices and summands.
Here one uses Hom_A(C_i,DA)=D C_i. Left exactness and an injective
copresentation give the same formula on each fixed module.
Since all positive degrees vanish on injectives, dimension
shifting then gives for every fixed M,j≥0

    H^j(M) ≃ (Ext^j_A(C_i,M))_i.

For j=1 use the cokernel from I to M' above, then use the
boundary isomorphisms. At M=A the left side vanishes in every
degree. For each m take a common cutoff for j=0,…,m and then
an i with C_i≠0. This proves (1).

Precomposition along F preserves nonvanishing by thick
generation, since the objects on which all shifts vanish form
a thick subcategory. The condition on the marked object gives
(2) up to a shift, proving the transfer.

## 2. Why this gives modules of large finite projective dimension

Let C be nonzero finite of grade >m, m≥1, with a minimal
projective resolution P. The dual by Hom_A(−,A) starts with
an exact sequence

    0 → P₀^* → P₁^* → ⋯ → P_m^* → coker(P_{m−1}^*→P_m^*) → 0.

All maps between projectives are radical, since projective
duality preserves the radical. Thus this is a minimal finite
resolution on the left, with P₀^* nonzero. The cokernel has
projective dimension m.

## 3. Using a single probe in a target algebra

More generally let F:T_A→T_B have thickly generating image
without any condition on DA. Suppose X_i are finite left
B-modules with finite projective dimensions t_i tending to
infinity. Take any bounded right B-complex U representing
F(q_A DA). It is sufficient for (1) over A that for some fixed
integer c and every fixed j≠c one has

    H_{t_i−j}(U⊗ᴸ_B X_i)=0           for all sufficiently large i.       (3)

Here use homological indexing for tensor homology. Indeed the
sequence of evaluations H_{t_i}(−⊗ᴸ_B X_i) factors through
T_B since each perfect complex contributes zero on a tail.
It is nonzero on q_B S_B by minimality. It satisfies the
first condition in (2) since a fixed bounded complex has a
uniform upper homology bound after tensor up to the shift t_i.
Pull back by F and use (3). The preceding proof constructs
actual right modules of arbitrarily large grade over A.
The conclusion uses concentration at this one test object.
A general family of unbounded finite projective dimensions
need not satisfy that hypothesis.

Compare the
[pointwise finite criterion](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md)
for compatible syzygies. Here the coefficient sequences allow
arbitrarily growing dimensions and need no compatible module
choices.
