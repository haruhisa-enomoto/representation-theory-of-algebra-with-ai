# Simultaneous source and sink tests for a dimension-two witness

Date: 2026-12-04T19:20:31+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let B be finite dimensional over k, id(_B B)=2 and id(B_B)=∞. Write
V=Ext²_{right B}(DB,B) with its left B-action. The right-exact top Ext
is Ext²(DB,W)=W⊗_B V for finite right W, by the finite projective row.
The following consequences use the [adjoining-scalar-vertices theorem](2026-12-04-185704-adjoining-scalar-vertices-and-testing-the-regular-perpendicular.md).

## Sink coefficients and an ordinary module

Choose any set of finite right B-modules W_i such that

    pd W_i≤2,        W_i⊗_B V=0,        Ext²_B(W_i,W_j)=0 for all i,j.

There exists a nonzero right B-module Y with RHom_B(DB,Y)=0 and

    Hom_B(W_i,Y)=Ext²_B(W_i,Y)=0       for every i,                 (1)
    Ext¹_B(N,Y)=0   if pd N≤1 and Ext¹_B(N,W_i)=0 for every i,     (2)

where N is finite. Thus all finite W of pd≤1 with W⊗V=0 can be used
simultaneously in (1). For any prescribed finite subset of those W a
nonzero left witness with the dual tensor tests can be made countable.

For a finite list form the scalar extension H with N_i=0 and L_i=DW_i,
so the f_i are sinks. The quoted regular-dimension criterion makes H
asymmetric with left side two. The source-test theorem applied to H
provides an ordinary nonzero right H-module Z in the DH perpendicular,
such that Ext¹_H(M,Z)=0 for all finite right H-modules M of pd≤1.
Write i for inflation of B through the quotient H→B, e for the old
idempotent, and Y=i^! Z=RHom_H(B,Z) with its right B-action. The
two-term right resolution of the inflated old row is

    0 → ⊕ L_i⊗_k f_iH → eH → iB → 0.

The first two terms are projective. The source test makes Ext¹_H(iB,Z)
zero, so Y is the ordinary kernel of the surjection
Ze→⊕ W_i⊗_k Zf_i. The old injectives over H are the inflations of
the old B-injectives. Adjunction gives RHom_B(DB,Y)=0. The new right
injective I'_i has an exact sequence

    0 → f_iH → I'_i → iW_i → 0.

Hence RHom_B(W_i,Y)[1]≅Zf_i. This proves (1), and if Y were zero all
new components and then Ze would be zero. If pd N≤1, inflation iN is
H-perfect of pd≤1 whenever Ext¹_B(N,W_i)=0 for all i. To check this
take a length-one projective resolution of N and use the induction
triangle ⊕(N⊗ᴸ_B L_i)⊗_k f_iH→N⊗ᴸ_B eH→iN. Each first coefficient
is concentrated in degree zero by the stated Ext¹ vanishing, and the
middle term has projective amplitude in homological degrees zero and
one. Adjunction and the source test on H prove (2).

For infinitely many W_i, take an ultraproduct over finite sublists as
in the quoted theorem. The finitely generated projective resolutions
make all displayed tests commute with that exact ultraproduct; nonzero
elements can be chosen coordinatewise. For the full k-dual X=DY, the
dual tests include DB⊗ᴸ_B X=0 and W_i⊗X=Tor₂(W_i,X)=0. For a finite
list of W retain the tensor exactness conditions after passing to a
countable-dimensional submodule by successively adjoining the finitely
many coefficients needed to solve each equation. Tor₁(N,−)=0 for pd-one
N passes to arbitrary submodules, since it tests a monomorphism between
finite projectives.

## Full injection tests with prescribed vertex support

There is a countably infinite-dimensional left witness X simultaneously
satisfying DB⊗ᴸ_B X=0, all projective-inclusion tests of the original
theorem, and e_iX=0 whenever e_iV=0. In particular in a split two-simple
failure V is sincere.

