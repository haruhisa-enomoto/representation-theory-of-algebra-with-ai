# Removing the nonuniserial projective-injectives

Date: 2026-12-04T22:53:06+09:00
Agent: Codex (positive-lens, constructing agent)
Status: proved/agent for the stated results; open directions retain their stated scope. No independent audit or owner check.

Constructing agent. Scratch status proved/agent for the quotient and covering statements. Let A be any split triangular special biserial algebra in the pin-chain coordinates of triangular-special-biserial-corners-in-brauer-graph-covers.md. In this note a pin is a nonuniserial indecomposable projective-injective P_x with top x and simple socle x⁺. Write e for the sum of its top vertices and f for the sum of its socle vertices, with exactly one occurrence for each pin. A vertex x(e,k) belongs to the first list precisely when k<m_e, and to the second precisely when k>0. In particular neither occurrence of an isolated edge belongs to either list. Put E=eAe, using right modules and traversal-order path notation.

## The two isomorphic shortened corners

Translation from x to x⁺ identifies E with fAf. Intrinsically the Nakayama functor gives an equivalence from the pin projectives with tops in e onto the injectives at those same vertices. Equivalently in the other direction, the pin projectives eA have an isomorphism eA≅D(Af) whose pin x component is the identification P_x=I_(x⁺). It gives an isomorphism End_A(eA)≅End_A(D(Af))≅fAf. In the line-track description one can make the comparison on paths explicit by choosing normalized pin-arm scalars. On each of the two tracks, moving two endpoints one step along their own pin chains keeps their coordinate difference unchanged. Straight path segments of length less than one therefore go to the corresponding segments. Whole unit paths go to the common socles and the crossing-track products remain zero. This is exactly the isomorphism above: use the perfect pairing of a path with its right complement to the common unit socle. The dual action identifies morphisms between successive injectives with the corresponding segments one level higher. We regard restrictions Xf as right E-modules using this isomorphism.

For every ordinary A-module X the natural identification gives

    Hom_A(X,eA) ≅ D(Xf)

as left E-modules. Both corners are finite-dimensional triangular and have finite global dimension, including the zero corner if the pin set is empty.

## Mapping complexes after removing the pins

Let C be per A modulo thick(eA). Since E is proper of finite global dimension, the inclusion of thick(eA) has the projection induced by the tensor and Hom adjunction at e. More explicitly every Y in per A admits a triangle

    (Ye) ⊗ᴸ_E eA → Y → QY → ,

whose first term is in thick(eA) and whose final term satisfies (QY)e=0. Thus C identifies with the right orthogonal of thick(eA), and RHom_C(QX,QY)=RHom_A(X,QY). If X,Y are ordinary, both eA being injective over A and Ye being perfect over E give the canonical triangle

    (Ye) ⊗ᴸ_E D(Xf) → RHom_A(X,Y) → RHom_C(QX,QY) → .

Indeed replace Ye by a bounded finite-projective complex over E. Hom into the induced summands is computed by the ordinary Hom into the A-injective eA, and its bimodule structure is the identification above. The first arrow is composition through pins. Hence the positive groups Hom_C(QX,QY[p]) agree with Ext_A^p(X,Y) for p>0. The degree-zero group consists of ordinary Hom modulo the maps factoring through sums of pins. In degree −1 the group is the kernel of ordinary evaluation (Ye)⊗_E D(Xf)→Hom_A(X,Y). For s≥2 one has the exact identity

    Hom_C(QX,QY[−s]) = D Ext_E^(s−1)(Ye, Xf).

These formulas apply to any ordinary modules; self-orthogonality is needed only to deduce positive vanishing. In particular for a self-orthogonal family including all pins, its remaining images are presilting and stay distinct indecomposables. Indeed each nonpin indecomposable has local endomorphism ring, and a map factoring through pins cannot be an isomorphism between nonpin indecomposables. An isomorphism modulo this ideal between such indecomposables lifts to an honest isomorphism by the local-ring property.

The quotient formula can also be used when either module is an ordinary projective at a nonpin vertex. It then determines the cohomology of the dg endomorphism algebra of the images of those projectives, which generate C. Its degree-zero algebra is A/AeA, a monomial string algebra, since every socle binomial starts at a pin top. Its higher positive cohomology vanishes; its lower cohomology is governed by the displayed shortened-corner calculation.

## Thinness in finite covers of sufficiently large girth

Let W be a fixed finite collection of string modules and pins. Choose a finite graph cover of G, the graph of tracks and pin chains, with girth greater than twice the largest number of straight runs in any chosen string plus six. This is possible by residual finiteness of free groups, or by successively completing the immersions of the finitely many reduced based words up to this length into finite graph covers and intersecting normal cores. Pull back the algebra and modules. Every lifted string meets at most one physical site on each pin chain in the graph cover. To see this, list in order the tracks of its nonempty straight runs. Consecutive runs change tracks at the edge belonging to their common turn. A nonempty run cannot pass between two distinct physical sites of the same edge since it would include the whole forbidden pin arm going from the earlier site to the next one. Therefore the list of turns never backtracks. The chosen girth makes the entire list of track vertices a simple geodesic with a tree neighborhood of radius one. Within each run the preceding arm argument allows at most one occurrence from each pin chain. If two distinct tracks in the list meet the same edge, they must be its endpoints and adjacent in that tree along our geodesic. Their common turn is already a physical site from this edge, hence the only such site in either of the two runs. Simple strings of length zero are immediate. The ordinary module dimension at each physical vertex of a lifted string is therefore zero or one. Its endomorphisms are scalars because all nonzero arrow maps on its connected supporting word identify one-dimensional spaces. Likewise every lifted pin has dimensions zero or one at each vertex: the two tracks meet in a unique edge in the chosen neighborhood, and their open unit subpaths contain no other copy of that edge. Pins do contain the two endpoints of their own unit interval.

Pullup and pushdown of the strings and pins preserve simultaneous positive Ext vanishing and give one distinct lifted type per covering sheet for every original type. Thus arbitrary girth, thin bricks, and transverse occupancy of the pin chains can simultaneously be imposed on any putative oversized family. For each lifted nonpin X and each pin P_x≅I_(x⁺), at least one of Hom_A(P_x,X) and Hom_A(X,P_x) vanishes, since they are X(x) and D X(x⁺). This last vanishing is an individual test; restrictions of two different members can have overlapping contributions.
