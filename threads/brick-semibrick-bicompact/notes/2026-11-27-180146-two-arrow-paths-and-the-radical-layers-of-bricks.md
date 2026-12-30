# Two-arrow paths and the radical layers of bricks

Date: 2026-11-27T18:01:46+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Let A be a split finite-dimensional bound-quiver algebra over any field, with radical J. Assume its ordinary quiver is loopless and has at most one arrow for each ordered pair. If every length-two path through three distinct vertices belongs to J³, then every brick is annihilated by J². In particular inflation identifies its bricks with those of A/J², even when the latter has infinitely many bricks. The hypothesis only uses A/J³. Relations of higher degree need not be homogeneous or monomial.

For a brick M replace A by C=A/ann(M), on its surviving vertices. The ordinary quiver can lose arrows. Its radical is the image of J and the path condition passes to C. A nilpotent central element acts on M as a nilpotent element of a division ring, so is zero in C by faithfulness. Write L for the largest power in which rad C is nonzero, treating semisimple C separately. In degree L the surviving paths alternate along a single edge between two vertices. Indeed a change to a third vertex raises the radical degree by at least one.

Suppose L≥2. If L is even, a nonzero path of degree L starts and ends at the same vertex. It commutes with the vertex idempotents and is killed by the radical on both sides, contradicting the central-element observation. If L=2r+1 is odd choose a nonzero alternating path of length L with arrows a and b. In traversal order put z=(ab)^r+(ba)^r. This commutes with a and b by associativity. Multiplication by any other arrow gives zero on both sides: every composable product contains a turn through three distinct vertices, so belongs to (rad C)^(L+1). This uses uniqueness of the arrows on the two chosen vertices. Thus z is central and nilpotent, and the nonzero alternating path is one of its products with an arrow. Again this is impossible.

## When the quiver forces the hypothesis

Suppose A is E-finite. Parallel nonloop arrows are excluded by a two-Kronecker quotient. For any direct arrow i→j, the entire space e_j J² e_i lies in J³. To see this, pass to A/J³ and retain the corner on i,j. The two endpoint radicals lie in the image of J² since there are no ordinary loops, so they annihilate the cross space. E-finiteness descends to that quotient and corner. If the cross space had dimension at least two, the two scalar changes of basis on a presentation with one copy at either endpoint could not have an open orbit. The direct arrow already gives a nonzero class modulo J². This proves the assertion over the algebraic closure, and the split field-transfer theorem gives it over the original field.

Consequently Démonet holds with arbitrary relations whenever every length-two path through distinct vertices has a direct arrow between its ends in the same direction. Under E-finiteness the preceding brick identification applies. The radical-square-zero quotient inherits E-finiteness and satisfies Démonet by the separated-quiver criterion. One may also test the quiver condition only on length-two paths with nonzero class in J²/J³, or apply the result in individual signed full corners using the [component reduction](2026-11-27-163803-cocenters-of-monomial-corners-and-three-label-components.md).

In particular for three vertices with the complete bidirected ordinary quiver, every E-finite algebra has exactly the bricks of the radical-square-zero quotient. The number of vertices is unrestricted in the argument.

## The remaining loopless ordinary quivers on three vertices

If some vertex v is on no directed two-cycle, deleting v gives a full two-vertex corner without ordinary loops. Indeed its positive paths between successive visits to the retained set have at most one inner vertex v. No such path can return to its initial vertex. The [two-simple corner theorem](2026-11-18-171626-stable-brick-brauer-thrall-at-a-two-simple-nakayama-corner.md) and split transfer prove Démonet. Otherwise the undirected graph of bidirectional edges covers all three vertices. It is either a triangle, handled above, or a two-edge path. Thus any split loopless three-vertex counterexample with arbitrary relations has, up to relabelling and opposition, one of the two ordinary quivers

    1 ⇄ 2 ⇄ 3,       or       1 ⇄ 2 ⇄ 3 with the additional arrow 3 → 1.

In the second quiver the paths through three distinct vertices vanish in degree two apart from the single possible turn 1→2→3. In either quiver if every turn between the two outside vertices vanishes in degree two, the radical-square-zero conclusion already applies.
