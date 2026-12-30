# A closed point detects all its generalizations by limits of modules

Date: 2026-12-24T00:38:07+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [two hypotheses on support](2026-12-24-003514-where-an-approximation-fails-and-how-many-maps-it-needs.md).
In particular A is finite-dimensional self-injective over k, C its
stable category of finite left modules, R a finitely generated even
central ring, E(X,Y) the nonnegative graded stable Hom and V the
classifying support on P. Points include nonclosed points.

For a finite nonzero module U write |U| for its k-dimension and put

    h_U(X) = dim_k Hom_A(X,U)/|U|,
    s_U(X) = dim_k Hom_C(X,U)/|U|.

For a limit h of ordinary profiles use

    s_h(X) = h(X) − h(I_X) + h(X[1]),                                 (1)

where X→I_X is an injection into a finite injective with cokernel
X[1]. This is continuous for pointwise limits and gives s_U at h_U,
since a map through a projective is precisely a map extending across
that injection. Thus stable information is visible to the original
ordinary Hom tests.

## The two results

**Generic lengths.** Let η be any point and q any closed point in
its closure. Choose a finite module L with V(L)=closure{η}. Write

    l(X) = length_{R_η} E(X,L)_η,

using ordinary ring localization at the homogeneous prime η. This is
finite since η is minimal in V(L). It is positive exactly when η∈V(X)
by (2) of the support note. Index the simples by T, put δ_T=dim End(T)
and write I_T for the injective hull of T. Define

    c_l(X) = Σ_T l(T) dim_k Hom_A(X,I_T) / δ_T,
    h_l(X) = (l(X)+c_l(X)) / c_l(A).                                  (2)

Then h_l is a pointwise limit of profiles of projective-free finite
modules U with support exactly {q} and ΩU≅U. In particular

    s_{h_l}(X) = 2 l(X) / c_l(A).

One can use iterated limits in dim closure{η} variables. This statement
permits decomposable U. It specifies actual syzygy eigenprofiles in the
cone of [finite module limits](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md).
The formula can depend on L. Its stable zero set depends only on η.

**Approximations.** Let W be thick containing projectives and let ∂W
be the limits of profiles of indecomposables in W escaping every finite
list of isoclasses. Limits can be nets. For a finite M the following
are equivalent.

1. M has a left W-approximation.
2. M has a right W-approximation.
3. For every h in ∂W, if s_h(W)=0 for each W in W then s_h(M)=0.

In particular the obstruction in (3) uses only ordinary module
profiles, short exact sequences and the class W. It makes no reference
to a chosen cohomology ring. The implication from (1) to (3) works
for every self-injective A without a support hypothesis.

## 1. Recovering an ordinary profile from a period

If U is projective-free with ΩU≅U, use a minimal exact sequence
0→U→I→U→0 with I injective. Such a sequence is supplied by a projective
cover. Its kernel is essential in the middle term since a simple
submodule missed by the kernel would generate an injective summand
mapping monomorphically into U. Thus I is the injective hull of U.
No nonzero map from a simple to U factors through an injective, by the
same argument. With b(X)=dim Hom_C(X,U) it follows that

    I ≅ ⊕_T I_T^{b(T)/δ_T},
    2 dim Hom_A(X,U) = b(X) + c_b(X).

Indeed projective factorizations into U are the image from I.
Consequently h_U=(b+c_b)/c_b(A) and s_U=2b/c_b(A).
For l in (2), c_l(A)>0 since the simples generate C. Scaling b or l
by any positive constant does not change the ordinary profile formula.

Suppose Z has q as an isolated component of its support. Split off
its part Z_q supported exactly there, using disjoint orthogonality
and classification as in Section 1 of the support note. Choose a
positive homogeneous u outside q and put h=deg u. Multiplication by
u gives Z_q≅Z_q[h] in C by the cone support formula. The projective-free
representative U of

    ⊕_{j=0}^{h−1} Z_q[j]

