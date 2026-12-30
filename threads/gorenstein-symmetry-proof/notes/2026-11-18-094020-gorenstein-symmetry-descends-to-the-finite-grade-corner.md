# Gorenstein asymmetry descends to the corner on finite-grade simples

Date: 2026-11-18T09:40:20+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over an arbitrary field with
n=id(_A A)<∞. Choose a complete set of orthogonal primitive idempotents.
For each idempotent e_i write S_i for the top of the left projective Ae_i.
Let e be the sum of the e_i for which S_i has finite grade, meaning
Ext^p_left-A(S_i,A)≠0 for some p≥0. Put B=eAe.

Then id(_B B)≤n. If id(A_A) is infinite, id(B_B) is infinite as well.
In particular, over each fixed field it suffices to prove Gorenstein
symmetry for the algebras with finite left regular injective dimension
in which every left simple has finite grade. A counterexample of least
dimension over that field has this property after basic reduction.

There is a second restriction. Let f be the sum of the e_i for which
S_i has both finite grade and infinite Gorenstein-projective dimension
as a left A-module. If A is asymmetric in the stated direction, the
right little finitistic dimension of fAf is infinite. In particular
there must be at least two such simple types. We do not deduce finite
left regular injective dimension of fAf.

## The finite side of the first corner

In a minimal left injective resolution of A, the summands are exactly
of the form D(e_i A) with e_i among the chosen support e, where D is
k-duality. Indeed applying Hom_left-A(S_i,−) gives zero differentials
and detects these summands. Dualizing gives a right projective resolution
of DA of length n entirely in add(eA). The functor X↦Xe on right
modules is exact and sends this resolution to one by right B-projectives
of (DA)e=D(eA). As a left B-module eA=B⊕eA(1−e). Thus DB is a
right B-summand of D(eA), proving pd(DB_B)=id(_B B)≤n.

## Preserving arbitrarily long minimal resolutions

Suppose id(A_A)=∞. By [claim 82](2026-11-18-091820-finite-grade-simples-and-infinite-delooping.md),
choose a finite-grade left simple S whose left injective envelope I
has infinite pd. Let X_q=Ω^q_left-A I and N_q=D X_q. Each X_q has
finite injective dimension d_q≥q. Finiteness follows from id I=0
and the bound n on injective dimensions of projectives. The lower
bound follows from Ext^q_left-A(I,X_q)≠0, represented by the
projective-cover sequence of Ω^(q−1)I after dimension shifting.
Hence pd(N_q)_A=d_q.

For each left simple U of infinite grade, all Ext^j_left-A(U,X_q)
vanish, including Hom. They vanish with target I since I has simple
socle S≇U, and with projective targets by the definition of U.
The short exact syzygy sequences prove the assertion for X_q by
induction. By finite duality Tor^A_j(N_q,U)=0 for every j. If
P_•→N_q is a minimal right projective resolution, the differentials
in P_•⊗_A U are zero. Thus an e_i A summand of a term can occur
only when e_i≤e. This detection uses e_i S_i≠0 and works with
arbitrary residue division algebras.

Consequently P_• e is a projective resolution of N_q e over B.
It is minimal: the restricted radical maps between its projectives
have entries in e(rad A)e=rad(eAe). Its last term is nonzero since
every nonzero module in add(eA) has nonzero restriction. It follows
that pd_B(N_q e)=d_q, so the right little finitistic dimension of B
is infinite. A finite right regular injective dimension bounds the
pd of every finite right module of finite pd: dualizing the last
nonzero term of a minimal projective resolution gives nonzero regular
Ext in that degree. Thus id(B_B)=∞.

If e≠1, B has fewer primitive idempotents and smaller k-dimension.
It is basic since the quotient by its radical is the corresponding
product of division rings. Reapply the construction if needed.
The decrease terminates at a counterexample all of whose left simples
occur in its own left regular injective resolution.

## Removing finite Gorenstein-projective dimension from the tail

Every left simple U of finite Gorenstein-projective dimension has a
Gorenstein-projective syzygy after finitely many steps. There is a
common bound h for those steps since the simple types are finite in
number (use h=0 if the set is empty). For any finite right module N
of finite pd and any finite left Gorenstein-projective G,
Tor^A_i(N,G)=0 for i>0. Indeed, take enough steps of the projective
coresolution of G inside a complete resolution and shift beyond pd N.
Hence Tor^A_j(N_q,U)=0 for every j>h. The preceding argument has
already excluded every infinite-grade U in every degree.

For d_q>h+1, all terms in degrees h+1 through d_q of the minimal
resolution of N_q belong to add(fA). Restrict the augmented resolution
of Ω^(h+1)N_q to f on the right. It stays exact and minimal over fAf,
with nonzero last term, by the same radical calculation. This gives

    pd_right-fAf ((Ω^(h+1)N_q)f) = d_q−h−1.

These dimensions are unbounded. If f=0 there could be no such terms.
If f is a single primitive idempotent, fAf is local and has little
finitistic dimension zero. Indeed the last differential of a nontrivial
finite minimal free resolution over an Artinian local algebra has
entries in the radical and cannot be injective, as is seen by testing
it on a nonzero element killed on the left by the radical. Both cases
are impossible.

## Canonical implications

Claim 84 records the corner which preserves asymmetry and the smaller
corner which necessarily has infinite right finitistic dimension. The
general case where all simples have finite grade remains open.