Use as sinks the projectives W_i=e_iB with e_iV=0. Condition (1) forces
X supported on supp V. If T is a finite left module with Hom_B(T,B)=0,
its transpose N=Tr T has a right projective resolution of length one,
by dualizing a projective presentation of T. Direct projective evaluation
there gives Ext¹_B(Tr T,e_iB)=e_iT. Thus (2) implies Hom_B(T,X)=0
for every such T supported on supp V, using the usual transpose-tensor
identity Tor₁(Tr T,X)=Hom_B(T,X). For arbitrary T of zero regular Hom,
every map T→X factors through T/(Σ_{e_iV=0}B e_i T); that quotient
still has zero Hom to B. This supplies all tests. Passage to a nonzero
countable-dimensional submodule keeps vertex support and the injection
tests. A nonzero finite-dimensional witness would contradict the identity
test at T=X. In the two-simple case ordinary regular orthogonality puts
the left top of X at the missing regular-socle vertex and its only
possible left socle at the regular-socle vertex. Both vertex spaces
are therefore nonzero.

More generally supp V must meet the left regular socle. Otherwise any
simple submodule of the above nonzero X would have zero regular Hom.
Equivalently Ext²(DB,P₀)≠0 for the right projective cover P₀→DB.
This also follows from the torsion-interval criterion if ΩDB is rigid:
Ext¹(ΩDB,ΩDB)=Ext²(DB,ΩDB)=Ext²(DB,P₀) by the cover sequence and
injectivity of DB, and a rigid pd-one syzygy has its classical Bongartz
completion in its first-Ext perpendicular.

## The projective-inclusion tests with a faithful normalized rank

There is a unital map from B into a von Neumann regular, stably finite
ring R with a faithful normalized rank on finite matrices, such that
DB⊗ᴸ_B R=0 and tensoring by R preserves every injection of finite
right B-projectives.

First take any finite list of right modules N_i of pd≤1 and their
source extension H, now with W_i=0. Apply the [normalized rank witness](2026-12-04-155415-finite-modules-with-small-total-regular-ext.md)
to H. It gives a unital H-algebra U of this kind with DH⊗ᴸ_H U=0.
The new simple right injective has presentation by f_iH with kernel
iN_i, and eH=B, so N_i⊗ᴸ_B eU≅f_iU, concentrated in degree zero.
In particular e≠0 in U. To check DB⊗ᴸ_B eU=0, take the full linear
dual Z=DU. The source-extension coinduction calculation sends Z to
Ze=D(eU) in the DB perpendicular. Termwise duality along a finite
right projective resolution of DB proves the assertion. Right
multiplication by e on eU is a B-linear idempotent with image eUe.
Thus the unital B-algebra eUe retains the tensor conditions, and the
matrix rank on this corner is normalized by the positive rank of e.

Take a metric rank ultraproduct of these normalized corners over a
tail ultrafilter on all finite lists. The result has faithful normalized
rank, and finite rectangular matrices have coordinatewise generalized
inverses. For each fixed injective matrix of right B-projectives its
base change is split monic on a large set, using regularity on those
coordinates. Thus its left inverses give an inverse on the required side
of that matrix in the ultraproduct. The finite DA resolution is split
exact on every coordinate, again by regularity, so the contracting maps
also pass to the quotient. This proves the claim. For a split basic B
write d_i for rank(e_i); then Σd_i=1, d_i≥0, every injective Euler row
is orthogonal to d, and

    ([Q]−[P])·d ≥ 0 whenever finite projectives P ↪ Q.             (3)

The Hom-complex dual calculation used above applies equally if a chosen
finite list is empty. No uniform lower bound on the old idempotent's
unscaled rank as lists grow is required.

There is a parallel rank form of (1). For any finite sink extension H
as above, apply the just-proved rank statement to H, obtaining R and
all projective-inclusion tests there. The derived reduction M=B⊗ᴸ_H R
is an ordinary nonzero finitely generated projective right R-module.
Indeed Tor₁ vanishes by pd(iB)≤1 and the source tests, and the cokernel
of a matrix of finite projectives over a regular ring is projective.
Apply the previous sink calculation to DR. The right B-module found
there is DM, so M≠0, DB⊗ᴸ_B M=0 and in particular W_i⊗_B M=0. Normalize
the ranks of e_iM by the rank of M. This gives a nonzero normalized d
orthogonal to all injective Euler rows. For pd-one W_i=coker(P_i→Q_i)
it satisfies ([Q_i]−[P_i])·d≤0, by the resulting surjection on M.
Taking limits in the compact finite-dimensional simplex makes these
inequalities simultaneous for all pd-one W with W⊗_B V=0. One need
not identify this d with the vector in (3) unless the normalized Euler
kernel has a unique point.

