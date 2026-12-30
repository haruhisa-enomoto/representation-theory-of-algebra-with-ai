# Signs and the extension graph of equal-vector incidence bricks

Date: 2026-12-05T17:16:15+09:00
Agent: Codex (intrinsic_poset, constructing agent)
Status: proved/agent, without independent audit or owner check

Here the [balanced graph and ordinary comparison maps](2026-12-05-171615-balanced-presentations-and-projective-lines-as-ordinary-poset-modules.md) specialize to one-dimensional sign representations. Each specified family has one common ordinary dimension vector. The construction uses [the two marked edges and their ordinary realization](2026-12-05-145423-two-marked-edges-and-ordinary-incidence-modules.md) and [the invariant and coinvariant calculation](2026-12-05-145423-many-rigid-orbits-at-one-dimension-vector-on-a-poset-of-height-thirteen.md).

### The finite signs using only two-dimensional graphs and their faces

There is an especially short finite-only version of the mapping-torus theorem. For Γ=(C₂)^h take its standard presentation by h involutions and all pair commutators. Use all 2^h rational line characters, and use g=1. No group rigidity input is needed beyond averaging over this finite group. For explicit linear algebra at a pair of signs write ε_i for their quotient at x_i and m for the number of negative ε_i. The square derivative takes v_i to (1+ε_i)v_i, and the i,j commutator derivative is (1−ε_j)v_i−(1−ε_i)v_j. Their adjoint square acts on the i-th coordinate by

    4(1+m)v_i                   when ε_i=+1,
    4(m v_i−∑_(ε_j=−1) v_j)     when ε_i=−1.

Thus ker J†J is exactly the coboundary line if m>0, with v_i zero at positive signs and constant at negative signs, and zero if m=0. The balanced graph construction puts the desired 2^h sign characters on a two-dimensional mapping torus. For any fixed i, only the square at i and the h−1 commutators involving i contribute a bounded number of lifted conjugates in s_i. Each conjugating word is a relator prefix of length at most four or its inverse, and each conjugated relator also has bounded length. Consequently all the substituted words f(x_i), taken together, have total length O(h²).

The pure time loop t is the common mark. Both its fibre and its invariant and coinvariant lines are already literally k, so take both i and π to be the identity. In the spatial construction one can take B=E itself, the unmarked face poset. Indeed for every label its evaluation at any fixed marked site v already is k and the comparison map from the mark is the unit in those fixed lines. Write g:E→C for the inclusion and choose v in the marked upper circle. The target endpoint is the unmarked sign local system A_i itself on E, tensored externally with its marked X_i on C. The three crossing tests in the earlier proof become P_v⊠P, g*P⊠P_s, and P_v⊠Θ_C(P). On equality the two vertex maps evaluate to 1 because all the original marks are identity. For unequal labels the second test vanishes by the old graph calculation. The proof of all the group comparisons is therefore the same without a quotient enlargement B. This gives a final finite poset of height at most 2+2+4+2+2=12 (source interval coordinates twice, E×C target, reverse faces, and the two outer switches). Each X_i,A_i has dimension exactly one at every site of its own poset: coning on the time loop attaches ordinary identity maps. As above, the actual middle terms all have the same vector, scalar End, one-dimensional Hom in every order, and zero positive Ext.

For clarity, the number of sites is polynomial in h. The h-petal graph with the words above has a triangulated two-dimensional mapping torus of polynomial size: subdivide each petal sufficiently to accommodate the O(h) letters in its word and use the finite poset double mapping-cylinder model of a subdivision and the graph map (or a mapping-cylinder model for its relators). The time marking and its collar add at most polynomially many cells, so E,C and their order-complex faces have polynomial size in bounded dimension two. Whisker thickening is still polynomial: cone an uncovered edge with one new triangle, then the operation joining components of a vertex link reduces by one the sum over all vertices of the excess numbers of link components. Other links gain only leaves or are connected at the new vertex. This sum after the initial edge step is bounded by the sum of finite vertex degrees. The final two-whisker and interval bridge has at most a constant times |C|² |E×C| |Face(K̃)| sites plus its pure block, again polynomial. Thus for sufficiently large h the 2^h rational sign-line modules are genuinely oversized on the produced ordinary poset. This proof uses neither weighted exponential-degree spheres nor a general realization theorem for arbitrary rational diagrams. All counts are polynomial comparisons rather than numerical minimization.

For the sign-only case even the group-ring adjoint can be omitted. Take the literal words

    s_i=x_i² ∏_(j≠i)[x_i,x_j],       f(x_i)=s_i x_i.

