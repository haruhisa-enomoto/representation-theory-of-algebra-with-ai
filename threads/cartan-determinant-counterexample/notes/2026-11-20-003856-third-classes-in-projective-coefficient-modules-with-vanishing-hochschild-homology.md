# Projective coefficient arms have active socle classes and invisible simple tops

Date: 2026-11-20T00:38:56+09:00
Agent: /root/transport and /root
Status: proved/agent over ℚ, unaudited.

Let B be the monomial five-site algebra of the localized pentagon, with radical cube zero. The trace-free right-projective coefficient arm is K=S_x⊗e_yB for distinct vertices x,y. The dual statement applies to B e_v⊗S_w with v≠w. These conclusions concern every choice of the ternary Hochschild class.

## No projected third class reaches the simple top

The map induced by the quotient K→S_x⊗S_y on HH³ is zero. Use the E-relative normalized dual cobar, where each true arrow e has degree one and d y_ab=ab for the degree-one dual of a legal path. Denote the degree-two generator of the simple top of this arm by Z. Its differential τ is a closed three-block old cochain. For each old arrow e out of y the independent generator Z_e belonging to the first radical element e in e_yB must have differential

    dZ_e=±Z e+τ_e,

with τ_e purely old. The right action has the displayed single source for e, the left radical action vanishes, and no other product in the arm can reach this first radical element. Thus [τ e]=0 in the old cobar for every e.

Split the old complex by its expanded physical arrow word. For a word w ending in an arrow d, choose e of the same sign and color as d at the succeeding site. The two-arrow path de is forbidden. No segmentation of the word we has a legal dimer across that final bond. Hence the entire complex of we is exactly the complex of w followed by a final singleton e, with a degree shift. Multiplication by e is injective on the word-w cohomology. Different words stay different on appending the same physical arrow. Therefore each component of [τ] is zero. The same argument works for higher positive normalized Hochschild degrees, using cochains with values in successive radical fibers instead of degree-two generators. Reflection and passage to the opposite algebra give the left-projective conclusion, or one can prepend a forbidden arrow.

## Genuine third classes survive in the second radical layer

Take any legal length-two return p from y to y with signs +−. For each nonzero displacement from x to y choose a cubic word w in the following table. Give repeated adjacent equal signs the same color.

| y−x mod 5 | Signs of w |
|---|---|
| +1 | −++ |
| −1 | −−+ |
| +2 | −−− |
| −2 | +++ |

In the all-negative row choose the final color different from the final color of p. All consecutive pairs in w are forbidden, and its last physical arrow differs from the last arrow of p. Define a normalized three-cochain by giving the triple of singleton arrows of w the value p in e_x K e_y and giving every other path-basis triple value zero. It is a cocycle. All outer action terms vanish on its socle value, and an ordinary product of radical inputs never gives a singleton arrow. On w the coboundary of a normalized two-cochain can only be its value on the first two arrows multiplied by the last arrow, up to sign. The left radical action is zero and both internal products vanish. Such a right multiple cannot have any p coefficient by monomiality and the mismatch of terminal arrows. Thus the specified class is nonzero in HH³(B,K).

The coordinate at (w,p) is zero on every coboundary. Taking distinct such pairs gives independent classes. For displacements +1,−1,+2,−2, respectively, the displayed families alone give at least 16,16,4,8 independent socle-valued classes. Reversing all physical paths and exchanging right with left gives the analogous activation of the other projective arms. The top obstruction does not preclude these classes, and realizing them does not require changing the bimodule or its trace-free cyclic comparisons.

## A restriction on simultaneous tuning

For a direct sum of these projective coefficient arms, with arbitrary other direct summands in the full coefficient, independently replace each arm's top generator Z by Z−u for an old degree-two cochain u with du=dZ. These are genuine closed generators after the triangular change of variables. The dual cobar admits a dg projection killing the old letters and all other coefficient generators onto the tensor path algebra of the chosen top symbols, with zero differential. Indeed before or after the change every differentiated term contains at least one old letter: the two-stage algebra has only ordinary products, the bimodule actions and a ternary operation on old inputs. The chosen closed words project to their unchanged free words. Thus a directed cycle among these top endpoints forces unbounded simple Ext for every Hochschild class, irrespective of its socle-valued components. Multiplicities give the usual product-of-multiplicities lower bound by repeating a fixed cycle; the degree is twice the number of top symbols. This test also admits any other independently established closed coefficient generators with the same projection property. An acyclic auxiliary graph alone does not establish smoothness.