## The finite cones of submodules and quotients

Assume here k algebraically closed of characteristic zero and B split
basic. Put C=cone{dim L:L⊂_B B} and Q=cone{dim L:V↠L}. These are
closed rational polyhedral cones: the possible nonnegative integral
dimension vectors are componentwise bounded. Every failure has a
normalized vector d_s in C orthogonal to the injective Euler rows, and
has a normalized vector d_t in Q−C orthogonal to those rows. The
vectors have nonnegative coordinates. In particular, if the space
orthogonal to the injective Euler rows is one-dimensional, the same
normalized d satisfies

    d∈C,        d+c=q for some c∈C, q∈Q.                         (4)

In that case C and Q meet nontrivially, since d+c∈C is nonzero. The
one-dimensional hypothesis holds for a two-simple failure by its rank
calculation. The left regular module embeds in a sum of copies of its
injective hull, while V is generated by the last project's duals, so
these cones use smaller modules than the endpoint envelope and cover
cones alone.

For the proof put P(p)=⊕(e_iB)^{p_i}, p_i≥0. For a fixed finite left
module M, a projective matrix P(p)→P(q) whose evaluation on M is injective
exists after scaling both multiplicity vectors by some positive integer
if and only if

    (q−p)·dim L ≥ 0   for every left submodule L⊂M.              (5)

The transpose assertion for surjectivity after evaluation on M is

    (q−p)·dim L ≤ 0   for every quotient M↠L.                    (6)

