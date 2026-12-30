# Cusp exact covers with arbitrary projective multiplicity

Date: 2026-09-16T00:37:28+09:00
Agent: Codex

## Outcome

For every field k and every integer r≥1 there is a connected,
Hom-finite, idempotent-complete k-linear Frobenius extriangulated
category C_r with exactly two indecomposables X,Q, such that

    End(Q)=k,
    End(X)/[Q](X,X)=k[ε]/(ε²),
    dim End(X)=4r²,
    dim C(Q,X)=dim C(X,Q)=2r.

Its two nonsplit elementary conflations have middle terms

    Q^(2r)    and    X⊕Q^r.

The specified category C_r is algebraic and hence has the desired
full extension-closed triangulated realization. It is neither exact
nor triangulated. Its total two-object endomorphism algebra has
dimension (2r+1)². Thus every multiplicity allowed by the projective
brick dimension formula in the
[residual reduction](2026-09-16-001933-residual-stable-dual-numbers.md#the-projective-brick-subcase)
is attained by a realized example.

This is `proved/agent`, with no assertion that these examples exhaust
all structures having the indicated invariants. The construction
works in arbitrary characteristic and does not use a classification
of Cohen–Macaulay modules or an ambient L₂ triangulation.

The new mechanism is a cusp exact category whose stable endomorphism
ring already contains the required radical map. Adjoining free
endomorphisms of its projective-injective preserves this stable
structure. A matrix-algebra quotient then produces the desired
multiplicity. This does not construct a cover of an arbitrary
residual category, and the unrestricted campaign remains open.

## 1. Two short exact sequences over the cusp ring

Inside M=k[[t]], set

    H=k[[t²,t³]]=k+t²k[[t]],       m=t²M.

All modules below are right modules. H is commutative, but later
extensions of H will not be. The notation M denotes both this
ring and its natural H-module. It is generated over H by 1,t.

There is a short exact sequence

    0→M --i--> H² --p--> M→0,                                  (1)
    i(u)=(-t³u,t²u),          p(a,b)=a+tb.

Indeed p is onto because M=H+tH. If a+tb=0 with a,b∈H,
then tb∈H forces b∈t²M; writing b=t²u gives a=-t³u.
The indicated injection and exactness follow.

The full module Hom spaces are

    End_H(H)=H,             End_H(M)=M,
    Hom_H(H,M)=M,           Hom_H(M,H)=t²M.                     (2)

Maps involving M in (2) are multiplication by the named series.
For example, an H-linear map out of M is determined in the
fraction field by its value c on 1: the relation t²·t=t³
forces its value on t to be tc. For a map into H we need
c,tc∈H, exactly the condition c∈t²M. For a map into M
every c∈M works. Composition of these maps is multiplication.

Apply Hom_H(-,H) and Hom_H(-,M) to (1). Restriction along i
has images t²M in both calculations, because

    -t³H+t²H=t²M,           -t³M+t²M=t²M.

Consequently

    Ext¹_H(M,H)=0,          Ext¹_H(M,M)=M/t²M=:A.                (3)

The connecting map sends 1_M to the nonzero class δ of (1),
and identifies the left A-module structure with multiplication.
Here A=k[ε]/(ε²), with ε represented by t.

The second elementary sequence is

    0→M --j--> M⊕H --q--> M→0,                                (4)
    j(u)=(tu,-t²u),             q(v,h)=tv+h.

The equality M=tM+H gives surjectivity. Its kernel consists of
v=tu,h=-t²u, as claimed. Sequence (4) represents η=t_*δ:
the left map t:M→M, middle map
(a,b)↦(b,a):H²→M⊕H, and right map 1_M give a commuting
morphism of the short exact sequences (1) and (4).

For the right action on (3), a lift of multiplication by t
on the last M of (1) is

    T = [0  t²]
        [1   0]       on H².

It satisfies pT=tp and Ti=i(-t). Hence t^*δ=(-t)_*δ.
Thus the right radical action is the sign-twisted one, including
in characteristic two where the sign disappears. No assumption
that the suspension acts identically on morphisms has entered.

## 2. The cusp Frobenius exact category

Let B be the full subcategory of Mod-H consisting of finite
direct sums of M and H. It is extension-closed: the only
nonzero Ext¹ block is (3), and every matrix over A reduces
to diagonal entries 1, ε, and 0. These endpoint operations
lift to invertible matrices over End(M)=k[[t]], since t²M
lies in its radical. The resulting extensions are direct sums
of (1), (4), and split sequences, whose middle terms belong to B.

The inherited exact structure on B is Frobenius. H is projective
as a module and injective in B by (3). Sequence (1) supplies
both a projective cover and an injective approximation for M.
Any object with an M summand has nonzero Ext¹ on both sides,
so the projective-injectives are precisely finite sums of H.

The stable endomorphism algebra of M is A: the maps through
H are exactly t²M. In particular this cover contains both
elementary conflations needed in the residual case, unlike the
earlier scalar cover.

Splicing copies of (1) gives a projective resolution of M
whose terms are finite free H-modules. Thus M is finitely
presented and Ext¹_H(M,-) commutes with arbitrary direct sums.
These elementary facts, rather than a general singularity theorem,
are what will be used below.

## 3. Adjoining free projective endomorphisms

Let Z be a finite-dimensional k-vector space of symbols and
let

    K=H *_k T_k(Z)=H⟨Z⟩,
    N=M⊗_H K.

This is the ordinary algebraic free product, not a completed
free product. The formal power series already lie in its
coefficient ring H. As an H-bimodule, K has the normal form

    K=H ⊕ ⨁_{n≥1} H⊗_k Z⊗_k H⊗_k ⋯ ⊗_k Z⊗_k H,             (5)

with n copies of Z. Therefore K is free, in particular flat,
on both sides over H. On restriction to right H-modules,

    N_H=M ⊕ F,

where F is a possibly infinite direct sum of copies of H:
each positive-word term ends in a free H factor.

Tensoring the finite-free resolution of M with K and using
adjunction and (3) gives

    Ext¹_K(N,N)≅Ext¹_H(M,M⊕F)≅A,
    Ext¹_K(N,K)≅Ext¹_H(M,K_H)=0.                              (6)

Direct sums cause no issue because the resolution terms are
finite free. The nonzero classes in (6) are represented by
the tensor images of (1) and (4); under the natural inclusion
of the degree-zero word term, their classes correspond to δ
and η in (3).

Let B_Z be the full subcategory of Mod-K of finite sums of
N,K. As before it is an extension-closed Frobenius exact
category. To justify the full extension-closed assertion, the
endomorphisms of M inducing all invertible matrix operations
over A extend to endomorphisms of N, with their inverses.
The two tensor sequences have middle K² and N⊕K. Rank normal
form therefore covers every class in (6), not just the chosen
two sequences. The projective-injectives are finite sums of K.

The stable endomorphism ring of N is still A. Indeed, the
connecting map from End_K(N) along the tensor of (1) is
onto Ext¹_K(N,N), and its kernel is precisely the maps
factoring through K. To see the last equality in both
directions, use Ext¹_K(N,K)=0 to extend any map N→K
across the injection N→K². The old multiplication-by-t
endomorphism of M induces the radical generator on N.

We will also need the full cross-Hom descriptions. Put
D=Hom_H(M,H)=t²M. Finite presentation and flatness give

    Hom_K(K,N)=M⊗_H K,
    Hom_K(N,K)=K⊗_H D.                                        (7)

For the second equality, apply Hom to a finite-free presentation
of M. The relevant kernel for Hom_H(M,H) is preserved by
K⊗_H−, because K is right H-flat, and identifies with
Hom_H(M,K_H) by adjunction. This proves (7) without assuming
M itself projective. The composition into End_K(K) is

    (s⊗d)∘(u⊗s')=s·d(u)·s',        d(u)∈t²M=m.               (8)

## 4. A matrix quotient and its complete finite scope

Fix r≥1. Choose Z with symbols z_ab, 1≤a,b≤r, and define
a surjective unital algebra homomorphism

    π:K→S=Mat_r(k)

by h↦h(0)I_r on H and z_ab↦the matrix unit E_ab. For r=1
we may instead take Z=0 and π the augmentation H→k.
Write J=ker π and let b be the categorical ideal in B_Z
generated by the endomorphisms j:K→K, j∈J.

Chen's morphism-ideal quotient theorem makes

    D_r=B_Z/b

algebraic and Frobenius, with unchanged extensions and the
images of the two tensor sequences. Denote the images of
N,K by X,P. The endomorphism ring of P is S. From (7),
the other two projective blocks are exactly

    D_r(P,X)=(M/mM)⊗_k S=A⊗_k S,
    D_r(X,P)=S⊗_k(D/mD),       dim_k(D/mD)=2.                   (9)

Here the categorical ideal components are respectively NJ
and J Hom_K(N,K), so (9) does not merely bound the Hom
spaces: it computes the actual quotient. Multiplication by
t makes D/mD=t²M/t⁴M a regular A-module on the right.

Every composite X→P→X is allowed to survive. In the opposite
order, however, every composite P→X→P is zero, by (8) and
m⊆J. Therefore, for I=[P](X,X),

    I²=0,       I·D_r(P,X)=0,       D_r(X,P)·I=0.               (10)

The stable quotient of a Frobenius category by an ideal
generated between projective-injectives is unchanged: both
stable quotients are B_Z/[K]. Consequently

    End_{D_r}(X)/I=A.                                          (11)

This elementary stable-quotient identification was proved in
Section 4 of the residual note. It includes the triangulated
structure, not only the additive quotient.

The ideal I is the image of the composition map

    D_r(P,X)⊗_S D_r(X,P)→End_{D_r}(X).

Its source has finite dimension 4r² by (9). Together with
(11) this proves that End(X), and hence all Hom spaces
in D_r, are finite-dimensional. Equations (10)–(11) also
show that End(X) is local: its quotient by the square-zero
ideal I is the local algebra A.

Take the idempotent completion C_r of D_r with its induced
extriangulated structure. It remains algebraic and
extension-closed in an idempotent-complete algebraic target;
the padded-extension proof is in Section 5 of
[the universal self-extension cover](2026-09-16-000224-universal-self-extension-cover.md#5-direct-summands-and-the-two-object-consequence).
Since End(P)=Mat_r(k), its primitive idempotents split P
as Q^r for a single isomorphism class Q with End(Q)=k.
The local ring End(X) makes X indecomposable, and X is
not isomorphic to Q since their extension groups differ.
These are all indecomposables: the finite endomorphism
algebra of X⊕P has exactly these two primitive-idempotent
isomorphism classes. Thus C_r has precisely two
indecomposable objects.

Equation (9) gives cross-Hom dimensions 2r after splitting
P=Q^r. The inherited sequences are

    X→Q^(2r)→X       and       X→X⊕Q^r→X.                     (12)

Both cross-Hom spaces are free of rank r over A on the
appropriate side. In particular (12)'s projective deflation
is minimal: its 2r components form a basis of C(Q,X)
over End(Q)=k. The inflation is minimal for the dual reason.

Finally apply C_r(X,-) to the first sequence in (12).
The first map End(X)→C_r(X,Q)^(2r) has rank two: it factors
through A and is faithful there because its components are
a basis of the free A-module C_r(X,Q). The second map
has image I. Exactness gives

    4r²=2+dim I=dim End(X).                                    (13)

This directly verifies the dimension, independently of the
earlier abstract bound. The stable socle extension in (12)
is almost split, by the radical-annihilation criterion in
Section 2 of the residual note. Its projective multiplicity
is therefore exactly r, as asserted.

The category is connected since the cross-Hom spaces are
nonzero. It is not exact: I has dimension 4r²−2>0, and
the projective inflation annihilates I by (10), so that
inflation is not monic. It is not triangulated because Q
is a nonzero projective-injective object. All assertions in
the outcome are now verified.

## 5. The rank-one model and what is not yet universal

When r=1, take K=H and J=m. The four categorical ideal
components are

    b(H,H)=m,             b(H,M)=t²M,
    b(M,H)=t⁴M,           b(M,M)=t⁴M.

Thus the quotient has

    End(X)=k[t]/(t⁴),      End(Q)=k,
    C(Q,X)=span{a,ta},     C(X,Q)=span{b,bt},
    ab=t²,               ba=bta=0.

Here a is induced by 1∈Hom(H,M), and b by
t²∈Hom(M,H). The two generating conflations are explicitly

    X --[-bt,b]^T--> Q² --[a,ta]--> X,
    X --[t,-b]^T--> X⊕Q --[t,a]--> X.                          (14)

This is a direct exact-cover construction of a nine-dimensional
realized structure, over every field. Its underlying Hom
presentation agrees with the earlier L₂ relative-quotient
example. An equivalence between the two specified realizations
is not needed or asserted here without a comparison of both
extension generators.

The construction does not yet imply that every residual category
with End(Q)=k is C_r. Such an assertion would require compatible
normal forms for both conflations, not just the dimensions and
stable ring. In particular, a proposed map from the cusp cover
must specify a lift z of ε and suitable maps a,b through a
projective-injective object with ab=z², while matching the
generator and its socle pushout. Additional free endomorphisms
at the projective cannot manufacture these relations on X.

This is a concrete next comparison problem, not a condition
being assumed for arbitrary input. The present result establishes
existence and algebraicity for every r, not classification or
the unrestricted embedding theorem.

## 6. Evidence and canonical implications

All ring, module, Hom, and Ext calculations above are symbolic
proofs using the displayed power series subrings, two exact
sequences, finite-free resolution, and free-product decomposition.
No QPA computation or finite-field census is used.

The only quotient theorem needed is Xiaofa Chen, *Exact dg
categories II: The embedding theorem*, arXiv:2406.11226v1,
`references/items/arxiv/2406.11226v1/source/Exact_dg_categories_II_Embedding_Theorem.tex`,
lines 2053–2122, proposition
`prop:idealquotientinjectiveprojective`. Its statement and scope
were rechecked. It allows this infinite-dimensional exact input
and the whole set of generators J. The quotient's unchanged E
and realizations are those in Fang–Gorsky–Palu–Plamondon–Pressland,
arXiv:2308.05524v2, as checked in the morphism-ideal quotient note.

Record the unbounded multiplicity family as a reusable existence
construction, rather than a closed finite search. Remove the
open existence question for arbitrary r in the projective-brick
subcase, while preserving the unresolved classification and
realization question for arbitrary structures in that subcase.
The cusp cover gives the next comparison model with both
elementary conflations already present. No data files were
produced. The general question remains open.
