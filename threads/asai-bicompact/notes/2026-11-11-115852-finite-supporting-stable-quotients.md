# Finitely many stable quotients occur at supporting weights

Date: 2026-11-11T11:58:52+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be a finite-dimensional algebra over an algebraically closed field k,
and use finite-dimensional right modules. Fix a nonzero module M_0 of dimension
m, and put T=T(M_0). A supporting weight means a real weight theta which is
nonnegative on every module in T. Stability uses theta(B)=0 and theta(L)<0
for every proper nonzero submodule L of B. Let S(T) consist of the isomorphism
classes of modules B in T stable for at least one supporting weight.

## The finite set

Every B in S(T) is a relative T-simple, is a quotient of M_0, and has dimension
at most m. If q is the number of distinct nonzero composition vectors of
quotients of M_0, then

    |S(T)| <= m*2^q <= m*2^(2^m-1).                 (1)

Thus this single finite set works for all supporting weights simultaneously.
No cocompactness assumption is needed for (1). If T is bicompact, every member
of S(T) has an open orbit in its reduced representation variety. Openness here
does not assert Ext^1-rigidity.

For any other torsion generator M of T, write g_M for its minimal projective
presentation weight and set

    c_M=min {g_M(Q)/dim Q : 0 != Q is a quotient of M}.

The minimum exists because only finitely many composition vectors occur.
A quotient Q of minimum dimension among those attaining c_M belongs to S(T).
Consequently all quotients selected by this normalized-weight rule, through
any sequence of changing torsion generators, belong to the same finite set
bounded in (1).

For a bicompact pair which is not functorially finite, the
[presentation-weight theorem](2026-11-11-112939-presentation-weights-and-ordered-controller-classes.md)
further gives c_M<0 for every torsion generator M. Neither finiteness of S(T)
nor this negative sign proves that universal extensions through the selected
modules terminate.

## 1. Stable modules on one supporting wall

Fix a supporting weight theta. If B is theta-stable in T, then every nonzero
map from a T-module to B is surjective: its image has nonnegative weight as
a quotient of a T-module, while stability gives negative weight to every
proper nonzero submodule. This also shows that B is relative T-simple.

Since B belongs to T(M_0), Hom(M_0,B) is nonzero. Otherwise the torsion class
{}^perp B would contain M_0 and hence B, a contradiction. Any nonzero map
M_0 -> B is therefore surjective.

Put M_theta=M_0/t_(T_theta)(M_0). All quotients of M_0 have nonnegative weight,
so M_0 belongs to bar T_theta and M_theta is theta-semistable. Every map from
M_0 to B kills t_(T_theta)(M_0). Thus B is a simple quotient of M_theta in
the length category W_theta. This gives at most dim M_theta<=m distinct
stable modules in T for the chosen weight. The argument is the compact side
of the recorded [one-sided wall theorem](../../brick-semibrick-bicompact/notes/2026-08-13-093205-one-sided-wall-control.md).

The relevant objects are **simple quotients**, not all composition factors.
The phrase identifying them with all simple factors in part (3) of that older
note is too strong. For A the path algebra 0->1, T=Fac P_0 and theta=0,
M_theta=P_0 has composition factor S_1 outside T. This wording correction
does not affect its finiteness conclusion or its wall-generator formula;
the proof above uses only simple quotients. The current Claim 10 does not
contain the erroneous composition-factor assertion.

## 2. Only finitely many wall patterns matter

Let V be the set of nonzero composition vectors of quotients of M_0.
For a supporting theta define

    Z(theta)={v in V : theta(v)=0}.

There are at most 2^q possible sets Z(theta). Two supporting weights with
the same set yield exactly the same stable modules in T. Indeed every such
stable module B is a quotient of M_0. Stability can equivalently be written

    theta(B)=0,
    theta(Q)>0 for every proper nonzero quotient Q of B.

All vectors in these conditions belong to V, and theta is nonnegative on V.
The conditions therefore depend only on Z(theta). Choose one representative
weight for each occurring zero set and apply the bound m from Section 1.
This proves the first inequality in (1).

If the composition multiplicities of M_0 are m_1,...,m_n, then
q<=product_i(m_i+1)-1. Since sum m_i<=dim M_0=m and t+1<=2^t for every
nonnegative integer t, q<=2^m-1. This proves the displayed uniform bound
without requiring that A be basic.

## 3. Openness under bicompactness

Suppose T={}^perp N for a finite N. In a fixed representation variety the
condition X in T is open, being Hom_A(X,N)=0. Theta-stability is also open.
Their intersection consists of finitely many orbits by Section 1, all brick
orbits. Over k, every brick has endomorphism algebra k; in one dimension
vector these orbits therefore have the same dimension. A proper orbit in
an orbit closure has smaller dimension. Hence each of these finitely many
orbits is closed in their intersection. Its complement is a finite union
of closed orbits, so it is open there, and thus open in the representation
variety. This proves the asserted open-orbit property for every B in S(T).

## 4. Normalized negative quotients

For a torsion generator M let c=c_M and theta=g_M-c[A], where [A] evaluates
as ordinary k-dimension. Every quotient of M has nonnegative theta-value.
A quotient of a finite sum of copies of M has a filtration by quotients of
single copies of M; extensions preserve the inequality. Thus theta is
nonnegative on T(M)=T.

Choose a quotient Q attaining c with smallest dimension. Every proper
nonzero quotient Q' of Q is again a quotient of M and has larger normalized
weight, by minimality of dim Q. Hence theta(Q)=0 and theta(Q')>0: Q is
stable and belongs to S(T).

If the pair is bicompact and c>=0, then g_M is nonnegative on all quotients
of M and hence on T. On F=M^perp it is always nonpositive: applying Hom(-,Y)
to a minimal projective presentation of M gives an injection
Hom(P_0,Y)->Hom(P_1,Y) for Y in F. Thus g_M weakly separates the pair, and
the presentation-weight theorem makes it functorially finite. This proves
the final negative-sign assertion by contraposition.

## What remains

The [divergent three-arrow Kronecker iteration](2026-11-11-114752-negative-weight-universal-extensions-can-diverge.md)
chooses quotients of minimum dimension among those of negative weight. Its
chosen regular brick has no open orbit, so it cannot be chosen by the
normalized-weight rule in that bicompact pair. This removes that particular
obstruction from the normalized rule.

There is still no proof that universal extensions through the finite set S(T)
improve the presentation weights or terminate. Moreover negative presentation
weight alone does not identify an Ext^1 class for a chosen quotient: the
presentation cokernel in Hom and the ordinary Ext^1 group can differ in
higher projective dimension. A valid next step must justify its extension
operation and its progress measure.

The supporting weight only controls the torsion side of W_theta; cocompactness
of the other side is not established by this argument. General Asai and the
network campaign remain open.

## Canonical implications

Strengthen the finite-stable-wall part of Claim 10 to the simultaneous finite
set S(T), with the bound (1) and the open-orbit conclusion under bicompactness.
Keep the normalized-weight iteration as an unresolved route in ACTIVE.md. This
is one refinement of an existing claim, not an additional catalog entry.
