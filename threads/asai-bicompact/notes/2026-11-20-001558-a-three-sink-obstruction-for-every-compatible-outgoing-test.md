# A three-sink obstruction for every compatible outgoing test

Date: 2026-11-20T00:15:58+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

For sufficiently high choices of the incoming twists in the [two-sink exclusion](2026-11-20-001429-excluding-every-two-sink-witness-on-the-rational-elliptic-graph.md), every compatible finite rational outgoing module leaves a rational common orthogonal of dimensions (5,10,3). Thus the least sink dimension for the simultaneous pair there is exactly three. The obstruction itself imposes no residue condition on the outgoing choice.

### A family of five-slot attachments

On a three-dimensional sink B consider the middle with two independent normal equations v₀,v₁:B→W. A colour slot is a pair of rows, equivalently an element of A_i*⊗B. Its two first images satisfy both normal equations. Thus the slot space is the left annihilator of the four-column map

    H_i² → A_i⊗B*,       (h₀,h₁) ↦ C_i(v₀)h₀+C_i(v₁)h₁ .

Mark a nonzero relation [h₀:h₁] in P(H_X²). The space of normal pairs satisfying this relation is a vector bundle over that P³: independently at each of the three coordinates of B we impose two independent linear equations on W². In this irreducible rational space use the open with X column rank three, Y rank four and two independent normals. Attach the entire available source, of dimensions three in X and two in Y. Nonemptiness of this open is proved below.

There is a dense open where every nonzero combination of v₀,v₁ is injective. Indeed take h₀,h₁ independent. On the six-space of pairs (w₀,w₁) subject to C_X(w₀)h₀+C_X(w₁)h₁=0, the map (w₀,w₁)↦a w₀+b w₁ is onto W for every [a:b]. To prescribe its value, the remaining unknown matrix must take the nonzero vector b h₀−a h₁ to a prescribed column. Each kernel has dimension two. Their projective union has dimension at most two in P⁵, so a general projective plane misses it. Use such a plane for the image of B.

Over this open every sink line supports at most two middle dimensions, and over any larger sink subspace the two normal restrictions remain independent. Thus neither full points nor the coinduced projective can map in. A sink map from any incoming hyperplane fibre sends its middle to codimension at most one over the sink image of rank at least two; in rank one it fills the entire fibre since its own normal has rank at least two. Both are impossible. Sink cogeneration deals with the simples. Fix a rational member of the intersection of these opens and take the incoming section twists high enough to have zero Hom into it, also imposing the previous projective-family conditions. For the resulting fixed finite incoming generator Hom vanishing holds on a nonempty open of the five-slot family.

### A specialization made of incoming quotients

Take B=D⊕k, dim D=2. Start with v₀ an inclusion on D, zero on k, and v₁ zero on D, equal to a full elliptic normal w on k. The two matrices of w have rank one. Choose the image of D general, so that in each colour it has an invertible matrix and the two admissible slots on D together span D. For instance if both coordinates of the normal are invertible in a colour the two rows of a slot are related by their invertible quotient; choose it nonscalar. Take h∈ker C_Y(w) nonzero and e₁ spanning ker C_X(w). Complete e₁ by e₀. Keep v₀ fixed and replace v₁|_D by τK, requiring

    C_X(K)e₁=−C_X(v₀)e₀       on D .

This keeps the X relation (τe₀,e₁). The X rank is three at zero, hence generically. The Y rank, also three at zero, can be made four for τ≠0. The unique relation there at zero is (0,h). Modulo the original columns, its first variation is tested against the old Y slots. The free change of K at each D coordinate ranges over the X ruling plane C_X(ΔK)e₁=0. Its values C_Y(ΔK)h span a nonzero subspace of A_Y: that X ruling plane is not the Y ruling plane killing h. Some slot on D has a row not annihilating this subspace. Indeed the Y slot equation on D with both normal matrices invertible allows any prescribed row at one coordinate, the other row then being determined. Vary just that coordinate of K. The pairing with the chosen slot can therefore be made nonzero. In frames with three unit pivots this first derivative is an entry of the remaining column modulo them, proving the rank jump.

At τ≠0 the Y plane always contains the pure slot over k. Its limit is consequently that slot and one line of slots over D, up to subtracting a multiple of the k slot. The X slot bundle has constant rank and its special fibre is both X slots on D and the X slot over k. The middle has constant dimension ten and at zero splits as the seven-dimensional hyperplane over D and the three-dimensional point hyperplane over k. Taking the Grassmannian limit of the Y plane thus gives a direct sum of a three-slot incoming hyperplane fibre and the full point P(w). Both are quotients of the fixed incoming module by evaluation. All constructions can be made over ℚ, using a rational elliptic point and open choices on a rational Grassmannian.

For any compatible outgoing module its Hom from this special sum vanishes. The same holds at a general point of the deformation and hence on a nonempty open of the irreducible five-slot family. Its intersection with the incoming open has a rational point because the ambient vector bundle has a dense rational chart. This proves the assertion.
