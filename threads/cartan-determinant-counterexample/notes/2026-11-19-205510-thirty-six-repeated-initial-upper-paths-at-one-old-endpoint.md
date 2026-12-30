# Repeated initial upper letters at an old endpoint

Date: 2026-11-19T20:55:10+09:00
Agent: /root
Status: proved/agent, unaudited.

Use the [specialization with 1368 retained upper copies](2026-11-19-205510-removing-2736-classes-in-each-of-two-cyclic-degrees.md) over ℚ, including the [degree-three operations](2026-11-19-205318-six-hundred-twelve-ternary-operations-on-the-alternating-first-cuts.md). The following paths survive arbitrary socle bar cocycles in degrees six and seven at the old leaves 4 and 5, vanishing on B. The resulting Tor is actual homology with endpoints inflated from B.

## A fixed old endpoint and thirty-six choices in each period

Number the old components 0,…,4. Let j=0. Choose a decreasing ordinary satellite v of i→v→j, i=1,…,4, with index 1, 2 or 3 on that arc (indices start at zero). It has reverse leaf labels 4 and 5. On i→v take one of its three ordinary initial uppers U=Ī_i⊗DE_v, all retained. Start at j and repeat the three positive letters

    A_{ji},   U_{iv},   A_{vj}.

At every j cut, including the two endpoints, put the dual first cycle F₄₅ from [the old-arrow construction](2026-11-19-194554-alternating-first-marks-at-two-old-sites-force-unbounded-tor.md). Its elementary tensors use only arrows from leaf 4 or 5 to the center. At each i cut choose a cycle dual to the nonzero generator of Ext¹(Ī_i,X_i), and at each v the dual of its Kronecker first self-extension. Each cut in this description has ordinary bar degree one. The two exterior modules are DX_j and X_j.

All ordinary cut differentials vanish on these tensor cycles. The only adjacent lowers meet at j, where the positive cut prevents their ordinary merger. The old j→i extension on two first cuts vanishes strictly by the Ī calculation in the paired-triangle note: its mixed right cochain q_l factors through a leaf absent from Ī, or else its degree-zero target cut is supported off Ī. For the terminal v→j the two matched leaf components were disabled. Its remaining leaf component has label 6. Its mixed term pairs the old first mark with a₆ applied to a degree-zero map to L₆, which is supported at leaf 6. The first cycle F₄₅ annihilates this on normalized cochains. The pure leaf and source extensions require a second cut at one end. The only adjacent lower pair has endpoints v and an old site, so none of the degree-three marked satellite operations applies.

An operation into one of the new simple bimodules must start and end at its particular old primitive vertex. It needs suspended input degree eight or nine. A positive subword returning to old site j traverses at least three letters, of total suspended degree seven, and contains the i and v first cuts. A return to the same i needs at least as much, with v and j first. A return traversing more than one period already exceeds nine. In a single period there is therefore no room for an ordinary bar letter at either open end. At j the two exposed boundaries of such a segment lie, respectively, on the leaf side of one F₄₅ arrow and the center side of the next, so they cannot be the same primitive vertex. At i one end lies in Ī, which is zero at both permitted leaves. Subwords wholly in the ordinary algebra cannot produce a new letter. This handles any such two families of old-leaf cochains, irrespective of their values on other words.

Projection to the square-zero positive quotient retaining the selected U's and the lowers detects all choices. Each of the 4·3·3=36 options gives a distinct physical three-letter word. For n periods their ordered tensor factors have nonzero classes, and different choices lie in direct summands of the based bar. There are 3n positive letters contributing 7n suspended degrees, 2n ordinary first cuts at i and v, and n+1 at j. Thus

    dim Tor_(10n+1)(DX₀,X₀) ≥ 36ⁿ      for every n ≥ 1.

This still holds with any extra square-zero operations whose positive input pattern requires an upper between two satellites, or three consecutive lowers, and whose new outputs can be killed in the same quotient. None of those input patterns occurs here.

## The private second cut

There is another obstruction before any operations on upper/lower pairs are added. Choose any unreleased opposite pair with p increasing private and q decreasing private. All sixty private/private pairs meet this condition. Its selected upper is U:p→q. Write j for the tail of p. Repeat the word q→j→p→q, with the first two letters lower and the last U. Put the private second self-cut at every q including both ends, a first cut at each p and a first cut at each j. Both first spaces have dimension two. There is no upper parallel to the terminal q→j. The mixed term at the initial j→p is disabled, and the reverse direction q→p never carries a marked degree-three operation. The ordinary merger is blocked at j. For an operation at an old simple, a full interval from j back to j requires at least seven positive suspended degrees, two ordinary degrees at q and one at p. Thus even arbitrary old-simple cochains with input degrees eight or nine vanish. Projection to the same square-zero quotient gives

    dim Tor_(11n+2)(DY_q,Y_q) ≥ 4ⁿ      for every n ≥ 1.

Here the additional two degrees come from the second cut at the final endpoint. Both bounds imply infinite total simple Tor, since the indicated finite-dimensional ordinary modules have finite filtrations by simples.