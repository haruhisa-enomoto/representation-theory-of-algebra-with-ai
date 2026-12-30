# Graded framings and the separated radical

Date: 2026-09-10T18:15:41+09:00
Agent: /root

Status: proved/agent. The factorization and vanishing statements work
over every field. The two-middle bound and its orbit extension use
the existing boundary certificate over characteristic five, and are
stated over algebraically closed fields of that characteristic.
The global candidate bound and AUS-047 remain open.

Use the 28-dimensional A=B[N], right modules and path products of the
[construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
Write Q_j=P_j/soc P_j for the old projectives, and put
R=I_c/soc I_c. Its old part is Q_b, graded with its generator in
degree zero, and its new space has degree one.

## The class and the theorem

Let Σ be the separated quiver with vertices (j,1),(j,2), j=a,b,c,
and one arrow (j,1)→(l,2) for each old arrow j→l. Its nine arrows
make its path algebra hereditary. In particular its indecomposable
injectives are the three source simples, of dimension one, and the
three injectives at sinks, of dimension four.

Consider graded A-modules M with new space V in degree one and old
restriction Y satisfying:

1. Y is generated in degree zero and supported in degrees 0,1,2;
2. Y has no socle in degree zero;
3. rad Y, viewed on Σ in degrees one and two, has no nonzero
   injective direct summand.

Exclude S_o summands. Call this class D. The framing maps land in
Y₂, hence in its socle. The class allows V=0. Conditions 2 and the
exclusion of S_o hold automatically for an indecomposable with both
parts nonzero and the other specified grading properties: either
violating subspace splits as a simple direct summand.

**Theorem.** Let M∈D be indecomposable with V≠0 and Y≠0, and put

    d=dim_k Hom_gr A(M,R).

Over every field there is an epimorphism

    π:τ_A M → R^d                                      (1)

such that every graded map τ_A M→M′, for M′∈D, factors uniquely
through π. If d=0, the almost split middle of M is indecomposable
over every field. Over an algebraically closed field of characteristic
five, α_A(M)≤2 for every d, and its whole defined nonprojective
τ-orbit has α≤2.

In particular this controls arbitrary mixed sums

    Y∈add(Q_a⊕Q_b⊕Q_c),

with arbitrary framings. Their zero-new-space and S_o cases are
already controlled old endpoints and the simple injective. If Y
has no Q_b summand, then d=0 for the proper framings in the theorem.

## A uniform vanishing lemma

Let P be a direct sum of graded old projectives whose generators
have degrees one or two, let Q be generated in degree zero, and
let f:P→Q be graded. If Y satisfies conditions 1–3 above, then

    Hom_gr B(ν_B ker f,Y)=0.                            (2)

Indeed B is graded Frobenius, so ν_B is exact. Put I=ν_B P and
J=ν_B Q. Their socles have the same degrees as the corresponding
projective generators. Thus J has no positive-degree space, and

    T=ker(I→J) satisfies T_{≥1}=I_{≥1}.

A summand of I with socle in degree one contributes a source
simple on Σ to I_{≥1}; a summand with socle in degree two
contributes an indecomposable sink injective on Σ. Hence I_{≥1}
is injective on Σ. Every map from it to rad Y is zero. To justify
this last statement, a quotient of an injective in a hereditary
category is injective; its image would therefore split off rad Y,
contrary to condition 3.

Any graded map T→Y consequently vanishes in positive degrees.
It vanishes in negative degrees by the support of Y. Its degree-zero
image is annihilated by all arrows, since their images lie in degree
one, so condition 2 kills that image as well. This proves (2).

The old radical of each Q_j satisfies condition 3. It is the heart
H_j=rad P_j/soc P_j, on degrees one and two. Its degree-zero
endomorphism ring is k: in the exterior description, the relations
x_i²=0 force the map on the three degree-one basis vectors to be
diagonal, and x_i x_l=−x_l x_i force the three diagonal entries
to agree. The induced map on degree two is then the same scalar.
This argument also works in characteristic two and respects the
cyclic vertex grading. Thus H_j is indecomposable on Σ. Its
dimension is six, so it is neither a source simple nor a sink
injective on Σ. Direct sums of these hearts have no injective
direct summand. This proves the asserted applicability to mixed Q_j.

## Cubic relations in the old restriction

Choose a graded decomposition

    Y=(Q_a⊗W_a)⊕(Q_b⊗W_b)⊕(Q_c⊗W_c)⊕Y_* ,            (3)

where Y_* has no Q_j summand. The minimal projective presentation
of Y_* has relation generators only in degrees one and two.

For if its first syzygy had a minimal generator in degree three,
that generator would lie in the degree-three socle of its projective
cover. A complement to the radical in that highest-degree space
splits off as a graded simple S_i⟨3⟩. The graded stable syzygy
equivalence for the self-injective algebra B then gives a Q_(i−1)
summand of Y_*: the injective envelope of S_i⟨3⟩ is P_(i−1)
generated in degree zero, with quotient Q_(i−1). There are no
projective summands to hide this decomposition, since Y_* is
annihilated by soc B. Krull–Schmidt in the stable category and
then in mod B therefore contradict the choice of Y_*.

It follows in particular that the whole degree-three socle of the
projective cover of Y_* is generated by its lower-degree relations.

Use the monomial descriptions of Hom_B(N,Q_j) from the
[preceding proof](2026-09-10-175230-socle-quotient-framings-and-one-module-factorization.md).
The framing projected onto the first three summands in (3) has
the form

    u=(q_02 L₀+q_12 L₁, q_01 F, 0),
    w=(0, q_02 G+q_12 H, q_01 C),                       (4)

where L₀,L₁:V→W_a, F,G,H:V→W_b, and C:V→W_c.
The component in Y_* is any allowed framing into (Y_*)₂.
Indecomposability with V,Y nonzero forces

    im L₀+im L₁=W_a,
    im F+im G+im H=W_b,
    im C=W_c.                                         (5)

Otherwise a complementary copy of some Q_j, receiving no framing,
would be an old direct summand of M.

## The presentation of the framed module

The minimal cover of M is its old projective cover, generated in
degree zero, plus P_o⟨1⟩^dim V. Its kernel has zero new component
and can have generator degrees only one, two and three. In addition
to the degree-one and degree-two relations of Y_*, it has one
degree-two relation for each new u and w generator. Choose these
as new-arrow generators minus homogeneous old lifts of their images.
Their P_o components are the identity coefficients on V.

Modulo the old lower-degree relations, the possible degree-three
kernel top consists of the old socles from the Q_j parts and the
new socle V at c. Multiplying the u relations by x₀,x₁ generates
the entire Q_a socle by (5); multiplying the w relations by x₂
generates the Q_c socle. Any additional contributions in the old
cover of Y_* are cancelled by its lower-degree relations.

The remaining degree-three calculation at c is therefore exactly
the calculation in the preceding proof: in V⊕W_b the generated
subspace is spanned by

    (v,−F(v)), (v,−H(v)), (0,G(v)).

Consequently the only degree-three summands of the minimal P₁
are P_c⟨3⟩^d, where

    d=dim W_b/(im G+im(F−H)).                           (6)

Project the presentation to the old part of P₀. The projected
degree-one and degree-two columns already generate the old socle:
on Y_* this was just proved, and on each Q_j part it follows
from (5). Thus a graded domain basis change makes every projected
degree-three column zero, leaving the lower-degree columns unchanged.
Writing K for the kernel of the remaining projected map gives

    (τ_A M)|_B = ν_B K ⊕ P_b^d,                        (7)

with the P_b generators in degree zero. Equation (2) applies to K
and to every target old restriction in D.

## Factorization through R

Project τM⊂ν_A P₁ onto the d summands ν_A P_c⟨3⟩=I_c,
then quotient them by their socles. This gives π in (1).
Its old part is surjective by (7). At the new vertex in degree
one, the map ν_A P₁→ν_A P₀ has target S_o^dim V. Each of the
two unchanged groups of new-arrow degree-two relations contributes
an identity map onto this target. Therefore arbitrary coordinates
in the d extra I_c summands can be adjusted in the lower-degree
summands to lie in the kernel. The new part of π is surjective too.

For any graded map τM→M′ with M′∈D, equation (2) kills ν_B K.
On P_b^d its old part kills the socle in degree three, since the
target has no such degree. It therefore kills the old part of
ker π. The image of the new part of ker π is killed by both
target framing arrows and must be zero, since M′ has no S_o
summand. This proves unique factorization through the epimorphism π.

Finally, Hom_gr B(Y_*,Q_b)=0. Any nonzero graded map from a
degree-zero-generated module to Q_b is surjective, and Q_b is
projective over B/soc B, so it would split off a forbidden Q_b
summand of Y_*. The cross maps Q_a,Q_c→Q_b in degree zero
are also zero. Hence a map M→R is determined by a functional on
W_b annihilating im G+im(F−H). Equation (6) is precisely
d=dim Hom_gr A(M,R), as claimed.

## The outgoing sequence of R

The existing characteristic-five certificate proves that the almost
split sequence ending at R has exactly one injective middle summand.
More explicitly, its entry `I3/soc` has middle dimension vectors

    (1,2,3,3) for I_c, and (2,7,7,6) for the other summand.

The second summand is indecomposable and is not injective: all
indecomposable injectives have total dimension one or nine. The
certificate and its scalar-extension proof therefore give
α(R)=2 and i(R)=1 over characteristic five. See the
[boundary manifest](../../../results/auslander-questions/three-graded-two-middle-candidate.md)
and the construction note for the verified scope and transport.

No projective occurs in the almost split sequence starting at R.
An irreducible map from R to a projective would make R a summand
of its radical. Every projective radical is old, whereas R has a
nonzero new space. The translation identity

    α(τX)=α(X)−p(X)+i(τX)

with X=τ⁻¹R consequently gives α(τ⁻¹R)=1. Thus R has an
indecomposable middle in its outgoing almost split sequence. In
the graded category this also holds by the checked Gordon–Green
forgetful theorem. Over an algebraically closed field it implies

    dim_k Irr_gr A(R,M)≤1  for every indecomposable M.    (8)

This is an ambient assertion, independent of any hereditary
subcategory containing the framed modules.

## Counting the middle summands

The radical-cube criterion in the preceding proof applies to (1)
and (8): if L=τM and M are both different from R, and every map
L→M factors through copies of R, then its almost split middle
has at most two summands. Recall its reason. With at least three
middle summands, the diagonal length-two mesh products are linearly
independent modulo rad³ except for the full mesh relation. But
factorization through R and (8) make all of them proportional to
the one product through the at-most-once-occurring R summand.
That is impossible with three or more summands.

The case M=R has α=2, and τM=R has α(M)=1 by the outgoing
calculation. When d=0 the stronger Hom_gr(τM,M)=0 makes the
middle indecomposable by the earlier idempotent argument, over
every field. The forgetful theorem preserves these middle counts,
including projectives and multiplicities.

The proper indecomposables considered here are nonprojective.
Old projectives have a nonzero soc B action, and P_o has its
whole old restriction generated by the framing; here the framing
lands in rad Y. Neither can occur. Old endpoints with V=0 are
already covered by Claim 18 in the stated characteristic, and the
only zero-old-part indecomposable is S_o. The usual complete
boundary and translation argument gives the asserted orbit bound.

## Canonical implications

This strengthens Claim 23 beyond the three separate Q_j families,
first to arbitrary mixed sums and then to the stated class D.
It also identifies an ambient reason for the single-successor
bound on R; no Kronecker-component theorem is needed for this
stronger proof. The preceding proof remains valid at its scope.

The radical condition is substantive. For example rad P_j shifted
to generator degree zero has an injective separated-quiver radical,
so it is not included by this test. Framings in other degrees,
old modules outside the grading conditions, and nongradable
modules also remain outside it. No assertion that every remaining
τ-orbit meets D has been proved. The global α(A)≤2 condition
and AUS-047 remain open.

This proof reuses the existing boundary certificate. It adds no
new numerical claim, data/ artifact, or live process.
