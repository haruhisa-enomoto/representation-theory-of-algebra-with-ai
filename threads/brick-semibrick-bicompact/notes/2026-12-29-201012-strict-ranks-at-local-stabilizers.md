# Strict ranks at a local stabilizer of a subspace

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Work over an algebraically closed field. Let Ω be a finite-dimensional
algebra acting on a finite-dimensional vector space V. Write U⊂V for
a subspace, D=V/U, and

    δ:Ω→Homₖ(U,D),       S=ker δ

for restriction and projection, with S the algebra stabilizing U.
Suppose δ is onto and S is local. We may replace Ω by its image
in End(V) and S by its image, and do so for the first conclusion.
Put N=rad S, J=rad Ω. Let W_s be the simple Ω-modules and d_s
their multiplicities in V. Regard all of V,U,D,W_s as S-modules.

## A strict rank test in all rectangular sizes

For every nonzero matrix f with entries in N, of any rectangular
size, one has

    rank f_V > Σ_s d_s rank f_{W_s}.                             (1)

Ranks mean the ranks of the linear maps on direct sums induced by f.
In particular S cannot act on V as a sum of the indicated actions
on the W_s unless S is scalar.

Indeed the weak inequality follows by a composition series over Ω.
Equality is equivalent to existence of a matrix d over Ω of
reverse size with f d f=f. To see this choose bases independently
on domain and codomain in the projective category over Ω.
Equivalently first perform row and column operations in the
split semisimple quotient and lift the invertible operations.
This puts f, modulo J, in the form of a partial identity on
primitive summands of the free modules, with zero remaining
block. The identity block is invertible also before reduction,
so ordinary block elimination gives an actual identity and a
remaining block with entries in J. On V the first part accounts
for exactly the right-hand side of (1). A remaining nonzero block
has positive rank by faithfulness. Thus equality gives a partial
inverse. Conversely for a regular matrix the direct-summand
splitting gives equality by the very same calculation.

Suppose such d exists and the entries of f belong to N. Since
f stabilizes the indicated subspaces, we have

    f_D δ(d) f_U=0.

Here δ acts entrywise. Split δ(d) into a map vanishing on the
image of f_U and one taking values in the kernel of f_D.
Lift them to d₁,d₂ with sum d by surjectivity. Then

    b=d₁ f,        a=f d₂

are matrices over S, and both are actually matrices over N.
For the first assertion on the radical, b kills the direct sum
of copies of soc_S V, a nonzero space on which S acts by the
residue character. For the second use that the image of a lies
in the direct sum of copies of NV, and V/NV is nonzero. Now

    f=a f+f b.

By induction the entries of f are in every power of N. This
forces f=0, proving strictness.

Two further consequences are useful. If n∈N kills U or has
image in U then n belongs to J. Indeed in the first case
Ω n⊆S and all these elements kill the nonzero subspace U,
so they lie in N; in the second case n Ω⊆S and all the
elements have image in U. Either property puts n in J.
Here if U or D is zero one simply has S=Ω.

Also for any finite S-module T, with a minimal projective
presentation S^b→S^a→T,

    hom_S(T,V) ≤ Σ_s d_s hom_S(T,W_s).

Equality holds only if T is free. Indeed apply the rank test
to the matrix acting on Hom into these left modules. Its entries
belong to N and any nonzero matrix gives strict inequality.
The zero case is free.

## Trace lifts

This part uses any trace τ:Ω→k, meaning a linear functional
vanishing on commutators. If τ vanishes on S then there is a
unique S-map T:D→U such that

    τ(z)=tr(T δ(z))                 for every z∈Ω.

Indeed δ is onto, and cyclicity gives the S-linearity. As an
operator on V, T kills U and has image in U. The same trace
representation for a trace only vanishing on N has a two-sided
version. There are maps R,L:D→U such that for every n∈N and
z∈Ω,

    τ(z n)=tr(R δ(z n)),     τ(n z)=tr(L δ(n z)),   n_U R=L n_D.

Indeed ΩN∩S and NΩ∩S are in N, by the socle and top argument.
Thus the asserted trace representations on those two spaces are
defined on their images under δ and extend to all of Homₖ(U,D).
Cyclicity and surjectivity give the last equality. Consequently
R is S-linear after projection to U/soc_S U, and L is S-linear
on ND.

## Application to the one-vertex calculation

Use [the one-vertex subspace](2026-12-29-201012-a-single-varying-subspace-and-the-extension-obstruction.md) with L=k
there, at any sufficiently near integral g for which M_g is
indecomposable. This includes the primitive generators approaching
the separator in the [support calculation](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md). Take

    Ω=End_A K_g,     V=Ext¹_A(S_i,K_g),       U=U_g.

The hypotheses hold by the open orbit formula and S=End_A M_g.
For the rank test use the effective image of Ω. In fact every
fixed summand type K_s has Ext¹_A(S_i,K_s)≠0, for sufficiently
long indecomposable M_g. Otherwise the top extension splits off
that summand since its component there is zero. Thus all simple
types of Ω remain in the effective image. Their dimensions are
a_s(g) and their multiplicities d_s=ext¹_A(S_i,K_s) are fixed.

For the traces on the effective image take linear combinations
of traces on these simple types. Since S is local, vanishing on S
is just the one relation Σ_s λ_s a_s(g)=0. Thus the first trace
assertion produces at least one less than the number of K_s
independent S-maps

    V/U → U.

The source identifies naturally with Ext¹_A(S_i,M_g): the
ordinary top extension realizes V/U as the kernel of pushout
to the i-top and that map is zero by the no-loop argument in
the one-vertex calculation. The target is Hom_A(M_g,S_i)*.
No statement on a uniform bound for the nilpotence of S is
claimed.
