# Reverse-arrow derived localization has no nonzero compact local objects

Date: 2026-10-10T02:31:19+09:00
Agent: /root/adjoint_construction; assembled by /root
Status: proved/agent; new construction and obstruction, not independently
audited or owner-checked. No QPA computation or canonical edit.

The source H is the formal70-dimensional coefficient supplied by
/root/cotilting_construction: two objects a=N_F,b=F, with one degree2
arrow α:a→b and s=67 degree2 arrows β_i:b→a, and every product of
two radical arrows zero. Fix β=β_1. This note constructs the actual
derived localization at β and proves that its restriction functor has
no nonzero perfect value. In particular the ordinary free66-generator
algebra is not a valid replacement for this derived quotient.

All proofs work over any field and for every s>1.

## 1. Locality and minimal perfect complexes

Use right modules P_a=Hom_H(-,a), P_b=Hom_H(-,b), and the convention
H^i(X[t])=H^(i+t)(X). The morphism to invert is

    β:P_b → P_a[2].                                       (1)

Write M_a=M(a) and M_b=M(b). A dg module M is β-local precisely when
the induced action map

    β*:M_a → M_b[2]                                       (2)

is a quasi-isomorphism. Equivalently RHom_H(cone(β),M)=0.

Every perfect H-module has a finite minimal graded-projective model.
Here is the needed finite-retract justification. A finite cell model
can first be minimized by cancelling scalar differential isomorphisms.
All remaining entries lie in the square-zero radical J. Every
null-homotopic degree-zero chain map consequently has its entries in J,
so the ideal of such maps has square zero. A homotopy idempotent e
lifts to a strict idempotent by replacing it with
e+(1−2e)(e²−e). Its graded image is finite graded-projective, hence a
finite sum of shifts of P_a,P_b, and its differential remains minimal.
Since every radical entry has degree2, that differential lowers free
generator degree by one. Thus the finite graded-projective model is
itself a finite cell model. A nonzero minimal model cannot be
contractible: reducing a contracting homotopy equation modulo J
would make its identity zero.

Let a_i and b_i be the numbers of its P_a and P_b generators in
degree i. They are nonnegative integers of finite support. The
differential is described by ordinary linear maps

    A_i:k^(a_i) → k^(b_(i−1)),
    B_i:k^(b_i) → k^(s a_(i−1)).                           (3)

The first uses the unique α arrow and the second all s β arrows.
No further differential condition is needed: all radical products
vanish. At vertex a the underlying complex consists of the a_i unit
spaces and the α copies of the b_i spaces; at b it consists of the
b_i unit spaces and the s β copies of the a_i spaces. Its cohomology
is consequently

    H^d(M_a)=ker A_d ⊕ coker A_(d−1),
    H^d(M_b)=ker B_d ⊕ coker B_(d−1).                     (4)

In the first cokernel the target is k^(b_(d−2)); in the second it is
k^(s a_(d−2)). These are actual unit/radical decompositions of the
vertex complexes, not Euler-class identities.

## 2. No nonzero reverse-local compact module

The action β* in(2) kills the entire cokernel summand of H^d(M_a).
On the unit summand it is the inclusion into the β_1 coordinate,
followed by projection to the radical cokernel in H^(d+2)(M_b).
It has no component in the unit kernel summand of that target.

Therefore β-locality forces, for every i,

    A_i surjective,       B_i injective,                   (5)

and the induced map

    ker A_i → k^(s a_i)/im B_(i+1)                        (6)

must be an isomorphism. Taking dimensions in this actual isomorphism,
and using(5), gives

    a_i−b_(i−1)=s a_i−b_(i+1),
    b_(i+1)−b_(i−1)=(s−1)a_i.                             (7)

Summing(7) over all integers is legitimate because the generator
counts have finite support. Its left side telescopes to zero. For
s>1 its right side is a sum of nonnegative integers, so all a_i=0.
Surjectivity of A_i then gives all b_i=0. We have proved

    Perf(H) ∩ {β-local modules} = 0,       s>1.             (8)

This is a compactness obstruction, not just an Euler obstruction.
It allows arbitrary widths, multiplicities, retracts, and all actual
differentials. It does not require the local object to be an ordinary
module or to have scalar actions for the other β_i.

For comparison, if s=1, equation(7) forces all b_i=0 by finite
support, and the β-local perfect objects are exactly the finite
sums of shifts of P_a. Thus the distinction s>1 is essential.

## 3. An explicit model of the actual derived quotient