Here (5) uses the full-column version of the tensor blow-up criterion
for a linear matrix space. Precisely, some blow-up of a square matrix
space is invertible if and only if no source subspace U has total
image of dimension <dim U. This is the shrunk-subspace criterion of
Cohn, with the rank formula of Fortin–Reutenauer and the blow-up form
recalled in [Ivanyos–Qiao–Subrahmanyam, arXiv:1512.03531v6](https://arxiv.org/abs/1512.03531v6),
local TeX witness_accepted.tex lines 147–159 and 201–214. Pad a
rectangular space with arbitrary extra columns until square. Every
subspace with a nonzero projection to these columns has full total
image, so the test on the original domain gives the full-column
version. If the original domain is larger than its codomain the test
already fails on the whole domain.

For a source subspace U⊂⊕(e_jM)^{p_j} let U_j be the sum of the
projections to its p_j copies, and L the B-submodule generated by all
U_j. Because each matrix coefficient in e_i B e_j can be used in a
single chosen block, the span of the images of U under the entire
matrix space is ⊕(e_iL)^{q_i}. Also dim U≤Σ p_j dim U_j≤p·dim L.
Consequently the inequalities in (5) exclude every shrunk subspace.
Their necessity follows by preserving submodules under the evaluation
of any projective matrix. The blow-ups correspond exactly to ordinary
projective matrices after multiplying all copy counts by the blow-up
size. Duality with DM gives (6). For injectivity on B and surjectivity
on V simultaneously, use a common multiple of two successful sizes
and take block sums separately. The two maximal-rank conditions give
nonempty opens on the same affine parameter space, which intersect.

A map monic on B is precisely an injective right-projective map. Thus
(3) and (5) force d_s∈C by separation of rational polyhedral cones.
Here every integral θ can be written q−p using its two parts. Whenever
θ is nonnegative on C and nonpositive on Q, the same blow-up makes an
injective map with evaluation onto V by (5),(6). Its finite cokernel W
has pd≤1 and W⊗V=0. The sink rank inequality gives θ·d_t≤0. The cone
of such θ is C*∩(−Q*), using the nonnegative polar. Rational separation
and polyhedral duality therefore give −d_t∈C−Q. This proves (4) and
its two-vector form. It also shows directly that θ·d=0 on this whole
test cone in the corank-one case.

## The higher obstruction for Prüfer modules

No witness X with the original simultaneous conditions can have a
surjective endomorphism with a finite nonzero kernel. Such a kernel K
would satisfy RHom_B(K,B)=0 by the exact sequence with the two copies
of X. In particular K has zero regular Hom, whereas it embeds in X.
This excludes all Prüfer modules in the usual sense of a surjective
locally nilpotent endomorphism with nonzero finite kernel.

The higher Ext in the Kronecker example from the scalar-vertex note can
be computed exactly. With the right-module convention there, write
C₀=k(1⇉2), R_m=(k^m,k^m;1,J_m), R=R₁ and Y=colim R_m along the
standard inclusions, with R_m the tᵐ-torsion stage in the Prüfer
representation. If A is the one-point source extension by R, the old
row equals C₀, so induction of Y is inflation and

    Ext^q_A(Y,A) = Ext^q_{C₀}(Y,C₀⊕R).

In particular all q≥2 vanish. Both old indecomposable projectives P_j
receive no maps from R_m, by comparison of the arrow equations. The
Kronecker two-term projective presentation, or its Euler form, then
gives dim Ext¹(R_m,P_j)=m at each j. The transition maps on these Ext
spaces are surjective from the inclusion exact sequence and global
dimension one. Their inverse limits are noncanonically k^ℕ. Finally
Ext¹(R_m,R)=k and these transitions are isomorphisms. One can see this
in the extension-closed subcategory where the first arrow is invertible,
identified with finite k[t]-modules by the second arrow. Every extension
of the indicated modules stays in that subcategory, since its first
arrow is a block triangular isomorphism. Use the presentations of
k[t]/t^m: multiplication by t on the domain modules gives the indicated
inclusion, and the lifted chain map is identity in degree one. For
the contravariant Hom inverse systems the lim¹ terms vanish since all
spaces are finite dimensional, or directly since the maps are zero for
Hom(R_m,R) and the other two systems are zero. The telescope sequence
therefore gives

    Ext¹_A(Y,A) ≅ k^ℕ ⊕ k^ℕ ⊕ k.

These are vector-space isomorphisms. Together with Hom_A(Y,A)=0 from
the scalar-vertex note they specify the full regular obstruction on this
example.

## A single morphism that separates V from every regular witness

Write a minimal right projective row as P₂ --d→P₁→P₀→DB, and let
S₀=Ω(DB)=coker d. Then V=coker(d*:P₁*→P₂*) for (−)*=Hom_B(−,B).
Choose elements r₁,…,r_t∈P₂* whose residue classes span V over k.
Let r:P₂^t→B use these entries. Put

    W=coker((d^t,r)ᵗ:P₂^t→P₁^t⊕B),        j:B→W.

Here d^t means the direct sum of t copies of d. It is monic. Therefore
j, induced by the last summand, is monic and there is a short exact
sequence 0→B→W→S₀^t→0. Both W and S₀ have pd≤1. For every left module
X there is an equality inside B⊗_B X=X,

    ker(j⊗_B X) = Σ_{φ:V→X} im φ.                               (7)

Indeed the kernel is the image under r⊗X of the kernel of d^t⊗X.
Projective evaluation identifies ker(d⊗X) with Hom_B(V,X). On the ith
copy, the r-map evaluates φ at the class of r_i. This gives the trace
on the right, including arbitrary infinite-dimensional X. In particular
j⊗V=0 while j⊗X is injective for every regular-perpendicular X, since
Tor₂(DB,X)=Hom(V,X)=0. Equivalently Ext²(DB,j)=0 as a map, although
its *target* need not be zero. Indeed W⊗V≅S₀^t⊗V since j⊗V=0, and
S₀⊗V≅P₀⊗V by applying Ext²(DB,−) to 0→S₀→P₀→DB→0. A finite
implementation forcing j⊗X=0 for this morphism would give X=0.

Allowing an arbitrary finite algebra in place of scalar sinks does
not by itself implement the morphism test. For an ordinary triangular
extension with moving algebra D and bimodule _B L_D, the old primitive
right injective iI inflates from B. Its induction triangle gives, for
every simple right D-module U and p≥1,

    Ext^p_H(iI,i_D U) = Hom_{D(D)}(I⊗ᴸ_B L,U[p−1]).

The induction term I⊗ᴸ_B eH has zero derived Hom to i_D U by support,
and D-projectives induce to projective right H-modules. At a regular
bound two, all groups on the right in degrees ≥2 must vanish. A minimal
projective resolution of the bounded-above right D-complex I⊗ᴸ_B L
therefore has terms only in homological degrees zero and one. This
forces Tor₂^B(I,L)=0 at every new vertex, or equivalently
Ext²_B(I,D(Lf_i))=0 on each coefficient separately. The argument
applies already at each old injective and is independent of the arrows
chosen in D. An arbitrary diagram at ordinary triangular sinks thus
still needs objectwise vanishing. With a third regular degree available,
adjoining a source at the old regular cosyzygy N=Ω⁻¹(B_B) would pin the
degree-zero restriction. Inflating N through a prior sink extension
has pd≤2 only if Tor₂^B(N,L)=0, by the same induction argument on N.
Moreover Ext²(N,W)=Ext²(I⁰(B),W) from its defining short exact sequence.
These conditions obstruct this attempt to recover the bound by two
successive triangular steps.

## Finite stages in the universal-extension construction

Let S be the basic sum of the indecomposable summands S_j of S₀, and
write E=End_B(S). For a finite right B-module M, the group Ext¹_B(S,M)
is a finite right E-module by precomposition. Let u(M) be the vector of
multiplicities of the primitive E-projective cover of this group, using
the label Hom_B(S,S_j) for the jth projective. There is a nonnegative
integer matrix H with jth column u(S_j).

Starting at any primitive right projective P, set W₀=P. Choose
E_r∈add S so that Hom_B(S,E_r)→Ext¹_B(S,W_r) is the projective cover.
It is induced by a short exact sequence

    0→W_r→W_{r+1}→E_r→0.

Indeed the map from each Hom(S,S_j) corresponds by the summand Yoneda
identification to an element of Ext¹(S_j,W_r); their direct sum gives
the required extension. Its connecting map is onto. The long exact
sequence and pd S≤1 therefore give, as right E-modules,

    Ext¹(S,W_{r+1})≅Ext¹(S,E_r),       u(W_{r+1})=H u(W_r).

Every W_r has pd≤1. In particular the construction terminates inside
ker(Ext²(DB,−)) exactly when H^r u(P)=0 for some r. This relation uses
the first extension spaces modulo all source-radical precompositions
when computing their generators. If the construction for B itself
terminates, the terminal W is faithful since it contains B. It satisfies
Ext¹(W,W)=0 by its finite filtration with initial B and later S-factors,
since Ext¹(S,W)=0. The [torsion-interval criterion](2026-12-04-162227-torsion-classes-between-the-injectives-and-the-kernel-of-second-ext.md)
gives symmetry. Hence in a failure the directed graph of H has a cycle
reachable from u(B). At infinite length the direct limit has projective
dimension at most one: for any target C, dimension shifting against
an injective first cosyzygy reduces the test to Ext¹ against a module
Ext¹-orthogonal to each filtration factor of pd≤1. Compatible splittings
of an extension by that target can be constructed along the filtration,
extending at each step because its successive quotient is orthogonal.
Alternatively the compatible length-one horseshoe resolutions have a
length-one projective colimit, as the inclusions of corresponding terms
split at every stage. Ext¹(S,−) commutes with the direct limit, and all
transition maps on that Ext are zero. Thus the colimit is in the required
perpendicular, while arbitrarily many individual stages can fail it.

There is a vertexwise variant of the support conclusion, without an
assertion here that all original injection tests survive simultaneously.
Use as sinks all terminal W obtained from individual e_iB where the
process stops. For any regular-perpendicular Y, Ext¹_B(S,Y)=0 by
dimension shift. Hence Hom(W,Y)→Hom(e_iB,Y) is surjective along each
such finite filtration. Applying (1) to the terminal W gives one nonzero
regular-perpendicular Y supported entirely on the nonterminating labels.
Its dual X has Hom_B(X,B)=0, so some nonterminating label is outside
the left regular-socle support. Otherwise any nonzero simple quotient
of X would embed in the left regular module. This gives a reachable
cycle already from u(e_iB) for at least one such label.

[Projective-dimension descent for arbitrary finite self-orthogonal modules](2026-12-04-192031-lowering-the-projective-dimension-of-a-full-partial-tilting-module.md)
