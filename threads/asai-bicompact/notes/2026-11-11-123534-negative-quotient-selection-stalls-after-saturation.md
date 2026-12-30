# Negative quotient selection still stalls after saturation

Date: 2026-11-11T12:35:34+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

The [earlier obstruction](2026-11-11-121805-normalized-negative-quotients-can-have-no-extensions.md)
to normalized negative-quotient extension selection was removed by saturation
at ordinary simple quotients. The construction below shows that this preliminary
step does not repair the rule. More generally, any fixed cutoff on the dimension
of preliminary quotient witnesses can fail. This is an auxiliary obstruction,
not a counterexample to a campaign conjecture.

## Result

For every field k and integers r,l>=2 there is an acyclic algebra A of global dimension two and an injective
brick M, such that

    dim A=l(l+1)/2+rl+4,       dim M=rl+2.

The following assertions hold:

1. T(M) is functorially finite. M is already saturated at the ordinary simple
   quotients in T(M), with disjoint projective supports in its minimal
   presentation.
2. M is its only negative-presentation-weight quotient. It is therefore its
   unique minimum-normalized-weight quotient. Nevertheless Ext^1(M,M)=0.
3. Every quotient of M of dimension less than l has zero Ext^1 from M.
   The unique minimum-dimensional brick quotient with nonzero Ext is a
   length-l module L_l with positive weight g_M(L_l)=r-1.
4. The universal extension 0 -> L_l -> E -> M -> 0 is a tau-rigid generator
   of T(M).

For r=l=2, the algebra has dimension eleven and M has dimension six.
For any prescribed dimension cutoff b, take l>b. This does not refute a
cutoff allowed to depend on A or M.

## 1. Algebra and injective module

Use right modules and paths multiplied in traversal order. The vertices are
0, v_1,...,v_l, z. Take the arrows

    v_1 -> v_2 -> ... -> v_l --b_1,...,b_r--> z,
    0 --c--> v_l,                  0 --a--> z,

and impose c b_i=0 for 1<=i<=r. These are all the relations.

The path algebra on the v-chain contributes l(l+1)/2 basis elements. The
r paths from each v_i to z contribute rl more. The two remaining idempotents
and the arrows a,c contribute four. This proves the dimension formula.
Every simple at a v_i has projective dimension at most one, as does S_z.
The radical of P_0 is S_(v_l) direct-sum S_z, and S_(v_l) has projective
dimension one. Thus gl.dim A=2.

Let M=I_z. Its spaces at 0,z are k; each v_i-space is k^r. The chain maps
are identities, a is the identity, c is zero, and b_i is coordinate
projection i. The path description of D(Ae_z) identifies it with I_z.
The projections, chain identities and a force every endomorphism to be
scalar. Therefore End(M)=k and Ext^1(M,M)=0.

Its socle S_z is essential: a nonzero vector anywhere maps nontrivially
to z along some path. Consequently every proper quotient is a quotient of

    M/S_z = S_0 direct-sum L_l^r,                     (1)

where L_t, 1<=t<=l, has one-dimensional spaces at v_1,...,v_t, identity
maps between them, and zero elsewhere. A quotient of L_l^r is a chain of
surjections; a basis adapted to its successive kernels decomposes it as a
direct sum of modules L_t. Thus every proper quotient of M is a direct sum
of S_0 and the L_t. The complete brick-quotient list is

    M, S_0, L_1,...,L_l.                              (2)

## 2. Presentation and normalized selection

The projective cover of M is P_0 direct-sum P_(v_1)^r. Its kernel is

    Omega M = S_(v_l) direct-sum S_z^(r^2).           (3)

Indeed all chain-vertex maps are isomorphisms except at v_l, where the
extra c-vector is killed. This vector is annihilated by every b_i. At z,
the cover has dimension 1+r^2 and maps onto k, leaving r^2 simple summands.
Hence

    g_M=[P_0]+r[P_(v_1)]-[P_(v_l)]-r^2[P_z].          (4)

As l>=2, the two presentation terms have disjoint projective supports.
The only ordinary simple quotients are S_0,L_1; (3) gives zero Ext from M
to both. The ordinary-simple saturation formula therefore leaves M unchanged.