Shift the object a to a'=a[2]. In the resulting equivalent two-object
dg category H', the β_i:b→a' have degree0 and α:a'→b has degree4.
The length-two products are still zero. This makes the chosen arrow
to invert have degree0.

Here is a complete cofibrant dg presentation. For every nonempty
composable word w in the original α,β_i arrows, introduce an arrow
z_w with the same endpoints and degree

    |z_w| = sum_(γ in w)|γ| − length(w) + 1.               (9)

The length-one z_γ are the original arrows. Let Q be the free dg
category on these generators, with differential

    d z_w = sum_(w=u v, u,v nonempty) (−1)^length(u) z_u z_v.
                                                               (10)

Products in(10) use the ordinary algebra-word convention, so the
rightmost factor is traversed first. The formula has degree1.
Every original arrow has even degree, and the two contributions to
each triple subdivision cancel, proving d²=0.

Sending length-one generators to their arrows and every longer
generator to zero defines Q→H'. It is a quasi-isomorphism. Indeed,
fix an underlying arrow word of length n. Products of the z_w with
that underlying word are indexed by the subsets of its n−1 possible
cuts. The differential adds a cut, with the signs in(10). For n≥2
this is the tensor product of n−1 two-term identity complexes and
is acyclic. For n=1 it leaves just the original arrow. Units also
survive. This proves the assertion without a finite truncation of
the resolution. Adjoining the generators in increasing word length
makes Q cofibrant under the free category on β_1.

