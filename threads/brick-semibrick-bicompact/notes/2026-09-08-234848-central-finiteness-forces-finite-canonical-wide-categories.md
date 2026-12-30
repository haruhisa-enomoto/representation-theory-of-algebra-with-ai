# Central finiteness forces finite canonical wide categories

Date: 2026-09-08T23:48:48+09:00
Agent: codex
Status: proved/agent

## Statement

Let k be algebraically closed, A a finite-dimensional k-algebra, and
Lambda a nonzero algebra which is a finite module over a central
commutative complete Noetherian local k-algebra C with residue field k.
Write mod_fl(Lambda) for its finite-length left modules. These are
exactly its finite-dimensional k-modules. Suppose there is a k-linear
fully faithful exact functor

    E: mod_fl(Lambda) -> mod A.

Let S be the images of the finitely many simple Lambda-modules and
put W=Filt_A(S). If W has open membership at every point of add(S)
in the corresponding reduced representation variety, then Lambda is
finite-dimensional over k. Here open membership at X means that some
open neighborhood of X consists entirely of W-objects.

In particular, suppose S is a subset of either canonical semibrick of
a bicompact torsion pair. Such an embedding is then impossible for
infinite-dimensional Lambda, by Claim 100. If W is itself exactly
equivalent to mod_fl(Lambda), it follows that W is functorially finite.

There is also a quotient obstruction. Suppose a canonical W is exactly
equivalent to the finite-dimensional radical-nilpotent modules over a
complete basic algebra Gamma, with Gamma/J(Gamma) a finite product of
copies of k and all radical quotients finite-dimensional. Every
continuous quotient Lambda of Gamma which is finite over a central
complete Noetherian local k-algebra with residue field k must be
finite-dimensional. This does not require Gamma itself to be finite
over its center.

The theorem is conditional on the stated functor or category model.
A versal deformation hull alone is not being identified with the
category: a classification of deformation classes is insufficient to
assert full faithfulness on module morphisms. The proof below uses
full faithfulness only on finite-length objects and takes ordinary
matrix limits afterwards.

## A central parameter and a finite lattice

Assume Lambda is infinite-dimensional. Replace C by its quotient by
the kernel of C -> Lambda. This is still a complete Noetherian local
k-algebra with residue k, and Lambda is a faithful finite C-module.
The ring C has positive dimension: a zero-dimensional Noetherian local
ring with residue k is finite-dimensional over k.

Choose a prime p such that D=C/p has dimension one. Such a prime
exists by taking the penultimate prime in a maximal-length chain
ending at the maximal ideal of C. The ring D is a complete local
domain with residue field k. For any nonzero parameter u in its
maximal ideal, the inclusion

    R=k[[u]] -> D