The weight values on (2) are

    g_M(M)=1-r<0,       g_M(S_0)=1,
    g_M(L_t)=r for t<l,       g_M(L_l)=r-1>0.         (5)

All proper nonzero quotients have positive weight, so the unique minimizing
quotient is M, with normalized value (1-r)/(rl+2). The weight obtained by
subtracting this value times [A] makes M stable and is nonnegative on T(M).
In particular neither supporting stability nor ordinary-simple saturation
supplies a nonzero ordinary extension for the selected negative quotient.

## 3. The actual extension witness

For t<l, (3) gives Hom(Omega M,L_t)=0, so Ext^1(M,L_t)=0; likewise
Ext^1(M,S_0)=0. For L_l, Hom(Omega M,L_l)=k, arising from the S_(v_l)
summand. The restriction map from Hom(P_0 direct-sum P_(v_1)^r,L_l) is
zero: a map from P_0 is zero, and the remaining projective summands do
not contain the c-vector. Therefore

    Ext^1(M,L_l)=k.                                   (6)

Together with (1)--(2) and injectivity of M, this proves the minimum-witness
assertion, including vanishing for every quotient of dimension less than l.

Define E with spaces k at 0,z and k^(r+1) along the chain. Use bases
u_1,...,u_r,w at each chain vertex, and let the chain maps be identities.
Set

    a(1)=1,       c(1)=w,
    b_i(u_j)=delta_ij,       b_i(w)=0.

The w-vectors form a submodule L_l with quotient M. This extension is
nonsplit, since c is nonzero on any possible section of the vertex-0
space, while c is zero in M. By (6) it is the universal extension.

A projective cover gives the exact resolution

    0 -> P_(v_l) direct-sum P_z^(r^2)
      -> P_0 direct-sum P_(v_1)^(r+1) -> E -> 0.       (7)

At v_l the kernel generator is the difference of c and the chain path
from the extra P_(v_1) generator. Its r outgoing images are independent,
so it generates P_(v_l). The remaining kernel at z is S_z^(r^2).

Resolution (7) gives Ext^1(E,S_0)=0 and Ext^1(E,L_t)=0 for t<l. For t=l,
the extra P_(v_1) summand maps nontrivially on the displayed kernel
generator, so restriction onto Hom(P_(v_l),L_l)=k is surjective. Thus
Ext^1(E,L_l)=0 as well. Finally Ext^1(E,M)=0 by injectivity of M.

Every quotient of M is covered by (1)--(2). Vanishing therefore extends
through finite sums and extensions to all of T(M). Since E is an extension
of M by a quotient of M and maps onto M, one has T(E)=T(M). In particular
Ext^1(E,Fac E)=0, so E is tau-rigid and

    T(M)=Fac E.

This proves functorial finiteness and bicompactness over every field. The
replacement satisfies g_E(M)=1; the successful operation uses the positive-
weight quotient L_l, not the negative-weight quotient M.

## 4. The full supporting-stable set is explicit

Over an algebraically closed field, every member of the simultaneous
supporting-stable set S(T(M)) is a brick quotient of M by the
[finite-set theorem](2026-11-11-115852-finite-supporting-stable-quotients.md).
In this example every module in (2) occurs, so |S(T(M))|=l+2.

M occurs by (5), and the ordinary simples S_0,L_1 are stable at weight zero.
For t>=2 take weight 1 at 0 and v_1, weight -1 at v_t, and zero elsewhere.
All the quotients in (2) have nonnegative value. Every proper nonzero
quotient of L_t is some L_s with s<t and has value 1, whereas L_t has
value zero. Hence this weight supports T(M) and makes L_t stable.

Thus the full finite set contains the actual Ext witness, but its negative-
weight subset contains none. The example leaves open an extension method
using the entire supporting-stable set and a suitable progress invariant.

## Canonical implications

The ordinary-simple normalization remains valid and bounded. Replace any
remaining expectation that it repairs normalized negative-quotient selection
by this stronger obstruction in ACTIVE.md. It already applies to a brick
generator of an ff class over an acyclic algebra of global dimension two.
No new claim-catalog entry is needed. The campaign target remains open.

This is a symbolic all-field proof. No computation or data artifact is used.
