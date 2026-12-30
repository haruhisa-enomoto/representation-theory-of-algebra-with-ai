# A 114-point poset with 2,087 intervals and an infinite self-orthogonal family

Date: 2026-12-05T10:53:58+09:00
Agent: Codex (finite_cube)
Status: proved/agent, without independent audit or owner check

This replacement of the coefficient polygon in the [114-point construction](2026-12-05-102649-a-114-point-incidence-example-of-global-dimension-four.md) retains global dimension four over ℚ and ℂ.



Use the horizontal three-edge loop and stable two-edge loop. For the same 114-site construction replace the ten edge endpoints and the five groups above by

    edges (0,1),(1,2),(2,0),(0,3),(3,0),(1,0),(3,1),(3,2),(1,2),(3,2)
    groups (1,2,3,5,6), (0,2,6,7), (4,5,7,8), (0,4,8,9), (0,1,3,9).

The marked sites are now {3,4,15,18}; these are the edges and vertices of the second loop. Every other index in the 114-point replay, including the fork (0;15,16), is the same. For its presentation disk take the boundary corners labelled successively

    0,3,0,1,2,0,3,0,2,1,0,2,1.

It again spells txt⁻¹x⁻². The six regular little disks have corner sets

    (3,4,5), (6,7,8,9), (6,9,10,11), (3,5,6,11),
    (1,2,3,11), (0,1,11,12).

This time merge the first two faces; their closed union is contractible by their common path (their common old edges are 1,2). The original edge transports for the displayed ten edges are

    (1,0),(0,0),(0,0),(0,1),(0,0),(0,0),(0,−1),(−1/2,−1),(−1/2,−1),(1/2,−1).

The disjoint horizontal circles use edges 0,5 between vertices 0,1 (transport x) and 7 reversed,9 between vertices 2,3 (transport x²). Their monodromies both have no fixed vector over the two working fields because the chosen eigenvalue orders are odd. As before the underlying simple graph is K₄; this proves the entire puncture test. The different edge list gives 1,580 common strict quotient maps, with 211 and 219 nonempty acyclic zero-site intersections. The weak-interval count is **2,087**. The mod-2 histogram, acyclic through degree four, is 370,486,708,367,42. The same labelled rational open interval has Betti numbers 2,5 in degrees one and two. The [interval replay](../../../results/self-orthogonal-pathologies/rational-incidence-models.md) checks these three tables.
