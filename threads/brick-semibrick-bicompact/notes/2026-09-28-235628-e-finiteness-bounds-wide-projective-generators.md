# E-finiteness bounds wide projective generators

Date: 2026-09-28T23:56:28+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Result

Let A be a nonzero finite-dimensional algebra over an algebraically
closed field k of arbitrary characteristic. All modules are finite right
modules. Suppose A is E-finite. Fix the positive constant c_A from
[Claim 85](../CLAIMS.md#85-e-finiteness-forces-a-uniform-quadratic-euler-gap),
so that

    dim End_A(X)-dim Ext_A^1(X,X) >= c_A (dim_k X)^2

for every nonzero X of projective dimension at most one.

If a nonzero wide subcategory W has a finite projective generator of
ambient projective dimension at most one, its basic projective generator
P satisfies

    dim_k End_A(P) <= dim_k P <= 1/c_A.                         (1)

There are only finitely many such wide subcategories of mod A.
Dually, there are only finitely many wide subcategories with a finite
injective cogenerator of ambient injective dimension at most one; their
basic injective cogenerators have dimension at most 1/c_(A^op).
No global assumption that every wide subcategory is functorially finite
is needed.

Equivalently, there are only finitely many epiclasses of finite-dimensional
ring epimorphisms A->S with Tor_1^A(S,S)=0 and pd_A(S_A)<=1. Their
targets satisfy the sharper regular-module bound dim_k S<=1/c_A.

Consequently, over an arbitrary A in the stated field scope, infinitely
many distinct wide subcategories with generators of the first kind, or
cogenerators of the second kind, force E-infinitude. By the audited
Mousavand--Paquette theorem in
[brick-conjectures:53](../../brick-conjectures/CLAIMS.md#53-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family),
they therefore force infinitely many bricks
of one dimension vector stable for one integral weight, as well as an
infinite semibrick of that vector.

This does not prove that brick infinitude supplies either family of wide
subcategories.

## An intrinsic dimension inequality

Replace the given generator by its basic version P: one copy of each
indecomposable projective object of W. This is possible because W is a
length category and has the given finite projective generator. Removing
repeated summands preserves the ambient projective-dimension bound.
The exact equivalence

    Hom_W(P,-): W -> mod Gamma,       Gamma=End_A(P),

takes P to the regular right Gamma-module. The algebra Gamma is basic:
its simple modules are one-dimensional over the algebraically closed
field. Let S_1,...,S_r be the simple objects of W, and let m_i be the
multiplicity of S_i in an intrinsic composition series of P. Then

    dim_k Gamma = sum_i m_i,
    dim_k P     = sum_i m_i dim_k S_i.                           (2)

The second equality holds because the inclusion W -> mod A is exact.
Every S_i is nonzero, so (2) proves dim Gamma<=dim P.

This is an inequality for the basic intrinsic generator. It does not
assert that End_A(M) has dimension at most dim M for an arbitrary
tau-rigid module M.

Since W is full and extension-closed, its first extension groups agree
with the ambient first extension groups. Projectivity of P in W thus gives
Ext_A^1(P,P)=0. Applying the Euler gap yields

    c_A (dim P)^2 <= dim End_A(P) <= dim P,

which proves (1).

## Bounded generators give only finitely many categories

The generator P is tau-rigid. Indeed, its projective resolution has length
at most one, and the vanishing Ext_A^1(P,P)=0 says that applying
Hom_A(-,P) to its projective presentation is surjective in the required
degree. This is the projective-presentation criterion for tau-rigidity.

There are only finitely many tau-rigid modules of bounded k-dimension.
For completeness, if D=dim_k A and dim_k M<=N, a minimal projective cover
P_0 of M has at most N indecomposable summands and dimension at most DN.
Its kernel has dimension at most DN, so its minimal projective cover P_1
has at most DN indecomposable summands. Thus only finitely many g-vectors
[P_0]-[P_1] occur. The injectivity of the g-vector map on tau-rigid
modules gives the assertion.

The exact source for that last input is Demonet--Iyama--Jasso,
*tau-tilting finite algebras, bricks and g-vectors*,
[arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6), local
`references/items/arxiv/1503.00285v6/source/content.tex`,
lines 1650--1670, Theorem `order-implies-epi`, first assertion.
It holds over arbitrary fields. Only the algebraically closed case is
needed here.

Finally, P determines W:

    W=wide_A(P).                                                 (3)

Every object of W is the cokernel of a map P^a->P^b, by a finite
presentation over Gamma. Any wide category containing P contains these
cokernels. The opposite inclusion in (3) follows because W is wide and
contains P. The dimension bound and finiteness of bounded tau-rigid
modules now prove finiteness of the categories.

Apply the entire argument to A^op and vector-space duality for injective
cogenerators. E-finiteness is preserved by taking the opposite algebra.
Equivalently, an intrinsic injective copresentation shows W=wide_A(I)
for its basic injective cogenerator I.

For the ring-epimorphism formulation, the finite-wide correspondence
identifies these categories with the epiclasses in question. Restriction
takes the regular S-module to a projective generator of the image, so
its projective dimension is at most one exactly when that of the basic
image generator is. Fully faithful restriction gives
End_A(S_A)=End_S(S_S), of k-dimension dim_k S. The Tor condition makes
the image extension-closed, so Ext_A^1(S,S)=0. The Euler gap applied
directly to S gives dim_k S<=1/c_A.
The correspondence is the same one used in
[Claim 141](../CLAIMS.md#141-e-finiteness-makes-every-universal-localization-finite-and-finitely-determined);
this argument does not impose or deduce a projective-dimension bound
for all the universal localizations in that claim.

## One finite exception for all dimension-one wide reductions

Write P(A) for the assertion that every wide subcategory of mod A is
functorially finite. If its brick-finiteness implication has a
counterexample, take the basic minimum-rank, then minimum-dimension
counterexample A from
[Claim 91](../CLAIMS.md#91-the-all-wide-approximation-property-passes-to-quotients-corners-and-wide-module-categories).
It is E-finite, and every proper wide subcategory is brick-finite.

Let Q be the collection of nonzero wide subcategories having either a
finite projective generator P with pd_A P<=1 or a finite injective
cogenerator I with id_A I<=1. The theorem above proves that Q is finite.
For each W in Q, the
[perpendicular reconstruction](2026-09-23-160520-wide-supercategories-are-determined-in-the-perpendicular.md)
and minimum-rank descent show that only finitely many wide categories
contain W.

Take all proper wide categories containing at least one member of Q.
There are finitely many, and each has finitely many bricks. Their brick
sets therefore have a finite union E. Every brick B outside E satisfies

    wide_A(W union {B})=mod A       for every W in Q.             (4)

The exceptional set is now independent of W. Equivalently, no proper
wide category containing such a B contains any nonzero member of Q.
In particular, every proper wide category containing B has intrinsic
projective generator of ambient projective dimension greater than one
and intrinsic injective cogenerator of ambient injective dimension
greater than one; infinite dimensions are allowed.

The regular category mod A itself belongs to Q, but its brick set is
not used in the finite union: that union is explicitly over proper
supercategories. A local algebra is brick-finite, so this minimum-rank
counterexample has at least two ordinary simple classes. Hence
Filt_A(B), which has one simple object, is proper.

This strengthens the earlier statement with a finite exceptional set
depending on a fixed W. It does not assert that all bricks belong to
one of the proper categories used to define E.

## Consequence for the two approximation modules

Here is a quantitative version of the remaining difficulty. It works for
any E-finite A and any faithful brick B whose generated torsion class and
generated torsion-free class are both functorially finite. Let M and N
be their indecomposable tau-rigid generator and tau-inverse-rigid
cogenerator. Use the data of
[Claim 138](../CLAIMS.md#138-two-sided-brick-approximations-recover-the-intrinsic-local-algebra):

    W=Filt_A(B),       Gamma=End_W(P),       ell=dim_k Gamma,
    0 -> K -> M -> P -> 0,
    0 -> I -> N -> C -> 0.

Here P and I are the intrinsic projective cover and injective hull of B.
Put b=dim_k B, m=dim_k M, and n=dim_k N. Since Gamma is local with
residue k, both its regular module and its dual have length ell. Thus

    dim P=dim I=ell b,       ell b<=min(m,n).                    (5)

Both M and N are faithful because M surjects onto B and B embeds into N.
Faithfulness and tau-rigidity give pd_A M<=1; dually id_A N<=1.
One can see the first assertion directly: faithfulness embeds every
finite projective into a finite sum of copies of M. Surjectivity of
Hom_A(f,M) for the minimal presentation f:P_1->P_0 then forces ker f=0.
Apply this to the dual module for the second assertion.

Let E_M=End_A(M), E_N=End_A(N). Their respective maps to End_W(P)
and End_W(I) are surjective, and each target has dimension ell. The
Euler gaps and (5) give

    ell/dim E_M <= 1/(c_A m b) <= 1/(c_A b^2),
    ell/dim E_N <= 1/(c_(A^op) n b) <= 1/(c_(A^op) b^2).          (6)

Thus, along bricks with b tending to infinity, the kernels of these
endomorphism-algebra actions have relative dimension tending to one.

More concretely, the first kernel is Hom_A(M,K), with its maps composed
with K->M. Hence

    dim E_M-ell = dim Hom_A(M,K) <= m dim K,

and therefore

    dim K/m >= c_A-1/(mb) >= c_A-1/b^2.                         (7)

Dually, the second kernel is Hom_A(C,N), giving

    dim C/n >= c_(A^op)-1/(nb) >= c_(A^op)-1/b^2.                (8)

In the minimum-rank all-wide counterexample, every brick has the two
finiteness properties, and all but finitely many bricks are faithful.
Outside one further finite exception, neither M nor N lies in W:
if M belonged to W, Claim 138 would identify it with P, so W would
belong to Q and contradict (4). The argument for N=I is dual.

The finite local algebra of W therefore detects only a vanishing
fraction of the endomorphisms of the large approximation modules.
Equations (7)--(8) locate a fixed positive fraction of their vector-space
dimensions in the kernel and cokernel outside that intrinsic
approximation. They do not construct infinitely many orthogonal bricks
in those modules.

## Scope and canonical consequences

- Claim 146 records the generator bound, categorical finiteness, and its
  E-infinite stable-family contrapositive.
- Claim 91 now uses one finite exceptional set simultaneously for all the
  dimension-one wide reductions.
- The authorized all-wide proof attempt is left with proper wide categories
  beyond both dimension-one conditions. The actual tau-rigid and
  tau-inverse-rigid approximation modules can still have dimension one on
  their respective homological sides; they need not be the intrinsic
  projective and injective objects of Filt(B).
- The finite-size criterion, the all-wide conjecture, and every other full
  campaign target remain open. No proof that the remaining categories are
  finite in number is supplied.

The proof uses the existing Euler-gap theorem and categorical reductions
at their recorded proved/agent level. Those inputs were not independently
reaudited, in accordance with standing research conventions. No computation, data output, or
manuscript edit is involved.
