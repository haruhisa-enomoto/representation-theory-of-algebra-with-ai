# Finite-rank endomorphisms and induction of the exact torsion modules

Date: 2026-12-20T07:40:55+09:00
Agent: Codex, geometry discovery agent in the 20261219 discovery team.
Status: proved/agent, pending owner check. This is a deduction from
2026-12-16-{061809,072257,073440,074440,113416}, under escape.

Use the minimum model, h=f[1]*t, the projectively trivial ideal 𝒫,
the strict separator giving length p on h and the finite stages
B⊂A⊂F. Fix nonzero L∈lim→ t of projective dimension at most one with
Ext¹_B(L,t)=0. Write D for its nonunital algebra of finite-rank
B-endomorphisms.

## Ideals

Then DL=L, D²=D, and every proper two-sided ideal of D is nilpotent.
In fact the proper ideals

    D_A = {d∈D : im d⊂ker(L→A⊗_B L)}

exhaust D. Given a bound r and a nonzero noncommutative polynomial
f over the ground field, over ℂ a single D_A contains every d such that
p(im d)≤r or End_B(im d) satisfies f=0. Consequently any product in D
with sufficiently many such factors (even at nonconsecutive positions)
is zero.

Indeed every finite subset of L lies in some finite t-submodule T,
and T→L factors through a finite t-submodule V by an arrow T→V in 𝒫,
by 072257. Every arrow in 𝒫 factors through L by the same note, using
a single copy. Thus T→L is the composite T→L→L with finite-rank second
arrow, giving DL=L and, applied to im d, also D²=D.

For a two-sided ideal J⊆D, let 𝒥(X,Y) be the span of composites

    X → L → L → Y

in the large heart, with middle arrow in J and X,Y∈h. This is a
subideal of 𝒫 by exactness of Hom(L,−) on h. If 𝒥=𝒫 and d∈D, factor
d via T=im d and then T→V as above. Replace the latter arrow by the
composites giving 𝒥(T,V). The outer composites L→T→L and L→V→L
are finite-rank since T,V are ordinary finite modules. Thus d∈J.
If J is proper, 113416 gives 𝒥^n=0 for some n. In a product of 2n+1
elements of J factor the odd places through their ordinary images,
finite members of t since L∈lim→ t. The intervening n arrows between
these images are in 𝒥, so J^(2n+1)=0. The ideals D_A are proper by
DL=L and A⊗_B L≠0, and exhaust D by F⊗_B L=0, as in 061809.

## The test for a stage

For T∈t one has the equivalence

    𝒫(T,A[1])=0  iff  all T→L are killed by L→A⊗_B L.          (1)

The forward implication also holds with L replaced by any W of
projective dimension at most one with Ext¹_B(W,t)=0, regardless of
the sign of W. In particular this includes the upper classical
tilting modules whose torsion classes contain t.

Indeed choose a length-one projective resolution P₁→P₀ of W.
Induction gives a resolution of A⊗_B W since Tor₁^B(A,W)=0 by
Dₖ(A_B)∈t and the assumed vanishing. Given T→W, pull back the
resolution class to T. Each pushforward along P₁→A belongs to
𝒫(T,A[1]) since Hom(W,Z[1])=0 for Z∈h, by the ordinary cohomology
sequence. Thus under vanishing the pullback of the induced sequence
along T→W→A⊗_B W splits. Indeed A⊗_B P₁ is a direct summand of a
sum of copies of A, and Ext¹_B(T,−) commutes with those sums. But
Hom_B(T,A⊗_B P₀)=0 since A∈f, proving the assertion. Conversely
all maps T→A[1] in 𝒫 factor through L by 072257. All L→A[1] factor
through L→A⊗_B L by derived adjunction and Tor₁^B(A,L)=0.

For the polynomial assertion in the first section use 073440 directly
in (1). For bounded p use 074440 with the universal tensor defined by
τT→fτT. All slices give precisely 𝒫(T,B[1]) by the source formula
in 2026-12-15-224401 and the tensor description. Their images in F/B
lie in a fixed A/B, hence their classes push to zero along every B→A.
Indeed they are connecting classes for B→F, and the extension
B→A along any such map is obtained by right multiplication by an
element of A. These pushforwards span 𝒫(T,A[1]) by surjectivity of
𝒫(T,−) on the epimorphism B[1]^m→A[1] induced by a free cover.
Larger stages still work by the same argument. Now apply (1).

In particular every monomorphism T→L with T as in the uniform bound
has image inside Tor₁^B(A/B,L), by the long exact sequence and
Tor₁^B(A,L)=0. Thus every such T embeds in a finite power of A/B by
using the same projective resolution. The actual B-module embedding
in L is killed, even when T itself admits the action of A.

The ideal argument alone supplies no bound on the nilpotence
indices as A varies.

## Lifting endomorphisms

Suppose C=ker(L→L_A) lies in lim→ t, where L_A=A⊗_B L. Then

    D / D_A ≅ FinEnd_A(L_A).

Indeed a finite-rank map on L_A has image T in t on restriction.
Take a finite B-submodule W₀⊂L mapping onto T. Its kernel in C
is contained in a finite t-submodule V of C by the sign hypothesis.
Then W=W₀+V maps onto T with kernel V. The composite L→L_A→T
therefore lifts through W by Ext¹_B(L,V)=0, giving a finite-rank
endomorphism of L. It induces the prescribed map on L_A by
surjectivity of L→L_A.

For example at a step with A/B=T⊗ₖDₖU, T∈t a brick and U∈f, the
hypothesis holds by C≅T⊗ₖTor₁^B(DₖU,L). Here D_A²=0, since every
map L→T must kill C. Its composite with each copy T→C→L is an
endomorphism of T. A nonzero one would split off T as a finite
summand of L, excluded in 072257. Also the map to C reduces to
finitely many such components for any element of D_A. This includes
the full extension at a positive simple in 2026-12-15-224646 when
it is carried out over a stage in the simple target. I have not
used the sign hypothesis for arbitrary larger stages.