therefore satisfies ΩU≅U. Stable isomorphisms between projective-free
finite modules lift to isomorphisms by Krull–Schmidt.

The function b for this U is a fixed positive multiple of

    X ↦ length_{R_q} E(X,Z)_q.                                        (3)

In detail, E(X,Z_q) is free over k[u] on bases of the first h degrees
by periodicity. Tensor with k(u). Every nonzero constituent is now
over the single residue field Frac(R/q). Indeed R/q is a graded
domain of dimension one, finite over k[u] since reduction modulo u
has only the irrelevant point in its support. The graded annihilator
of E(X,Z_q), when this module is nonzero, has radical q, by (2) of
the support note and periodicity. Localizing at q thus gives the
same module as inverting k[u]∖{0}, and the other parts of Z vanish
there. Its dimension over k(u) is (3) times [Frac(R/q):k(u)], and
is also b(X). This proves the generic length statement for a closed η.

## 2. The effect of a high power in one cut

Let p' be a homogeneous prime immediately above one or more minimal
primes of V(Z) and suppose V(Z) has local dimension one there. Let
f be a homogeneous equation through p' avoiding those minimal primes.
Set Z_n=Z//fⁿ, a cone of the central action of fⁿ. The long exact
sequence localized at p' gives

    lim_{n→∞} length E(X,Z_n)_{p'} / n
       = Σ_{p⊂p'} e(p,p',f) length E(X,Z)_p,                          (4)

where p runs over the minimal primes of V(Z) under p', all lengths
are over the corresponding local rings, and

    e(p,p',f) = length_{R_{p'}} R_{p'} / (p,f) R_{p'}  > 0.

For clarity, put B=R_{p'} and N=E(X,Z)_{p'}. The local dimension
assertion concerns the ordinary localization. After localization the
nonnegative part can be replaced by the whole graded Hom, as in the
support note. Forgetting degrees, the middle length on the left
before division by n is

    length(N/fⁿN) + length(0:_N fⁿ).

The second summand stabilizes since N is noetherian and these kernels
have finite length. The difference of the two lengths is additive
in N by the snake lemma. Compute it on a prime filtration. Finite
length factors contribute zero. On a one-dimensional domain factor
multiplication by f is injective, and the contribution is n times the
length modulo f by filtering in powers of f. The number of factors
at p equals the length at p. This proves (4), including when the
localized module has dimension zero. No regular sequence on N is
needed.

## 3. From a closed point to its generalizations

Write d=dim closure{η} and suppose d>0. Starting with V₀=closure{η},
choose homogeneous equations f₁,…,f_d through q, each avoiding all
the components of the preceding cut. Put V_i=V_{i−1}∩V(f_i).
They have pure dimension d−i and contain q. We use here the principal
ideal theorem and the dimension formula for finitely generated domains
over a field, applied on each component. In particular at each generic
point of V_i the preceding support has local dimension one.
Homogeneous avoidance works over finite fields too. For each minimal
prime of the preceding cut choose a homogeneous element in q outside
that prime and multiply by homogeneous elements in each of the other
minimal primes outside the chosen one. Raise these products to a common
positive degree and sum. Modulo each prime just one term survives.

Set L₀=L and L_i=L_{i−1}//f_i^{n_i}. Their supports are V_i. For
each minimal point p_i of V_i take the length of E(X,L_i) there.
In the top step choose p_d=q. Divide this last length by n₁⋯n_d
and pass to successive limits, first n_d→∞ with all the earlier
exponents fixed, then n_{d−1}→∞, and so on. Formula (4) gives

    lim_{n₁→∞} ⋯ lim_{n_d→∞} length E(X,L_d)_q / (n₁⋯n_d)
       = c l(X),                                                       (5)

where c>0 is the sum over chains from η to q through the successive
components of the products of the e's in (4). Each component in a
cut lies under a component of the preceding support in the geometric
sense, so there is at least one chain. The scalar is independent of X.