Now adjoin a strict inverse γ:a'→b to z_(β_1), with

    γ z_(β_1)=1_b,       z_(β_1) γ=1_(a'),       dγ=0,

and take the b-corner. Denote that dg algebra by Γ. Because the two
objects are now strictly isomorphic, taking the corner is a Morita
equivalence. This is an explicit model of the derived Cohn
localization, or equivalently of

    Perf(H) / thick(cone(β)),

after idempotent completion. Its differential retains every generator
and term of(9)–(10); ordinary inversion in H' itself would omit them.

For the homotopy-invariant pushout framework, see Braun–Chuang–Lazarev,
*Derived localisation of algebras and modules*, arXiv:1505.01146v3,
local source `references/items/arxiv/1505.01146v3/source/localisation.tex`:
balancing/cofibrant replacement at lines294–325, and derived Cohn
localization and its local-module interpretation at lines1010–1064.
The two-object version here is the same relative free-arrow pushout
over the semisimple vertex algebra k². Its cofibrant replacement was
given explicitly above. The general localization framework is sourced;
this concrete dg presentation and the computations below are agent
construction. [Versioned source](https://arxiv.org/abs/1505.01146v3).

## 4. The free algebra is only H⁰; explicit higher classes survive

Transport every generator of Q into the b-corner using γ and β_1.
Set x_1=1 and x_i=γβ_i for i≥2. The only degree-zero generators of
Γ are x_2,...,x_s, and there are no negative-degree generators or
degree-one generators. Thus

    H⁰(Γ)=F=k⟨x_2,...,x_s⟩,       Γ¹=0.                   (11)

In low positive degrees put

    t=αβ_1,                         |t|=4,
    r_i=γ z_(β_i α) β_1,            |r_i|=3,
    q_j=z_(α β_j),                  |q_j|=3,
    u_ij=γ z_(β_i α β_j),           |u_ij|=2.

Formula(10) gives the actual differentials

    d r_i=−x_i t,       d q_j=−t x_j,
    d u_ij=r_i x_j−x_i q_j.                              (12)

The degree-two chains form the free F-bimodule on all s² symbols
u_ij; the degree-three chains form the free F-bimodule on r_i,q_j.
For i,j≥2 define

    w_ij=u_ij−x_i u_1j−u_i1 x_j+x_i u_11 x_j.              (13)

Equation(12) gives d w_ij=0. Since Γ¹=0, these are not boundaries.
In fact they give the full kernel in degree2. To see this, replace
the u_ij basis by

    u_11,
    u_i1−x_i u_11                  (i≥2),
    u_1j−u_11 x_j                  (j≥2),
    w_ij                           (i,j≥2).

The differentials of the first three groups are respectively

    r_1−q_1,       r_i−x_i r_1,       q_1 x_j−q_j.

Together with r_1 these form a basis of the free degree-three
F-bimodule. All of these basis changes are explicitly triangular
and invertible over F-bimodules; they do not use commutativity.
Consequently

    H²(Γ) = F ⊗_k k^((s−1)²) ⊗_k F.                     (14)

For s=67 this is free of bimodule rank4356 and is nonzero over every
field. Therefore the ordinary free66-generator algebra in(11) is
not quasi-isomorphic to the actual quotient Γ, and the ordinary
universal localization cannot be substituted for the derived one.
No assertion about a closed form for all higher cohomology is needed:
(9)–(10) give the full dg model, while(14) already separates it from
the ordinary algebra.

## 5. Actual adjunction and the finite-cohomology witness question

Let L:D(H)→D(Γ) denote derived localization followed by the corner
Morita equivalence, and R its restriction/right-adjoint functor. Then

    L ⊣ R,       L R ≅ Id.                               (15)

The counit in(15) is the actual localization counit. The functor R
is fully faithful, with essential image the β-local modules. This
retains the genuine derived adjunction, rather than deriving a claim
from the H⁰ quotient.

There are nonzero finite-cohomology Γ-modules. For example send every
x_i with i≥2 and every positive-degree generator to zero to obtain
Γ→k. In original H conventions its restriction has

    M_a=k[2],       M_b=k,
    β_1 acting invertibly,       α=β_i=0 for i≥2.

Equivalently it is the quotient in the exact sequence

    0 → S_b^(s−1) → P_a[2] → M → 0.                       (16)

It is nonzero and finite, but not perfect by(8).

More generally, there is no nonzero Γ-module N of any size for which
R(N) is perfect over H. Indeed R(N) is β-local, hence zero by(8) if
perfect, and full faithfulness of R then forces N=0. In particular
there is no nonzero finite-cohomology module satisfying the requested
compact restriction condition.

Thus L preserves compact objects into the quotient, but its actual
right adjoint has no nonzero compact value in Perf(H). This prevents
using the localization and its restriction as a nonzero compact
return on the original70-dimensional coefficient. It does not
exclude an enlarged ambient category with additional gluing objects
and a different compact right-adjoint realization.

The cone C_β is consequently a proper thick-generator candidate
whose right orthogonal inside Perf(H) is zero, while its Verdier
quotient is nonzero. These statements are compatible because the
local restriction objects lie outside Perf(H). In particular one
must not infer thick(C_β)=Perf(H) from its zero compact right
orthogonal.

## 6. Contrast with forward-arrow localization

For α:P_a→P_b[2], locality requires M_b→M_a[2] to be a
quasi-isomorphism. In the notation(3)–(4), this instead forces all
B_i surjective, all A_i injective, and

    a_(i+1)=s a_(i−1).                                   (17)

Finite support makes every a_i zero. Hence the forward-local
perfect objects are exactly finite sums of shifts of P_b, with
zero minimal differential. In particular they are nonzero.

The whole forward derived localization is Morita equivalent to k.
An explicit adjunction is

    L_α(X)=X⊗_H^L D P_b,
    R_α(V)=P_b⊗_k V.                                    (18)

The counit L_αR_α→Id is the isomorphism induced by
P_b⊗_H D P_b=k. The image is α-local, and the unit's cone is
generated by C_α=cone(α); this can be checked on P_a,P_b, which
generate D(H). Thus(18) is the actual localization adjunction.
Its right adjoint preserves compacts, unlike(15). On perfect
objects L_α is also D RHom_H(−,P_b).

The asymmetry between the two arrows is therefore explicit at the
compact-localization stage: the unique forward arrow has a perfect
local image, whereas any chosen one among multiple reverse arrows
has none. This is an obstruction to the proposed return, not a
Gorenstein-symmetry counterexample.

## 7. Complete criterion for reverse-arrow matrix cones

The same argument determines all matrices of reverse arrows in this
single degree. Let p,q>0, and let

    f:P_b^p → P_a[2]^q,
    f_(ℓ,j)=sum_(t=1)^s c_(ℓ,j,t) β_t.                    (19)

Let C_f=cone(f). Define its flattened coefficient map

    C_f^flat:k^q → k^(s p)

by putting c_(ℓ,j,t) in row(j,t), columnℓ. The notation C_f^flat
denotes this ordinary coefficient matrix, not the cone itself.

**Matrix criterion.** A nonzero f-local perfect H-module exists if
and only if

    q=s p   and   C_f^flat is invertible.                 (20)

When(20) holds, the f-local perfect objects are exactly the finite
sums of shifts of P_a. When(20) fails, there are none.

To prove this, the local map on a module M is

    M_a^q → M_b[2]^p.                                    (21)

For a minimal perfect model, it still kills every radical cokernel
on the source and misses every unit kernel in the target. The
assumptions p,q>0 therefore force all A_i surjective and all B_i
injective. Comparing the remaining actual cohomology dimensions
gives

    q(a_i−b_(i−1))=p(s a_i−b_(i+1)),
    p b_(i+1)−q b_(i−1)=(ps−q)a_i.                       (22)

If M≠0, some a_i is nonzero, since A_i surjective would otherwise
force all b_i zero. Let l and u be the smallest and largest such
indices. Injectivity of B_i gives b_(l−1)=0. Surjectivity of A_i
gives b_(u+1)=0. At these two endpoints, equation(22) becomes

    p b_(l+1)=(ps−q)a_l,
    −q b_(u−1)=(ps−q)a_u.

All multiplicities are nonnegative and a_l,a_u are positive. The
first equation forces q≤ps and the second q≥ps. Thus q=ps.
Equation(22) now says b_(i+1)=s b_(i−1); finite support forces
every b_i=0. The differential is zero and M is a finite sum of
shifts of P_a. On each nonzero such summand, (21) is precisely
the flattened matrix C_f^flat. This proves both directions of(20).

When(20) holds, a change of basis in P_a[2]^q identifies f with
p copies of the universal reverse-arrow column

    f_all:P_b → P_a[2]^s,       f_all=(β_1,...,β_s)^T.      (23)

Its cone is R_a(b)[1]. Thus the surviving case is the existing
local68-dimensional mutation block, up to copies and isomorphism;
there is no additional matrix parameter hidden in(20).

The zero-size cases are outside the matrix criterion as stated.
If p=0,q>0, killing C_f means killing the vertex a. If q=0,p>0,
it means killing vertex b. If p=q=0, the cone is zero and imposes
no condition. The earlier vertex-mortality theorem covers the first
two cases; no positive-size argument is silently applied to them.

## 8. Consequence for an actual compact adjunction killing the cone

Let F⊣G be enhanced exact endofunctors of Perf(H), with G taking
perfect objects to perfect objects. Suppose F(C_f)=0. This is a
hypothesis on the proposed return F, distinct from saying that a
module is f-local. Adjunction gives, for every perfect Y,

    RHom(C_f,GY)=RHom(F C_f,Y)=0.                          (24)

Thus it is the values of the right adjoint G that must be f-local.
Conversely, if(24) vanishes for every Y, take Y=F C_f to obtain
F C_f=0. This keeps the direction of the localization condition
explicit.

If(20) fails, the matrix criterion forces G=0, hence F=0. Therefore
a nonzero compact adjunction cannot kill C_f in that case. In
particular it cannot kill the cone of any nonzero individual reverse
arrow, or of any reverse-arrow matrix failing(20).

Suppose(20) holds. Let j:Perf(k)→Perf(H) send k to P_a, with

    l(X)=D RHom(X,P_a),       r(X)=RHom(P_a,X),
    l ⊣ j ⊣ r.

The criterion gives Im(G)⊂Im(j). Thus G=jV with V=rG, using the
actual equivalence between the full image of j and Perf(k).
The functor V has left adjoint F j. Taking the left adjoint of
G=jV therefore gives the natural factorization

    F=(F j) l.                                            (25)

Put W=F(P_a). An enhanced exact functor out of Perf(k) is tensor
with its value on k, so(25) gives the concrete rank-one form

    F(X)=W⊗_k l(X),
    G(Y)=P_a⊗_k RHom(W,Y).                                (26)

The counit FG→Id is the actual evaluation
W⊗RHom(W,Y)→Y, since l(P_a)=k. The unit is the coevaluation
X→P_a⊗l(X), followed by the map induced by the identity of W.
Thus(26) is a factorization of the adjunction, including its maps.

Finally put V_0=l(W). Iterating(26) gives

    F^n(X)=W⊗V_0^(⊗(n−1))⊗l(X),       n≥1.               (27)

If W=0 then F=0. If W≠0 and V_0=0 then F²=0. If both are
nonzero, tensor products of finite nonzero complexes over a field
are nonzero, so ker(F^n)=ker(l) for every n≥1. In all cases the
finite F-lifetimes are bounded by two. Thus this entire matrix-cone
family cannot produce the unbounded finite-lifetime mechanism.

The current boundary is now explicit: a next nonvertex construction
must use a genuinely mixed perfect complex, outside these single-degree
reverse-arrow matrix cones, or a different coefficient. Nothing here
classifies all mixed complexes or all compact adjunctions on H.
