# Subquadratic moving first extensions over every field

Date: 2026-12-22T06:33:41+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over any field k.
Write |X|=dimₖ X, hom=dimₖ Hom and ext=dimₖ Ext¹. Let t be
any torsion class of finite modules. Suppose nonzero finite X,Y
vary, independently if desired, subject to the following tests on
each of M=X,Y for all fixed T∈t and F∈t^⊥:

    hom(T,M)+hom(M,F) = o(|M|).                                   (1)

Then

    hom(X,Y)+ext(X,Y) = o(|X||Y|).                               (2)

In particular for **any** growing family of finite bricks B,

    ext(B,B) = o(|B|²).                                         (3)

More generally (3) holds on all families with subquadratic
endomorphism dimensions. No strict separation at t is required.
We allow nets. This is a uniform assertion, in that a prescribed
bound in (2) after normalization follows by imposing sufficiently
small upper bounds on finitely many normalized tests in (1).

We use the [Hom criterion](2026-12-22-061715-subquadratic-endomorphisms-and-uniform-moving-hom-at-every-pair.md) and
[profile decomposition](2026-12-22-062053-orthogonal-products-and-convex-joins-of-profiles-at-infinity.md). In that notation
(1) means that normalized profiles approach C_t. The Hom part
is already proved. The decomposition reduces the first extension
claim to X,Y approaching the **same** C_I for a maximal interval
I=[u,s] containing t and avoiding all functorially finite points.
Indeed take cluster profiles, apply the finite sums of radical
inclusions there and use the cross-term estimate for different
indices. A map with kernel and cokernel of total size l changes
either ext against Z by O_A(l|Z|) using the long exact sequences
through degree two and finite free resolutions through these
degrees. All the assertions of uniformity then follow by compactness.
If endomorphism dimension is subquadratic, every cluster profile
is in some C_t by the Hom criterion, so (3) follows as well,
using the uniform bound on brick division rings for bricks.

## The two signs in the difficult order

Fix I. Use the [relative simples at its endpoints](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md),
with W=s∩u^⊥ and p the absolute weight of a separator for I.
Write P(u) for positives at u and N(s) for negatives at s.
On both lists p>0 tends to zero as dimension tends to infinity.
Let

    R = limsup_{|Z|→∞, Z∈P(u)∪N(s)} ext(Z,Z)/|Z|².

This is finite, using a free cover and the uniform bound
ext(X,Y)≤c|X||Y|. We first show that for U∈N(s), Q∈P(u),

    limsup_{min(|U|,|Q|)→∞} ext(U,Q)/(|U||Q|) ≤ R.                (4)

The proof keeps R in the estimate since we do not assume
any uniform bound on self-extensions over the ground field.

Fix ε>0. Put a=|U|, b=|Q|. We prove by induction on a+b that

    ext(U,Q) ≤ (R+2ε)ab + C(a p(Q)+b p(U)).                      (5)

When both ends are long use the bounded changes
U′⊆U, Q↠Q′ of the relative simple lemma, with quotient and
kernel respectively in W, to obtain simultaneous labels.
There is a constant K independent of the ends with

    ext(U,Q) ≤ ext(U′,Q′)+K

by the long exact sequences and the uniform first-extension
bounds against bounded objects of W in that lemma. The analogous
upper estimate holds for self-extensions of either label by its
own changed label, increasing K if necessary. Set a′=|U′| and
b′=|Q′|. Choose a fixed size threshold so that above it both
changed ends satisfy ext(Z,Z)≤(R+ε)|Z|², and

    K+D² ≤ ε min(a′,b′)²,

where D bounds the dimensions of the division rings of finite
bricks. If either original end is below threshold take C large
enough using the positive minimum of p(Z)/|Z| on those finitely
many labels and the free-cover bound.

The changes preserve p. If Hom(U′,Q′)=0, the reverse Hom is
always zero, so the orthogonal extension bound D² suffices.
Otherwise a nonzero map is monic or epic by the label property
at u. If monic, Q′/U′ is in u. Filter it by members Q_j of
P(u), with total p equal to p(Q)+p(U). The exact sequence gives

    ext(U′,Q′) ≤ ext(U′,U′) + Σ_j ext(U′,Q_j).

In the sum the dimension products total a′b′−(a′)². The expressions
multiplying C total

    a′(p(Q)+p(U)) + (b′−a′)p(U) = a′p(Q)+b′p(U).

Thus the induction hypothesis pays for every term, including the
self-extension and K from the drop in dimension products. In the
epic case filter the kernel inside s^⊥ by N(s). Now the products
drop by (b′)² and the same identity for p applies. This proves
(5), hence (4) by letting dimensions tend to infinity and then
ε tend to zero.

