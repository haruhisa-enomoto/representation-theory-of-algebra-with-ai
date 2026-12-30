# A global corner bound for finite-type faithful-brick quotients

Date: 2026-10-04T16:56:28+09:00
Agent: /root/brick_nogap_structure (constructing proof); Codex /root (integration)
Status: proved/agent; not independently audited or owner-checked.
Field: algebraically closed, arbitrary characteristic.
No novelty claim is made.

**Theorem.** Let A be a basic standard representation-finite algebra. If
Z(A)=k, then

  dim e_iAe_i <= 3,       dim e_jAe_i <= 3

for every pair of primitive vertices i,j.

In particular these inequalities hold for any basic representation-finite
algebra admitting a faithful brick, and for the quotient by the annihilator
of any brick over a representation-finite algebra.

The standardness hypothesis is used explicitly to synchronize local socle
generators. The assertion for faithful bricks uses the published theorem
that a distributive mild algebra with a faithful indecomposable is standard
(Bongartz, arXiv:1301.4088v2, local TeX lines 329--332), together with the
faithful-brick implication Z(A)=k. Representation-finite algebras are
distributive, as documented in [the simple-top theorem](2026-10-04-163515-simple-top-bricks-have-no-dimension-gaps.md).

## A consequence of the full two-point table

Let C be a basic connected representation-finite two-point algebra. If
one off-diagonal space has dimension at least four, then C is a quotient
of a cyclic Nakayama algebra with two vertices and one arrow in each
direction.

Indeed, in the Bongartz--Gabriel classification, every algebra in cases
(2)--(14 bis) has both FULL off-diagonal spaces of dimension at most
three. This assertion concerns the full spaces, before killing one
cross direction. The bounds follow from the following spanning sets,
using the source notation and composition convention:

| Case | sigma direction | delta direction, when present |
| --- | --- | --- |
| (2) | sigma, sigma rho | -- |
| (3) | sigma | -- |
| (4) | sigma, sigma rho | -- |
| (5) | sigma, sigma rho, sigma rho^2 | -- |
| (6) | sigma, sigma rho | -- |
| (7) | sigma, sigma rho, sigma rho^2 | -- |
| (8) | sigma, sigma rho, sigma rho^2 | delta, rho delta, rho^2 delta |
| (9) | sigma, sigma rho | delta, rho delta |
| (10)_n | sigma | delta |
| (11) | sigma, sigma rho | delta |
| (12) | sigma, sigma rho | delta |
| (13) | sigma, sigma rho, sigma rho^2 | delta |
| (14), (14 bis) | sigma, sigma rho | delta, rho delta |

For (8), a path containing both cross arrows either contains delta sigma,
sigma delta, or sigma rho delta, all zero, or the length-four cycle
sigma rho^2 delta. Multiplying that last cycle by another cross arrow
produces delta sigma=0. Thus it adds no off-diagonal path. The same
argument with rho^2=0 gives the bounds in (9).

In (13), rho delta=0 and delta sigma=rho^2 imply rho^3=0; the listed
spanning sets follow. In (14), sigma delta=0 and delta sigma=rho^2 imply
sigma rho^2=0=rho^2 delta. In (14 bis), the relations are

  rho^4=0,  delta sigma=rho^2,  sigma delta=sigma rho delta.

They imply sigma rho^2=sigma rho^3 and rho^2 delta=rho^3 delta.
Multiplying again by rho gives sigma rho^3=0=rho^3 delta, so the same
two-element spanning sets apply. This works in characteristic two.
The other rows follow immediately from the relations already transcribed
in [the simple-top theorem](2026-10-04-163515-simple-top-bricks-have-no-dimension-gaps.md) and [the minimal-gap reduction](2026-10-04-165628-two-simple-bricks-and-minimal-gap-quotients.md).