Use Section 1 at q on L_d. The same u works throughout, and gives
a finite U for each list of exponents. Apply (5) at X and the finitely
many simples. The normalization in (2) has a positive limiting
denominator, and gives the required profiles. At the intermediate
steps the length combinations also have a positive value on the sum
of the simples since the corresponding points belong to the supports.
Thus the stated iterated limits of normalized profiles exist. There
is no need to interchange the limits or take equal exponents.

## 4. Recovering the obstruction with indecomposables

Given a left approximation M→W₀, precomposition gives a surjection
from stable maps W₀→U onto stable maps M→U for U in W. This proves
the easy implication after division by |U| and passage to limits.

For the converse suppose a finite approximation fails. By the
[support criterion](2026-12-24-003514-where-an-approximation-fails-and-how-many-maps-it-needs.md) one indecomposable summand
has connected support F meeting Z=⋃_{W∈W}V(W) and not contained in
Z. Some irreducible component of F meets Z without being contained
in Z. Otherwise F would split into two disjoint nonempty closed
unions of components. Its generic point η lies outside Z and its
closure contains a closed point q in Z, since Z is specialization
closed. The U from Section 3 belong to W. Their limiting values have

    s_{h_l}(M)>0,        s_{h_l}(W)=0 for every W in W.

To pass to indecomposables fix a finite list W₁,…,W_r from W and
a positive tolerance ε. Write the profile of U as the weighted average
of profiles of indecomposable summands, with weights their relative
dimensions. Choose U with s_U(M) above half its positive limit, and
Σ_i s_U(W_i) arbitrarily small. The weight on summands with any
s(W_i)≥ε is at most Σ_i s_U(W_i)/ε. Since s(M)≤|M|, some remaining
summand has s(M) at least a quarter of the positive limit. The
summands are projective-free. To avoid any finite list of them include
them among the W_i and decrease ε below the reciprocal of each
dimension, using their nonzero stable identities. Direct these choices
by finite demands and shrinking tolerances. Compactness of the product
of the intervals [0,|X|] gives a cluster profile in ∂W with the desired
values. Equivalence of the two sides follows from the support criterion.

## 5. Exactly which points occur?

For an ordinary profile h write

    N_h = {X | s_h(X[j])=0 for all integers j}.

This is thick by the triangle inequalities for stable Hom dimensions.
For a point η put P_η={X | η∉V(X)}. Then

    N_h=P_η for some limit of indecomposables in W
       ⇔   closure{η} meets Z.                                        (6)

Here the closure of the set of profiles allows finite points. When η
is nonclosed, one may require escape from every finite list and take
all approximants supported at any one prescribed closed point q of
the intersection.

Indeed in Section 4 take L in place of M and demand small values on
every finite list of tests X with η∉V(X), including shifts. This gives
N_h⊇P_η and L outside N_h. Since every object supported at η in the
sense η∈V(X) thickly generates L, equality follows. Escape for
nonclosed η follows by taking the summands supported at q and using
them as tests. For closed η in Z use any indecomposable with support
{η} and (3) of the support note. Conversely if the intersection is
empty all shifts of L are orthogonal to W, which forces L into N_h.

In fact the P_η are exactly the proper meet-prime thick subcategories
of C. Here meet-prime means that containment of an intersection of
two thick subcategories forces containment of one of them. By
classification each P_η has this property. Conversely take the
complement of the specialization-closed region of a proper meet-prime.
Any two points of the complement have a common specialization in it,
by intersecting their closures. Finite dimension gives a point η
maximal under specialization in the complement. It must specialize
all its points. The complement is precisely the generalizations of η.
Thus the points can be recognized by taking the meet-prime N_h.
The closed sets are given by X outside N_h, by realization of closed
supports. This description uses the ordinary profile space and
stable operations alone.
