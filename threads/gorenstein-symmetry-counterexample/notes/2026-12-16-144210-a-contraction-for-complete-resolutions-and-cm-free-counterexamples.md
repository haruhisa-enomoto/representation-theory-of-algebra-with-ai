# Why the original examples can have no nonprojective finite Gorenstein-projectives

Date: 2026-12-16T14:42:10+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Take the [five-level embedding](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md) over a field k,
fixing the ordinary algebra A and F first, and then a positive power
Fᵐ, possibly m=1. Choose either the original diagonal or the variant
with prescribed Euler form for F. Take the number B of auxiliary copies
sufficiently large after the fixed lists, then take the shift d
sufficiently large. Use the ordinary algebra R of the
[reconstruction](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md). Throughout, finite means finite over
k, and we use cochains and derived operations.

**Theorem.** On both sides of R every finite Gorenstein-projective is
projective. In particular there are connected split basic **CM-free**
counterexamples to Gorenstein symmetry over every field, with the full
range of Cartan groups of the Euler-form construction. On the right,
vanishing of all sufficiently high regular Ext forces finite projective
dimension. On the left, even the modules with all positive regular
Ext zero generate the entire singularity category.

The main step is a contraction for the dimensions of cohomology of
a would-be complete resolution in the tensor description. A single
simple at the source suffices to force termination. The argument also
explains why adding a sphere changes the answer.

## 1. A criterion by maps out of simples

In the [one-sided tensor algebra](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md) write

    f = the lift of Fᵐ,          s=d−1,           M = Θ_L P_f[s],
    T=T_L(M),                   h=Θ_T[d]⊗_T−   ⊣   v.

Here P_f induces f, Θ denotes the inverse dualizing bimodule, U forgets
the tensor letters and Uv=fU. Write 𝒱=D_fd(T) for finite-total left
modules, 𝒦 for the kernel of h on per T. Use the simple left
H⁰T=A modules S_i, with zero action of M. Put D=Homₖ(−,k).

There is the following description of the stable finite left
Gorenstein-projectives 𝒢. Work in D(T) and take the full subcategory
of X bounded below and degreewise finite in cohomology such that,
writing Z=UX, the natural maps

    RHom_L(S_i, f Z) → D RHom_L(Z, S_i)[−s]                         (1)

are isomorphisms on all sufficiently high cohomology groups. The
maps use the action on vX as specified below. Then 𝒢 is equivalent
to this category modulo 𝒱. This description applies whenever the
tensor algebra, localized adjunction and singular realization satisfy
the hypotheses used below, regardless of the special matrix counts.

Indeed for perfect left P put

    νP = D RHom_T(P,T).

