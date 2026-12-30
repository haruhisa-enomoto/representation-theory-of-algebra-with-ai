# Crossed-coefficient rigidity for all pairings

Date: 2026-10-10T20:28:51+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked; no novelty claim
Scope: finite-dimensional algebras over any field; right modules unless a side is shown

This closes the entire projective-left, faithful-right crossed-coefficient
recipe, including arbitrary nonzero pairings. It is not a GSC resolution.
The [ordinary realization and perfect-kernel criterion](2026-10-10-170040-crossed-two-term-coefficients-and-an-ordinary-finite-side-recipe.md)
remain correct, but their proposed asymmetric input does not exist.

## 1. The theorem and the exact kernel

Let S be symmetric, let the finite bimodule _S M_S be projective on the
left and faithful on the right, and let h:M->S be a bimodule map with

    m h(n)=h(m)n.

Use the corresponding ordinary algebra C=[[S,S],[M,S]], with regular
forward bridge and both context pairings supplied by h. Let

    A^0=S,   A^(-1)=M,   d=h,   M M=0,
    K=ker(DM tensor_S M -> DS),
    delta(lambda tensor m)(a)=lambda(ma).

The cited realization proves that delta is onto, K h(M)=0, and

    id(_C C)<infinity  <=>  K belongs to perf A.       (1)

K is concentrated in degree zero and the negative part of A acts by zero.
If M_S is nonprojective, the same realization gives id(C_C)=infinity.

**Theorem.** Under these hypotheses the following are equivalent:

1. id(_C C)<infinity;
2. C is self-injective;
3. M is an invertible S-bimodule, that is, tensoring with M is a Morita
   self-equivalence of S.

In particular, if M_S is nonprojective, BOTH regular injective dimensions
of C are infinite, for every compatible h. There is no perfect-kernel
input to the proposed counterexample recipe.

We prove the theorem through the actual K in (1), not through Cartan
classes, a replacement kernel, or finite resolution nontermination.

## 2. Reduction to a basic symmetric algebra

