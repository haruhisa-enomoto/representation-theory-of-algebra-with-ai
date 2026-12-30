# A negative ordinary unit with no projection to old third cyclic homology

Date: 2026-11-20T00:19:46+09:00
Agent: /root with /root/transport, /root/dg and /root/endomorphism
Status: proved/agent over ℚ, unaudited. The two integer matrices and physical lists are also verified-computationally.

On the [five-site algebra B](2026-11-20-001307-a-six-vertex-negative-unit-with-three-vanishing-reduced-cyclic-groups.md) change the bimodule K as follows. All five diagonal multiplicities are twelve. At neighboring offsets +1 and −1 use thirteen and one. At offsets +2 and −2 take, by site,

    (6,2), (10,2), (11,3), (10,2), (8,6).

The total dimension of K is 190. Use the [paired coefficient lines and their right actions](2026-11-20-001838-one-bimodule-action-detects-all-one-hundred-six-arrow-classes.md) for the first four +2 copies and all diagonal and neighboring copies. In this description left multiplication on K by rad B is zero. In every unused far block add two mixed rows indexed by i=0,1, taking r of the sign whose triple has the given residue and q of the other sign:

    r_i r_i r_i + [r_i q_i q_(1−i) q_i].

Here the square bracket takes the quartic cocycle as in the earlier construction. It uses the last two legal bonds and its word is distinct from the four active +2 top readings. Fill any remaining far multiplicities by the first eligible unused quartics in the same lexicographic convention, omitting the quartic supports of all U and mixed rows at the given endpoints. These basis directions are direct semisimple summands of K and their new cochains take only old inputs. Thus the bimodule identities and the other cocycle equations are preserved. The displayed physical arrow weighting again forces 2A=3B' and 2B'=3A for the positive and negative weight sums, excluding a positive assignment. The low-degree tests are unchanged: every one-coefficient functional used in those tests only evaluates the paired U,S or the original diagonal and neighboring generators. An extra far coefficient has no reciprocal ordinary primitive arrow or singleton trace.

The resulting S=C_B−[K] has rows

    −7  −11  −4    0    1
     1   −7 −11   −8    0
    −1    1  −7  −11   −9
    −8    0   1   −7  −11
   −11   −6  −4    1   −7.

The last-row cofactors are −2021,1695,−634,−864,1962. Their product with the row gives 22231−10170+2536−864−13734=−1. The matrix admits only the identity permutation. The scalar realization has exactly six vertices and dimension 4231. Here is an explicit ordinary multiplication without choosing a Hochschild lift. Let W=ℚ¹³, and use the fiber-by-fiber injection convention for λ:K→W. Take

    M=Hom_ℚ(E,W),   N=DB,   T=M⊗N=Hom_ℚ(E⊗B,W).

The left action on M uses ε:B→E and the right action on N is dual to left multiplication. Put i(x)(e,p)=λ(e x p) and v(b,c)(e,p)=−λ(e κ(b,c,p)). Then i is an injective bimodule map. The equation δκ(b,c,d,p)=0 gives δv=iκ, using the trivial left radical action. Assemble the square-zero extension by T/i(K) and the old/new crossing products as in the [ordinary multiplication table](2026-11-20-001307-a-six-vertex-negative-unit-with-three-vanishing-reduced-cyclic-groups.md). The full Cartan has S+169 times the all-ones matrix as old block (that is, entries S_ij+169), one scalar vertex, and all ten crossing entries equal to 13. Its determinant is −1.

## What the changed actions achieve