Quotients and opposite algebras cannot increase these dimensions. Thus
only Case (1), the cyclic Nakayama case, can yield dimension at least four.
The source is Bongartz--Gabriel, "Covering spaces in representation-theory",
Invent. Math. 65 (1982), 331--378, printed pp.368--373. The exact original
and visual-check derivatives are recorded in [the simple-top theorem](2026-10-04-163515-simple-top-bricks-have-no-dimension-gaps.md).

## Maximal corner socles give a central element

Write A=kP for its ray-category P. This gives a basis of morphism rays,
and each product of basis rays is another basis ray or zero, with
coefficient one. For each vertex i, let n_i=dim e_iAe_i. Distributivity
gives

  e_iAe_i ~= k[t_i]/(t_i^(n_i)),

where t_i is the unique first nonidentity ray in its endomorphism monoid.
Suppose n=max_i n_i>=4. For n_i=n put u_i=t_i^(n-1), and for n_i<n
put u_i=0. We will show that

  z = sum_i u_i

is central. It is visibly nonzero and square zero.

Fix distinct i,j and let B=e_jAe_i. We must prove u_j b=b u_i for every b in B.
If both actions vanish, this is immediate. Suppose, for example, that
B u_i!=0. Then n_i=n and the nilpotent right action of t_i on B has
nilpotency index at least n. Therefore dim B>=n>=4.

The full corner C=(e_i+e_j)A(e_i+e_j) is representation-finite, by the
induction/restriction argument in [the simple-top theorem](2026-10-04-163515-simple-top-bricks-have-no-dimension-gaps.md). The two-point
consequence above says C is cyclic Nakayama. Choose its two arrows
alpha:i->j and beta:j->i. In its ray-category,

  t_i=beta alpha,       t_j=alpha beta.

These are equalities of rays: the two length-two cycles are the first
nonidentity endomorphism rays in the respective corners. Passing through
the ray-category removes scalar or unit choices of arrow representatives.
The full subcategory of P on i,j is the ray-category of C, since the
vertex corner rings and the off-diagonal bimodules are unchanged.

Every nonzero off-diagonal ray in the alpha direction has the form

  alpha (beta alpha)^r = (alpha beta)^r alpha.

The assumption B t_i^(n-1)!=0 forces the path
alpha (beta alpha)^(n-1) to survive. Its subpath
(alpha beta)^(n-1) therefore survives, so n_j>=n. Maximality gives
n_j=n. The associative path identities now give, for every such ray,

  t_j^(n-1) b = b t_i^(n-1).

The same equality holds for the reverse off-diagonal rays, and zero
paths remain zero after the Nakayama quotient. It is an equality in
kP with coefficient one, not merely equality up to a scalar.

If instead u_j B!=0, the identical argument with i and j reversed
applies. Thus the equality holds on every off-diagonal space. On a
diagonal corner it holds because that corner is commutative. Consequently
z is a nonzero central square-zero element, contradicting Z(A)=k.
This proves n_i<=3 for every i.

Finally, by distributivity each B=e_jAe_i is cyclic as a left e_jAe_j
module or as a right e_iAe_i module. In either case

  dim B <= max{dim e_iAe_i, dim e_jAe_j} <= 3.

This proves the theorem.

## Relevance and remaining obstruction

The hypothetical quotient-minimal gap algebra in [the minimal-gap reduction](2026-10-04-165628-two-simple-bricks-and-minimal-gap-quotients.md)
is standard and has center k. It therefore has every corner and every
off-diagonal bimodule of dimension at most three. Equivalently, every
entry of its Cartan matrix is at most three, and if it has r simples then
dim A<=3r^2.

This bounds the algebra's local morphism spaces, not the vertex dimensions
or top/socle multiplicities of a brick. In particular, a brick can still
involve several Jordan blocks at one vertex. The simple-top proof used a
cyclic vertex module and a commutative stabilizer ring; neither follows
for a general brick from this theorem. Thus the global no-gap question
and the generic simple-cut obstruction remain open.

## Canonical implications

The bound on all Cartan entries applies to every faithful-brick quotient,
without limiting the number of simple modules. It is a structural restriction
on the unresolved no-gap case, not a proof that a smaller brick exists.