It is bounded below and locally finite. By the [orthogonality
criterion](2026-12-16-124341-poincare-duality-a-product-formula-and-a-test-for-gorenstein-projectivity.md#3-the-fibre-test), P represents an
object of 𝒢 in per T / 𝒱 precisely if RHom_T(P,K)=0 for K∈𝒦.
This is equivalent to νP∈im v. In fact

    RHom_T(K,νP) ≃ D RHom_T(P,K)

and 𝒦 generates the unbounded kernel. Write νP=vX. Then X is bounded
below and locally finite as well, since v acts on cohomology by Fᵐ.
For any such X, vX is of the form νP precisely if RHom_T(S_i,vX)
is finite-total for every i. For necessity use the same duality.
For sufficiency D(vX) is bounded above and locally finite over right
T. Its maps to the right simples DS_i are finite-total, by k-duality.
Hence D(vX) is right-perfect by the [projective cover
argument](2026-12-16-143525-where-the-two-adjoints-cease-to-be-finite.md#3-passing-between-all-modules-and-the-finite-category)
on the right. Perfect duality and degreewise double duality give P.

Now RHom_T(S_i,vX) is the fibre of

    RHom_L(S_i,fZ) → RHom_L(Θ_L fS_i,fZ)[−s],

by the relative tensor resolution, with map given by acting on vX.
Before shift the target is

    D(f S_i) ⊗_L f Z ≃ D RHom_L(f Z,f S_i) ≃ D RHom_L(Z,S_i).

The first formula uses smoothness and finiteness of f S_i, identifying
Θ_L f S_i with the left perfect dual of D(f S_i). For the second,
dualize the tensor-Hom adjunction and use degreewise finiteness of
the tensor product by perfection of the first factor. The last uses
full faithfulness. This proves (1), since the two complexes are
bounded below and locally finite.

Finally ν is fully faithful on perfects by perfect and degreewise
duality, and v is fully faithful. For a finite X the corresponding
P is Θ_T v X ≃ X[−d], by smooth duality. Conversely νP≃vP[d] for
finite P, by h ⊣ v and the same formula (or the right Serre pairing
tested by perfect objects). For clarity on the latter implication,
finite P corresponds to X=P[d] by the first formula and uniqueness
of the inverse to ν on its image. Passing to the quotients gives the
claimed equivalence. The subcategory of perfect representatives of
𝒢 contains 𝒱, so its quotient embeds fully faithfully by roofs.

## 2. Why the first two columns vanish

Let p be the source and S=S_p. For every finite A-module W,

    Hom_L(S,F W)=0,                 Ext¹_L(S,F W)=0.                (2)

The first follows from the outgoing units at p. The second concerns
extensions in the heart. In an extension by F W choose a lift u at p
of a basis vector of S. All later spaces are unchanged. Each outgoing
unit to an intermediate vertex, applied to u, has only its prescribed
label and coordinate, by composing with the units to t which read all
the coordinates. Units with a matching label comparing two different
intermediate levels show the value in W_i is independent of the vertex
and coordinate for that label i. Equivalently, compare each to its
readout at t, using the unit product laws. The outgoing units directly
to t factor through o. Thus subtracting the resulting vector of
⊕ W_i at p kills all these images. These are every outgoing arrow
at p, so this gives a section. This proof uses only the matrix units
in [Part 1 of the presentation](2026-12-12-gorenstein-symmetry-simplified-proof.md#five-levels).

Let σ be the sum of the common multiplicities away from p. Use b=3
for the original diagonal and b=4 with the extra block. For some
constant C independent of B,W,

    dim Ext³_L(S,f W) ≥ (Bσ−C) dim W.                               (3)

Here f on the heart is Fᵐ, so (2) still holds. To check (3), compute
on the reduced diagonal. Its symbols [i,l] in column c give
Homₖ(e_i S, (fW)_l) in degree c, where e_i S is the vertex space of S at
i. In column three there are B copies of every [p,l], l≠p. They
give at least Bσ dim W, by one step of F and the fact that further
steps increase lengths. The preceding column has only a fixed number
of symbols with input p. Indeed its B-fold auxiliary symbols are
[i,p] with i≠p. In the b=4 variant the differential into degree
four from the old third column is zero, since the fresh block is a
direct summand after reduction. The fixed terms cost at most C dim W,
for fixed F,m. This proves (3).

For any bounded-below locally finite Z over L set x_j=dim HʲZ. Then

    dim H^{j+3} RHom_L(S,fZ) ≥ (Bσ−C) x_j.                          (4)

Use the spectral sequence from the cohomology filtration of fZ, with
second page Ext^a_L(S,Fᵐ H^qZ), total degree a+q. By (2) the first
two columns vanish, and by the length of the diagonal the only possible
columns are 2,3 and, when present, 4. A differential from the second
page on changes the first coordinate by at least two. Hence column
three survives. Convergence here needs only the finite range of
columns, or one may truncate for each fixed total degree using that
S is perfect. Notice that the possible differential from 2 to 4 has
no effect on (4).

## 3. A strict contraction

For comparison the target of (1) at S uses

    D RHom_L(Z,S) ≃ DS ⊗_L Z.

In its diagonal resolution only symbols with **output** p occur.
There are B copies of ⊕_{i≠p}[i,p] in degree two, a further B in
degree three if b=4, and a fixed list. The large symbols [p,l]
have output different from p. Thus

    dim H^{j+3}(DS ⊗_L Z [−s])
        ≤ (2B+C′) max_{0≤c≤b} x_{j+3−s+c}.                          (5)

Here C′ is independent of B. One can take just B+C′ in the original
case. This is the sum of the degreewise bounds before the differentials
in the finite diagonal filtration. In particular a full copy of the
sum over i≠p costs at most x in its degree.

Choose B with Bσ−C>2B+C′ and s>3+b. For X as in §1, (1), (4) and
(5) imply, for all large j,

    x_j ≤ η max_{j−(s−3)≤i<j} x_i,              0<η<1.              (6)

The maximum over each next block of length s−3 is at most η times
the preceding block maximum, by induction within the block. Since
these are nonnegative integers they eventually vanish. Hence X is
finite-total. The quotient in §1 is zero. This proves CM-freeness
on the left. Dualizing a totally acyclic complex of finite projectives
gives the other side. The dual of a nonprojective Gorenstein-projective
cannot be projective by reflexivity.

## 4. The two directions of the ordinary regular Ext test

For finite left regular injective dimension every right module with
zero positive regular Ext is Gorenstein-projective, by the result of
Beligiannis recalled in [Ringel–Zhang](https://arxiv.org/abs/1808.01809v4),
local arxiv-source.tex lines 1321–1338. Here is also a direct argument
for finite modules. Dualize the resolution by finite projectives
of such a right module N with the regular module. This gives an
infinite projective coresolution of N* on the left. All its cycles
are arbitrarily high syzygies, so have zero positive regular Ext
by the left injective bound. The coresolution stays exact upon
dualizing, giving ordinary biduality for N. Splicing with a resolution
on the other side gives total reflexivity.

Consequently for the R here every finite right module with eventually
zero regular Ext has finite projective dimension, by taking a high
syzygy. In the right singularity category **every nonzero object**
has countably infinite-dimensional Hom to the right semisimple
quotient in every shift. Apply the [single morphism theorem of
serre_proof](../../gorenstein-symmetry-proof/notes/2026-12-04-183003-a-single-morphism-space-in-the-right-singularity-category.md)
(proved/agent, audit deferred) to a module representing it up to
shift. On the left the Hom spaces in each degree are finite, and
every high syzygy has zero positive regular Ext. In particular these
algebras display both ordinary asymmetry and the weak asymmetry of
Ringel–Zhang, loc. cit. lines 2466–2482. The [earlier CM-free example](../../weak-gorenstein-symmetry-counterexample/notes/2026-09-25-160727-consequences-of-the-rational-counterexample.md)
(proved/agent) has both regular injective dimensions infinite.

There is also an intrinsic consequence on the left. Write 𝒮 for its
singularity category, and 𝒜 for the sources of eventual negative
vanishing. Then

    X∈𝒜   ⇔   Hom_𝒮(X,DR[i])=0 for i≪0.

Indeed the [bidual triangle](2026-12-16-120843-a-comparison-triangle-for-opposite-tails-of-singular-maps.md) identifies
D RHom_𝒮(X,DR) with the fibre of X→X** for a bounded finite lift.
Vanishing in the displayed range says exactly that X** is bounded,
since the fibre is already bounded below. Thus the bounded right
complex X* has bounded regular dual. It is perfect, by the right
test just proved, applied after replacing a bounded complex by a
module up to shift and a perfect cone. This is exactly the
[criterion for 𝒜](2026-12-16-105550-the-two-directions-of-vanishing-in-a-singularity-category.md#1-the-two-tails).
The converse is immediate from the definition of 𝒜.
