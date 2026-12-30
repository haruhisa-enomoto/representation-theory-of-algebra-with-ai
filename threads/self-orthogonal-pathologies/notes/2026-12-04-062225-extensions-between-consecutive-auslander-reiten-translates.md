# Extensions between consecutive Auslander–Reiten translates

Date: 2026-12-04T06:22:25+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

In the [single-orbit construction](2026-12-04-061702-an-infinite-self-orthogonal-family-in-one-translation-orbit.md), write V_j=τʲV for j≥0. Each V_j is self-orthogonal. Among the V_j the only nonzero positive extension groups are

    Ext¹_Γ(V_j,V_{j+1}) ≅ k,       Ext²_Γ(V_j,V_{j+1}) ≅ k.

In particular **every second translate** gives the infinite self-orthogonal family in SOP-043.

Use the graded symmetric algebra S=R⋉(DR)⟨4⟩ and Y=Z⊗_R S from the construction. The ungraded Tate self-Hom of Y has dimension two in degrees 0 and −1 and is zero otherwise. For Z over graded R the corresponding groups each have dimension one and both have internal displacement zero. The second assertion follows by applying the graded Euler identity at displacement zero to Z, using its Gorenstein-projectivity and its two-degree Tate table. Internal degree of the second class

Write H(p,t) for graded stable Hom from Y to Y⟨t⟩[p]. Graded induction contributes a copy of the Tate groups of Z in H(0,0) and H(−1,0): adjunction on the complete resolution has the original Hom complex as its direct summand from R⊂S. Graded stable Serre duality pairs H(p,t) with H(−1−p,−4−t). Indeed the stable Serre functor is Ων, and the homogeneous symmetric trace of S identifies ν on graded modules with the internal shift ⟨−4⟩. Thus H(−1,−4) and H(0,−4) are also nonzero. These four groups exhaust the two ungraded dimensions in each of the two cohomological degrees, so each has dimension one.

For the normalized indices n,m of the construction, the graded stable mapping space in shift p has bidegree

    (p+n−m, 2(n−m)).

Within the forward orbit n=10+2j, m=10+2h. At n=m this gives no positive Ext. The internal degree −4 occurs exactly when h=j+1, and the allowed cohomological degrees then give p=1,2. Every other pair has no positive Ext. The induced projective resolutions and the embedding into per Γ identify all positive groups with ordinary Γ-extensions. Consecutive translates are distinct by the nonzero first extension and the zero self-extension. At separation at least two distinctness follows from the vanishing of every graded stable map between the induced S-modules: an isomorphism over Γ would give an isomorphism of the X_n over B by restriction and reduction and hence an isomorphism between those nonprojective S-modules.

## Canonical implications

Over one finite-global-dimension algebra, a subset of this forward translation orbit is mutually self-orthogonal exactly when it contains no two consecutive translates. Both parity classes give examples of maximum possible density along the orbit.