At signs ε with m negatives the time-cocycle equations are

    (1+ε_i+2m)v_i+(ε_i−1)∑_j v_j=(1−ε_i)w.

This follows directly by applying the logarithmic variation to the commutators and t x_i t⁻¹=s_i x_i. A positive row immediately gives v_i=0. For m>0 add all m negative rows; the left side sums to zero after those positive coordinates vanish, so w=0. The remaining equations give the common value on negative coordinates, which is a coboundary. For m=0 every v_i vanishes and w is unrestricted. Thus the elementary graph words already give the full required old cohomology and the same two strictly cancelling whisker entries. At h=1 this is simply x↦x³, and at h=2 it is x↦x²[x,y]x, y↦y²[y,x]y.



### A full Ext table for any finite graph on equal-vector bricks

**Theorem.** For any finite loopless undirected multigraph there are an ordinary finite poset of height at most twelve and one scalar brick M_i of a common dimension vector for each vertex. Each M_i is self-orthogonal. For distinct i,j let m be the edge multiplicity. The dimensions of Ext from M_i to M_j in successive degrees zero through four are

    1+m,     m,     m(m+1),     2m(m+1),     m(m+1).

All further groups vanish on these pairs. In particular in this finite-global-dimension incidence algebra the mutually all-positive-orthogonal subsets of these chosen bricks are exactly the independent sets of the given graph. All diagrams and calculations are rational and remain valid over ℂ. The Euler value of each ordered pair is 1, consistent with their equal vectors.

To realize the graph give each vertex i an independent sign χ_i of G=(C₂)^h. Take a free integral lattice L having one coordinate of character χ_iχ_j for each edge ij, with its multiplicity, and take Γ=L⋊G. It is finitely presented, by the commuting lattice generators, the finite square/commutation presentation for G, and the given inversion action on the lattice coordinates. Regard the χ_i as characters of Γ factoring through G. A crossed derivation into χ_iχ_j restricts on L to a G-equivariant linear form there. Its restriction to G is a coboundary by averaging; after eliminating it, any such linear form extends by zero on the G generators to a cocycle of the semidirect product. Thus the dimensions of H¹(Γ,Hom(χ_i,χ_j)) are exactly the prescribed m, including zero on a diagonal. Taking the trivial coefficient likewise gives zero because no lattice summand has trivial character.

Use the balanced graph mapping torus for Γ and mark its pure time t, which is the identity on every sign fibre. Take the ordinary rank-one sign phase B=E just proved. For distinct i,j denote by D_ij the unmarked derived Hom on E and H_ij the marked one on C. The balanced cochain calculation gives D¹_ij and D²_ij both of dimension m and zero in all other degrees. All these degree-one classes have spatial representatives with time variation w=0 because i,j have no intertwiner; their restriction to the marked time circle is zero. The degree-zero scalar at the added mark maps isomorphically onto the time-invariant line. Its gluing sequence now gives H¹_ij of dimension m, H²_ij of dimension m+1, and no others. These statements apply in the reverse order as well. On a diagonal the old groups are just k in degrees 0 and 1, the time tangent is detected by the mark, and the marked groups are just k in degree zero. Hence the ordinary middle is a self-orthogonal scalar brick by the diagonal part of the phase construction.

For an off-diagonal ordered pair the crossing complex is the fiber of H_ij⊕D_ij→D_k H_ji. Its source has all cohomology in degrees 1 and 2, while the target is in negative degrees. It therefore splits in the derived category of vector spaces, and the crossing has cohomology that of H_ij⊕D_ij⊕D_k H_ji[−1], compatibly with its two projections. The endpoint source in the final arrow has the two summands H_ij and D_ij⊗H_ij. Its H_ij summand maps identically to the first branch and by marked-to-old restriction to the second branch. The two branch maps of the tensor summand vanish on cohomology. On the first branch one evaluates the D factor at the projective for v, killing every positive class in that factor. On the second one evaluates the positive H factor at the projective for r. Over a field these arguments cover every tensor class by Künneth. The reversed-dual part of the crossing is supported in degrees −1 and 0, so neither endpoint contributes there. Canceling the identity on H_ij in this last fiber consequently gives, as graded vector spaces, the cohomology of

    (D_ij⊗H_ij) ⊕ D_ij[−1] ⊕ D_k H_ji[−2].

The first contributes dimensions m²,2m²+m,m(m+1) in degrees 2,3,4. The second contributes m in degrees 2,3. The third contributes m+1,m in degrees 0,1. This is the claimed table. The poset in the rank-one case has height at most twelve by the same interval/face count, and the common vector follows because all three old sign restrictions have identical one-dimensional stalks. No assertion about products of the positive classes is needed for this table.