Choose a full basic idempotent e of S. Put S'=eSe, M'=eMe, and restrict h.
The algebra C(S',M',h') is the full corner of C at diag(e,e), hence Morita
equivalent to C. Symmetry, left projectivity, and invertibility transport
under this simultaneous Morita equivalence of bimodule categories.

Right faithfulness also transports. If a in eSe annihilates eMe, then
(eM)a=(eMe)a=0; fullness on the left gives Ma=0 and therefore a=0.
Thus it suffices to treat basic S. No splitting-field assumption is needed.
Write its primitive idempotents as e_1,...,e_r and

    _S M = direct_sum_i (S e_i)^(m_i),
    Q=DM = direct_sum_i (e_i S)^(m_i).                (2)

Symmetry identifies the left and right projective multiplicities this way.
The regular module of a basic algebra has one copy of each indecomposable
projective. A finite faithful right module over basic self-injective S
contains S_S as a direct summand: embed S in a finite sum of copies of the
faithful module, split using injectivity, and use Krull--Schmidt to obtain
all the distinct projective types already in the module itself.

## 3. The image of a nonzero differential is rigid

Put I=h(M). The crossed identity and right faithfulness imply

    ker h = ann_M(I) = {m : I m=0}.                  (3)

Indeed h(m)=0 implies h(n)m=n h(m)=0 for every n. Conversely I m=0
implies n h(m)=h(n)m=0 for every n, and faithfulness gives h(m)=0.

For an ideal of a symmetric algebra its left and right annihilators agree;
write J=ann_S(I). Symmetric duality and (3) identify, as right S-modules,

    Q I = D(M/ann_M(I)) = DI = S/J.                  (4)

Here the first equality is the annihilator-duality identification inside
Q=DM. For the last one, the kernel of DS->DI is the trace-orthogonal
complement of I, which is J. Symmetric double annihilation gives
ann_S(J)=I as well.

Set

    T={i : e_i I != 0},       U={1,...,r} minus T.

Because J is the two-sided annihilator, e_i I=0 iff I e_i=0 iff e_i is
in J. Thus S/J is basic with precisely the vertices in T.

Every nonzero right ideal e_i I has the simple essential socle of e_i S.
It is consequently indecomposable, and these ideals are pairwise
nonisomorphic as i varies, since S is symmetric. Equation (4) becomes

    S/J = direct_sum_(i in T) (e_i I)^(m_i).

The basic regular module S/J has |T| pairwise nonisomorphic indecomposable
summands, each once. Krull--Schmidt therefore forces

    m_i=1 for EVERY i in T.                          (5)

It also gives I isomorphic to S/J as a right module. Since
I=D(_S(S/J)) as a right module, S/J is Frobenius. In particular the LEFT
top of I contains precisely the types in T, each once. Consequently
h is a projective cover on the left summands indexed by T; its remaining
left projective summands map to zero.

These statements are valid for non-split basic algebras too. The distinct
socles, not their vector-space dimensions, distinguish the summands.
If I=0, take T empty and U all vertices; the cover assertions are unused.

One useful immediate boundary is that left-free M of rank greater than
one cannot have a nonzero h. More importantly, (5) locates every repeated
left projective type outside the support of the differential.

## 4. Repeated left types force actual summands of K

Since delta is onto and DS is projective on the right, (2) gives an
isomorphism of actual right S-modules

    K direct_sum S = direct_sum_i (e_i M)^(m_i).     (6)

Let F={i:m_i>=2}. For every i in F, the module e_i M is a direct summand
of K. This does NOT require M to be a left generator.

To see it, let an indecomposable X occur a times in e_i M. Its multiplicity
on the right of (6) is at least m_i a. Passing to K removes one copy if X
is projective and removes none otherwise, because S is basic. For a>=1
and m_i>=2 the remaining multiplicity is at least a. Apply Krull--Schmidt
simultaneously to the finitely many types in e_i M.

By (5), F is contained in U. The crossed identity also gives MI=IM, so for
i in U,

    (e_i M) I=e_i I M=0,       (e_i S) I=0.           (7)

Thus all these summands are legitimate A-modules with zero negative
action. Their S-module splittings are dg splittings, not illicit
inflations through a nonzero pairing.

For i in U the differential of e_i A is zero, and there is the triangle

    (e_i M)[1] -> e_i A -> P_i -> (e_i M)[2],
    P_i=e_i S.                                      (8)

It follows that P_i is perfect iff e_i M is perfect. In particular, if
K were perfect, P_i would be perfect for every i in F.

## 5. A finite graph forces an infinite dg Ext recurrence

Let X_i be the left-socle component of M of simple type i. It consists
of m_i copies of that left simple and is stable under the right action.
For j in U put

    Z_j=M (soc S)e_j.

Right faithfulness makes Z_j nonzero. It is a left S-submodule and, on
the right, is semisimple of type j.

For i in T and j in U one has X_i e_j=0. Here is an argument avoiding
any splitting-field assumption. The left-projective summand M e_j maps
to zero under h, since I e_j=0. It cannot contain a left S e_i summand
with i in T, because h is a projective cover on those types. Symmetry
identifies the socle type of S e_i with i, giving the assertion.

Define a directed graph on U by putting an edge i->j exactly when

    X_i intersect Z_j != 0.                          (9)

Every vertex j has an incoming edge: the nonzero left module Z_j has a
nonzero left socle, and the preceding paragraph excludes types in T.
If m_i<=1, vertex i has at most one outgoing edge. For m_i=0 this is
immediate. For m_i=1, X_i is a simple LEFT module, so its commuting
right action maps S^op into a division ring. Only one right primitive
idempotent can act nontrivially. This proves the assertion over arbitrary
fields, even when that right simple has multiplicity greater than one.

Every edge i->j also says that P_j is a right S-direct summand of e_i M.
Indeed a nonzero vector in (9) gives nonzero multiplication by the
socle of e_j S on e_i M. A map e_j S->e_i M nonzero on that simple
essential socle is injective and splits, since e_j S is injective.

Assume F is nonempty and K is perfect. By (8), perfection of P_i
propagates along edges. Let R be the vertices reachable from F.
No edge goes from R to U minus R. Each vertex outside R needs an incoming
edge from outside R, whereas each such vertex has outdegree at most one.
Counting these finitely many rows and columns forces every outside
outgoing edge to stay outside. Therefore every vertex of R has an
incoming edge from R, and R contains a directed cycle.

All P_i on that cycle would be perfect. This is impossible. For any
simple module L over S/I in degree zero, (8) gives, for n>=0,

    Hom_D(A)(P_i,L[n+2])
        = Hom_D(A)(e_i M,L[n]).                      (10)

The equality follows because Hom_D(A)(e_i A,L[t]) vanishes for t>0.
An edge i->j makes the right side contain Hom_D(A)(P_j,L[n]) as a
direct summand. Going around a cycle of length l starting at i, and
choosing L to be the simple top of P_i, proves

    Hom_D(A)(P_i,L[2 l a]) != 0  for every a>=0.      (11)

This contradicts perfection of P_i. Thus K perfect forces F empty.
Notice that (11) is an all-degree proof, not a bounded computation or a
claim that a nonzero differential necessarily leaves a literal exterior
subalgebra retract.

## 6. Completion of the rigidity theorem

With F empty, all m_i<=1. Hence dim M<=dim S. Right faithfulness gives
S_S as a direct summand of M_S, so equality is forced. Thus every m_i=1,
M is regular on both sides, and its faithful right action on _S S is an
automorphism. In the basic case

    M = _S S_sigma

for an automorphism sigma. This proves that finite id(_C C) forces M
invertible.

Conversely, reduce an invertible M to this form over basic S. If tau is
a symmetrizing functional of S, identify M with S on the left and put

    lambda([[a,b],[m,d]])=tau(b)+tau(m).

For two matrices x,y the value lambda(xy) is

    tau(a b' + b d' + m sigma(a') + d m').

This pairs each of the four vector-space components nondegenerately
with one component of the other matrix, since sigma is invertible and
tau is nondegenerate. It is a Frobenius functional, independently of h.
So C is self-injective. Morita transport proves the general statement.

## 7. Consequence for the Wakamatsu-source bridge

Use S, G=S direct_sum N, Gamma=End_S(G), and V as in
[the support-descent note](2026-10-10-165910-regular-support-descent-and-zero-pairing-bridge-obstruction.md),
with N nonprojective and self-orthogonal. Suppose _S V is projective and
V_Gamma faithful. That note proves, for arbitrary compatible pairings,
that a finite left regular side of

    R=[[Gamma,G],[V,S]]

would descend to a GSC counterexample

    C=[[S,S],[Vp,S]].

Here _S(Vp) is projective and (Vp)_S faithful. The theorem instead forces
this C to be self-injective. This contradiction proves that EVERY such
R has two infinite regular dimensions, including nonzero, non-product,
and arbitrarily coupled pairings. The opposite infinity is already the
actual-coinduction obstruction from the original bridge note.

The faithful-right hypothesis is retained. Nonprojective-left V, changed
forward generators, and nonsymmetric base corners are not covered by this
consequence. The theorem closes a construction family, not ordinary GSC.

## Canonical implications

Strengthen claim84 to all-pairing finite-left/self-injective rigidity,
retaining the exact kernel criterion as its ordinary realization. Strengthen
claim80 from all zero pairings to all compatible pairings under its
projective-left, faithful-right hypotheses. Keep claim83 as the general
proper-corner descent theorem. Remove the perfect-kernel input in this
family from the live construction map: it is now impossible, not merely
unconstructed. The next bridge direction must leave at least one of these
hypotheses. No independent audit or QPA computation was performed, and no
data/ file was produced.