## A subdivision of every long label

Let Z be a long simultaneous negative. Choose a proper nonzero
s-negative sublabel U minimizing p and then minimizing dimension.
Such a sublabel exists by taking a simple submodule, and bounded
dimension permits only finitely many brick types. Put Q=Z/U.
Then Q∈u since Z is simultaneous. In fact Q∈P(u). For a nonzero
proper u-submodule of Q its inverse image would be a proper
subobject of Z in s^⊥ with p strictly smaller than p(U).
Take the first factor of a filtration of that inverse image
by s-negative labels to contradict minimality. This excludes all
proper submodules of Q with nonzero u-radical.

We have

    p(U)=p(Z)+p(Q),       |Z|=|U|+|Q|.

Both |U| and |Q| tend to infinity with |Z|. Indeed bounded labels
on one side have p bounded below away from zero, whereas p on the
other side and on Z tends to zero. Consequently U is simultaneous
for all sufficiently long Z. Otherwise its bounded change to a
simultaneous sublabel of the same p contradicts the second
minimality. Hence

    0 → U → Z → Q → 0                                           (6)

is a sequence of three relative simples at u. For a long
simultaneous positive use the dual argument. The terms then have
the same respective lists U∈N(s), Q∈P(u) and are relative
simples at s.

In either case the [three-term extension formula](2026-12-22-052738-extensions-with-three-relative-simple-terms-over-any-field.md#the-dimensions-and-the-products)
gives

    ext(Q,U) ≤ hom(U,Z)+dimₖ End Q ≤ |Z|+D.                      (7)

Here every nonzero U→Z is monic, so evaluation at a single
nonzero vector is injective on the Hom space. For the positive
middle term one can also use dual evaluation. Crucially (7)
concerns the order opposite to (4).

## Eliminating R

Suppose R>0. Start with any sufficiently long B on either list
and make the bounded change to Z as in (5). Subdivide Z by
(6). By subadditivity on the two arguments, (4), (7) and the
bounded cost K,

    ext(B,B) ≤ ext(U,U) + ext(Q,Q) + (3R/2)|U||Q|.                (8)

Indeed both smaller dimensions grow so the cost |Z|+D+K
divided by their product tends to zero. Since |U|+|Q|≤|B|,
induction gives

    ext(B,B) ≤ (3R/4)|B|² + C′ |B|

with C′ chosen for the bounded starting sizes. This contradicts
the definition of R. Thus R=0, proving vanishing in (4) as well.

## Passing from the two lists to arbitrary approximations

Take the finite cutoff semibricks 𝒫_r,𝒩_r at s as in the
relative simple lemma. For P∈𝒫_r and N∈𝒩_r we also have

    ext(P,N) ≤ |P|+|N|+D.                                        (9)

Here one uses the [opposite extension argument](2026-12-21-232232-filtrations-and-moving-hom-at-any-strictly-separated-pair.md#two-moving-endpoints)
with weak signs. For completeness take a nonsplit middle term X
with N as submodule. Its s-part maps either onto P or to zero.
In the latter case X∈s^⊥. In the former case X∈s since its free
quotient is a quotient of N and cannot be N by nonsplitting.
Suppose X∈s^⊥ and take a shortest nonzero s-free quotient X′,
meaning a quotient in s^⊥. This is a negative label at s.
The map from N to X′ is nonzero, hence monic, and not an
isomorphism by nonsplitting. Now X′/N is a nonzero quotient
of P in s, of weight p(N)−p(X′)≤r. Thus it is filtered by
retained positives and belongs to V_r∩G_r. The minimality
property of P forces X′/N=P up to isomorphism, so X=X′.
In the case X∈s dualize this proof, interchanging the weak
signs. Thus X is a relative simple at s in either case.
Apply the same three-term formula as in (7) to obtain (9).

On the two finite lists after removing W-simples, all ordered
extension dimensions divided by the product of the dimensions
tend uniformly to zero with r. Indeed use R=0 for the diagonal,
orthogonality within each list, (4) and (9) between lists and
the growing lower bound on sizes. For X,Y approaching C_I use
the subquotients V_r M/L_r M of the relative simple lemma at
each fixed r, making negligible changes. Filter them by the
two lists. By (2) of that lemma the dimension fractions on
W-simples have limiting upper bound O(1/m(r)), tending to zero.
Use the free-cover bound for pairs involving these factors and
the uniform estimate for all other pairs. Ordinary subadditivity
in both filtrations proves (2) after letting r decrease to zero.