is finite. One can see this by lifting a k-basis of D/uD and using
completeness to express every element as an R-linear combination of
the lifts. The map is injective because a nonzero power series is a
power of u times a unit. This is the equicharacteristic,
one-dimensional case of the Stacks Project, Lemma 10.160.11,
[Tag 032D](https://stacks.math.columbia.edu/tag/032D); its proof allows
the given coefficient field k. No normalization or characteristic
restriction is needed.

Let c in the maximal ideal of C lift u. Since Lambda is faithful and
finite over C, its support is Spec C. Nakayama's lemma at p gives

    (Lambda/p Lambda) tensor_D Frac(D) != 0.

Consequently Lambda/p Lambda, a finite R-module, has positive R-rank.
Quotient out its R-torsion and call the result V. This is a nonzero
finite free R-module with a left Lambda-action. Its torsion submodule
was Lambda-stable because R acts centrally. The element c acts on V
as multiplication by u.

Put J=J(Lambda). The inclusions

    J^a subset m_C Lambda subset J

hold for some a. Indeed, m_C kills every simple Lambda-module by
Nakayama's lemma, and Lambda/m_C Lambda is finite-dimensional. In
particular Lambda has finitely many simple modules, each finite over
k; every finite-length module is finite-dimensional. Conversely a
finite-dimensional module has finite length and is killed by a power
of J. These facts also identify the usual radical and central adic
topologies.

The finite-dimensional Lambda-module V/uV is killed by some J^h,
with h>=1. Thus J^h V subset uV. Make the finite base change

    R'=k[[t]],    u=t^h,
    V'=R' tensor_R V,

and, inside k((t)) tensor_R' V', form the lattice

    L=sum_(j=0)^(h-1) t^(-j) J^j V'.

This is a nonzero finite free R'-module, stable under Lambda, and

    J L subset t L.                                  (1)

For j<h-1, multiplication by J sends the jth summand into t times
the (j+1)st summand. The last summand goes into
t^(-(h-1)) J^h V' subset t V'. This proves (1). The central element
c still acts on L as t^h. Therefore L/tL is semisimple as a
Lambda-module, while c acts injectively on L.

## Transporting the lattice through the exact embedding

For n>=1 set R_n=k[t]/(t^n), V_n=L/t^nL, and M_n=E(V_n).
By (1), V_n belongs to mod_fl(Lambda). Its scalar t-endomorphism
gives, through E, an R_n-action on M_n, commuting with A.

Exactness gives compatible identifications

    M_n/t^q M_n = E(L/t^q L) = M_q    (q<=n),
    dim_k M_n = n dim_k M_1.

The nilpotent t-action on M_n has dim_k M_1 Jordan blocks, each of
size at most n, and their total size is n dim_k M_1. Thus every
block has size n: M_n is free over R_n. The same argument at the
primitive idempotents of A gives free vertex modules of fixed ranks.

Choose compatible bases by lifting them successively. The inverse
limit is an ordinary finite free R'-module M_R with a commuting
A-action, and M_R/t^n M_R=M_n. This is an actual formal matrix
representation of A, with nonzero special fiber

    M_1=E(L/tL) in add(S).

Put K=k((t)) and M_K=K tensor_R' M_R. The generic fiber is nonzero.
The construction requires no functor E on infinite modules or on
modules over K.

## Both generic Hom directions vanish

Fix a simple Lambda-module T_i, and write B_i=E(T_i). The central
element c kills T_i. Full faithfulness says that any A-map
B_i -> M_n comes from a Lambda-map T_i -> V_n. Naturality for
multiplication by c gives

    t^h f=0.

If n>h, its image is therefore contained in t^(n-h) M_n, because
M_n is R_n-free. An A tensor_k R'-linear map
B_i tensor_k R' -> M_R has reductions of this form for every n.
Its image lies in every power of t, so it is zero. Clearing
denominators in the finitely many module-map equations then gives

    Hom_(A tensor K)(B_i tensor K, M_K)=0.              (2)

Dually, reduce an R'-linear A-map M_R -> B_i tensor R' modulo
t^n. The target, as an A-module, is a finite direct sum of B_i, so
full faithfulness identifies the underlying map with a Lambda-map
into a direct sum of T_i. It annihilates c V_n. Hence f t^h=0;
R_n-linearity implies that its image is killed by t^h and therefore
lies in t^(n-h)(B_i tensor R_n). Taking the inverse limit and then
clearing denominators gives

    Hom_(A tensor K)(M_K, B_i tensor K)=0.              (3)

No equality between arbitrary generic-fiber Hom spaces and an
unconstructed generic version of E is asserted. Only the finite
full-faithfulness statements, t-adic separation, and the finite
matrix equations for ordinary A-module maps were used.

## The contradiction with open membership

Every nonzero object of W=Filt(S) receives a nonzero map from a
member of S, by taking the first factor of a filtration. In the
dimension vector d of M_1, the locus

    Z={X in rep_A(d) : Hom_A(direct-sum S,X)!=0}

is closed by upper semicontinuity. Open membership of W at M_1
would give an open neighborhood O of M_1 contained in Z.
The set-theoretic containment on k-points is a containment of
subsets of the reduced variety, since k is algebraically closed.

The formal family defines Spec R' -> rep_A(d). The inverse image
of O contains the closed point of Spec R', hence also its generic
point. Thus M_K lies in Z after scalar extension, contradicting (2).
This proves the theorem. The same argument using (3) is available
on the other side.

The proof in fact constructs the failure of openness at a semisimple
W-object. It does not assume that the generic fiber belongs to a
scalar extension of W, or that such a scalar extension has already
been constructed.

## Finite models, quotients, and approximations

Claim 100 supplies open membership for Filt(S) whenever S is a
subset of either canonical semibrick of a bicompact pair. The first
canonical consequence follows immediately.

For the quotient assertion, inflate finite-length Lambda-modules
along Gamma -> Lambda and then use the stated equivalence for
Gamma. Inflation is exact and fully faithful. The image of
J(Gamma) is J(Lambda): it is contained in J(Lambda), and quotienting
by it leaves a quotient of the semisimple algebra Gamma/J(Gamma).
Thus the simple Lambda-modules inflate to a subset of the simple
Gamma-modules. Apply the theorem to that subset of canonical labels.

Finally suppose E is an equivalence onto W and Lambda is
finite-dimensional. The inclusion of W is then a fully faithful
exact functor mod Lambda -> mod A. Write P=E(Lambda). The finite
module version of the tensor-functor argument gives

    E(-)=P tensor_Lambda -,

where P is an A--Lambda-bimodule, finite-dimensional and projective
as a right Lambda-module. This last assertion follows from
exactness. The functor has the finite-valued right adjoint
Hom_A(P,-) and left adjoint

    Hom_(Lambda^op)(P,Lambda) tensor_A -.

Their counit and unit supply respectively right and left
W-approximations of every finite A-module. Hence W is functorially
finite.

## Canonical implications

This adds a positive condition to the open-membership theorem:
an actual complete algebra model finite over a commutative
Noetherian central ring cannot describe an infinite canonical wide
category. The number of self-extension directions is unrestricted.
The result also excludes all infinite quotients of that kind from
arbitrary complete models of canonical wide categories.

The condition is not asserted for all canonical categories. Nor is
being a polynomial-identity algebra being substituted for the stated
central finiteness hypothesis. Even functorial finiteness of both
canonical wide categories leaves the mixed extension-cycle issue
in Claim 94. None of the four campaign conjectures is resolved.

This is a proof argument; no computational certificate or data file
was produced.