Over ℚ the complete reduced third cyclic group of B has dimension 120. The [ordinary word counts](2026-11-20-001200-three-vanishing-reduced-cyclic-groups-on-five-old-sites.md) and [six-arrow matching argument](2026-11-20-001200-six-arrow-cyclic-classes-lift-through-all-semisimple-two-degree-extensions.md) give the twenty five-arrow and one hundred six-arrow lines. Here are the remaining degrees in the count. Four singleton arrows need all bonds forbidden to contribute; every four-arrow return has a legal +−. For five arrows two adjacent color changes give exactly the singleton-minority words, and every other matching complex has zero reduced H⁰ (including the empty complex). Six-arrow returns with the two possible nonzero run patterns are all primitive. Seven arrows would require reduced H². A returning seven-word has at least one step of each sign and therefore a forbidden −+ bond. Among its legal runs, a run of length at most six has independence complex with reduced homology in degree at most one: lengths 1,4 are contractible, 2,3 have only reduced H⁰ and 5,6 have only H¹. For the latter two one may split at the next-to-last vertex, giving a contractible cone and a suspension of the shorter path complex on two or three vertices. Two noncontractible runs require at least two intervening forbidden bonds; their combined size is at most five. Their join has homology in degree at most one. Three runs of size at least two would require nine positions. Finally, at eight arrows only the two alternating four-dimer matchings can give 3-simplices. Each tetrahedron has faces belonging to no other tetrahedron, so there is no reduced H³. Exactness of signed rotation coinvariants passes the zero statements to periodic words. Longer words have no cyclic degree-three chains.

All 120 old classes map isomorphically onto HH₁(B,K) by the explicit two families of readings. The sixty old second classes still map isomorphically onto HH₀(B,K). Consequently

    HC̃₀(D)=HC̃₁(D)=HC̃₂(D)=0,       im[HC̃₃(D)→HC̃₃(B)]=0.

Here D=B⊕K[1] has the specified nonformal ternary operation and reductions use the old vertex algebra. The first three vanishings hold for the ordinary scalar realization relative to all six vertices. Nevertheless the new one-coefficient chains yield at least 160 independent classes in HC̃₃(D). For each of the eight paired diagonal U at x, and both colors of each of the two following arrows, take [U|b|a] with b negative from x and a positive on the return. Each is closed because U has only a positive right action and ba is forbidden. No ordinary boundary with a coefficient can project there: both old slots are primitive and no radical action has output U. Before a two-stage boundary could hit a linear combination of these coordinates its old part must be a cycle of old cyclic degree four. A contributing summand must be on a six-arrow necklace of sign pattern +−−+−+ (the actual U quartet followed by ba). Two −+ seams separate runs containing +− bonds. The legal-bond independence complex is a join of at least two nonempty complexes and is connected. Old HC₄ on that necklace, its reduced H⁰, is zero. The ternary image of an old boundary is an ordinary one-coefficient boundary and has zero projection to the indicated coordinates. Indeed b₂b₃+b₃b₂=0. Words already containing two K's cannot reduce their K-count. Thus all 160 are independent in the actual third group for the displayed class. They project to zero on B.

A disjoint set of one hundred one-coefficient cycles receives at most forty independent old boundaries. The joint lower bound is therefore 220. Adding two further right actions to each of the forty diagonal tops removes the original 160 projections and leaves at least sixty third classes. The [one-coefficient calculation](2026-11-20-002624-one-coefficient-cyclic-classes-after-all-old-third-classes-are-detected.md) also gives a twenty-dimensional obstruction to extending the same producers on the right.

There is also an all-classes obstruction in every characteristic. Let b_p be the total number of minimal generators of degree p in the resolution over D of a fixed old simple. With rad B acting on the left of K by zero, the two-row generator spectral sequence gives, componentwise, P_(p+2) C_B ≥ P_p [K], where P_p is the row of vertex multiplicities of those generators. Indeed the whole degree-one coefficient row in column p has to die by the sole remaining incoming differential from column p+2 at coefficient degree zero. Since each row of C_B sums to 13 and each row of [K] to at least 34, one obtains

    b_(2n) ≥ (34/13)ⁿ,       b_(2n+1) ≥ 4(34/13)ⁿ    (n≥0).

Here b₀=1 and b₁=4, the ordinary primitive arrow count at the chosen simple. The [old-endpoint identification](2026-11-19-235136-simple-resolutions-and-a-finite-bound-for-the-generic-scalar-realization.md) transfers these bounds to ordinary Tor summed over old targets at each old simple of the six-vertex algebra. The preceding semisimple 3977-dimensional example satisfies the same inequalities with 18/13 in place of 34/13. In particular both algebras have infinite global dimension even though the cyclic tests through degree two vanish over ℚ.

The [integer and physical replay](../../../experiments/cartan-determinant-counterexample/verify_five_site_scalar_unit.py) accepts the flag `--right-actions`; the output includes the complete old, signed and ordinary Cartan matrices and every physical prefix and passive cochain.
