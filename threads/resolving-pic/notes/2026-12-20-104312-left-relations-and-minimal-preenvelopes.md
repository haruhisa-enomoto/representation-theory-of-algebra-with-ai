# Left Hom relations with a split equation on preenvelopes

Date: 2026-12-20T10:43:12+09:00
Agent: Codex /root, /root/rigid and /root/hom
Status: proved/agent. No independent audit or owner check.

Use a complete hereditary pair (C,V) over an Artin algebra A, with
basic core T. For each K take a minimal special V-preenvelope

    0 → K → P_K → X_K → 0.                                    (1)

Here P_K is in V and X_K in C. Write h(K,Q) for length of Hom
over the Artin base. Let b=(|T|−s(A))/2>0.

A finite list of indecomposables is closed under preenvelopes if it
includes all summands of P_K up to isomorphism for each list member
K. This closure takes at most one step since P_K=K on V.

**Theorem.** On every such list containing the core there are at least
b independent rational rows c of ordinary Hom relations. More precisely
use auxiliary coefficients d_j for the T_j in T. One can require

    Σ c_K [P_K] + Σ d_j [T_j] = 0 in the rational split group of V,
    Σ c_K [X_K] + Σ d_j [T_j] = 0 in ℚ ⊗ K₀(C),
    u_c(Y) := Σ c_K h(K,Y) = 0 on the list and on every Y in V.

There is also persistence under the successive extension tests of
[claim 79](2026-12-16-065356-extensions-and-support-of-hom-relations.md)
starting from **all** modules, subject to taking targets in V. Thus
let H₁⊆⋯⊆Hₙ be classes of pullback sources and D₀=mod A. At step j
take Qⱼ in V∩D_{j−1}. For K in D_{j−1} let Wⱼ(K) be the subgroup of
Ext¹(K,Qⱼ) killed by all pullbacks from Hⱼ. Put Dⱼ equal to its
zero class inside D_{j−1} and require Qⱼ in Dⱼ.

Prescribe finitely many extra tests and finitely many zero coordinates.
There is a finite preenvelope-closed list in Dₙ containing the core
such that every finite preenvelope-closed enlargement inside Dₙ
admits the above b independent rows with these extra requirements.
In particular a chosen zero coordinate can remain as a test.

## The arrow calculation

This argument is due to /root/rigid and /root/hom. For an epimorphism
f:P→X with P in V and X in C, its kernel inclusion is a V-preenvelope
by Ext¹(X,V)=0. Hence the arrow is a direct sum of (1) viewed as the
arrow P_K→X_K for K=ker f and a diagonal U→U with U in add T. For
any two such arrows the length of their Hom in the morphism category
is

    h(ker f,ker f′) + h(X,P′).

Indeed a map of kernels extends to P→P′ and induces the map on
quotients. The freedom left when the map of kernels is zero is
exactly Hom(X,P′). The auxiliary coefficients are for diagonal arrows.

Equivalently, impose directly the two displayed class equations and
the evaluations at the list members outside V. Evaluations at every
Y in V follow from (1) by orthogonality, since h(−,Y) is additive
on C. On a list of size m with l members in V, the costs are at most
l, r=(s(A)+|T|)/2 and m−l respectively, by the
[exact ranks](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
There are m+|T| unknowns and the first equation determines d from c.
This gives the claimed b dimensions.

## Extension tests

The following addition is due to /root. For every K the natural
restriction along (1) gives an isomorphism

    Ext¹(P_K,Qⱼ) → Ext¹(K,Qⱼ)

since Ext¹ and Ext² from X_K to Qⱼ vanish. It carries Wⱼ(P_K)
into Wⱼ(K) by functoriality. In particular each Dⱼ is closed under
preenvelopes.

Start by including the core, the extra tests, the targets and the
ordinary finite tests for zero coordinates of claim 79. Close the
list under preenvelopes. Use the elimination of that claim successively,
with the following modification. At step j keep active the vertices in
D_{j−1} where W=Wⱼ is nonzero. For a selected active K take the full
common annihilator S in W(K) under the radical maps from the active
vertices. Choose K with S nonzero. Represent generators of S together
by the extension

    0 → Qⱼ^a → E → K → 0.

Adjoin both E and P_E by their indecomposable summands. These remain
in D_{j−1}, by the lifting argument of claim 79 for E and the
restriction just proved for P_E. As there, W(E)=W(K)/S and the lifts
of radical maps jointly separate W(E) by pullback. The composites of
these lifts with E→P_E jointly separate W(P_E) as well, by injectivity
of restriction. Both statements persist after projecting the maps to
a summand. Thus every new active summand has strictly smaller W-length
than K. Any map from one of them to K pulls the chosen extension back
to zero, by composing with the separating maps and using that all
such composites are radical. For earlier removed vertices the same
assertion follows inductively. Consequently the elimination in removal
order works unchanged, with finite termination by strict decrease and
finite branching.

Keep the Dⱼ-part at the end of a step. It is preenvelope-closed.
The original equations and tests can be retained on the full enlarged
list while eliminating, since the removed coordinates are forced to
be zero there. Subsequent additions from Dⱼ kill the extensions of
that step by pullback. The core stays throughout because for each
T_i in the core and Qⱼ in V even Ext¹(T_i,Qⱼ) vanishes. This gives
the persistence statement.

## Canonical implications

One nonsingular ordinary list containing the core and closed under
V-preenvelopes would rule out positive b. The split equation retains
the preenvelope labels in the elimination. There is no assertion that
submodules of a fixed bounded size have preenvelopes obeying the
same bound.
