# A negative pentagon unit with a missing left and a missing right socle

Date: 2026-11-20T00:26:24+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Work over ℚ. The vertices are 0,…,4 modulo five. Use the same ordinary monomial algebra B and dual-arrow conventions as in the [one hundred six-arrow readings](2026-11-20-001838-one-bimodule-action-detects-all-one-hundred-six-arrow-classes.md). Same-sign pairs are legal precisely for different colors, +− pairs are legal, −+ pairs are forbidden, and every three-arrow path is zero. Here E₀ denotes the ordinary vertex algebra.

There is a coefficient K with rad²(Bᵉ)K=0, a ternary Hochschild class κ, and the following simultaneous properties:

- The component at vertex 0 of the left socle of K is zero. The component at vertex 1 of the right socle is zero.
- The signed Cartan determinant is −1.
- The two-stage model D=B⊕K[1] has HC_j(D,E₀)=0 for j=0,1,2. The map HC₃(D,E₀)→HC₃(B,E₀) has zero intersection with the 120-dimensional span of the specified twenty length-five and one hundred length-six classes.

The twenty five-arrow and one hundred six-arrow classes are the entire [old third group](2026-11-20-001946-a-negative-ordinary-unit-with-no-projection-to-old-third-cyclic-homology.md). A separate obstruction from the 48 passive diagonals applies to every class on this bimodule.

## The two openings at the ends of a legal triple

Write y_ab for the degree-one dual of a legal composite, with d y_ab=ab; write h_abc=y_ab c+a y_bc. On a word ABCDEF with two legal triples ABC and DEF use either of the following pairs of degree-two coefficient generators, with all unspecified bimodule actions zero.

| Unconsumed arrow | Coefficient differentials | One-coefficient cyclic test |
|---|---|---|
| F, using a right action | dU=h_ABC D, dS=U E−h_ABC y_DE | S F−U y_EF |
| A, using a left action | dU=C h_DEF, dS=B U+y_BC h_DEF | A S+y_AB U |

The differential of the test is −h_ABC h_DEF in each case. Thus both choices read the same nonzero ordinary matching class, as proved in the linked calculation. Endpoints in the formulas are those of the physical words, so S is the reciprocal oriented cell to the unconsumed arrow. Each action is a nonzero map from the indicated primal U to its S. If S avoids source 0 and terminal 1, the whole isolated pair has zero left socle at 0 and zero right socle at 1. Indeed a right action leaves the source of U equal to that of S and detects U if its terminal is 1. A left action leaves the terminals equal and detects U if its source is 0.

For the eighty old words of sign type +−−++−, let ABCDEF denote that fixed sign presentation, starting at x, with colors (a,b,1−b,d,1−d,f), where a,b,d,f vary independently. Apply the table to the rotated word DEFABC, giving one private pair per full coloring. If x≠1 use the right opening, leaving C; then U=(x−1,x+1), S=(x−1,x). If x=1 use the left opening, leaving D; then U=(x+1,x−1), S=(x,x−1). In either case S is safe. The unconsumed edge is one of two consecutive arrows of the same sign in the relevant triple, so only one of its two colors gives an independent HH₁(B,K) target. For the other color the corresponding two-arrow path is forbidden. The boundary of the word consisting of the top U, the acting arrow and that other reciprocal arrow is exactly the S trace. This holds at the left opening as well by reversing the order of the three cyclic positions. Each pair therefore supplies exactly one target, detected on its designated old word.

For the twenty +++--- words, use ABCDEF in that sign order starting at x, with colors (a,1−a,a,d,1−d,d). If x≠0 use the right opening, leaving F and taking U=(x,x+2), S=(x,x+1). If x=0 use the left opening, leaving A and taking U=(x+2,x), S=(x+1,x). Again S avoids both forbidden endpoints, the other closing color trace is a boundary, and there is one independent test per physical word. These one hundred pairs have only offset-two tops; no diagonal singleton trace is introduced.

## Twenty homogeneous five-arrow tests

On the physical ε-signed five-cycle from x, take consecutive arrows a₀,…,a₄ of colors (m,1−m,m,m,m), m=0,1. Put h=h_(a₀a₁a₂). If x≠0 and x−ε≠1, leave a₄ and give a coefficient generator P at (x,x−ε) the differential Σ_m h a₃. Otherwise leave a₃ and put a generator at (x−ε,x−2ε) with differential Σ_m a₄ h. The second choice is safe. Indeed two consecutive ε-arrows can both have an excluded reciprocal cell only if the forbidden source and terminal coincide or differ by 2ε; here their difference is ±1 modulo five. The chosen P carries no radical action, so both its physical endpoints must be safe, as arranged.

The minority position singles out the triple a₀a₁a₂. Paired with the matching closing color, the two cycles obtained from P and its reciprocal arrows detect the two old classes as in the [original five-site calculation](2026-11-20-001200-three-vanishing-reduced-cyclic-groups-on-five-old-sites.md). The interval can be opened on either side of the triple. Each (x,ε) uses its own P, even when two such choices occupy the same cell. Thus all ten P's together give twenty independent targets. Their tested ordinary differentials have expanded length five; those of the former hundred pairs have pure expanded length six.

## Sixty diagonal traces with no forbidden socle

A four-arrow necklace contributing to HC₂(B,E₀) has the unique sign presentation ABCD of type ++−−, rooted at x, with at least one of AB or CD legal. The old class is represented by [A|BC|D]. There are twelve such words for each x. If x∉{0,1}, use a passive diagonal generator at x with differential h_ABC D when AB is legal, and A h_BCD otherwise. If x=1, use the safe diagonal site x+1=2 instead: take D h_ABC in the former case or h_BCD A in the latter. Each detects its own class. We have forty-eight diagonal generators at safe vertices.

The twelve words rooted at 0 require actions, since every available diagonal opening is at 0 or 1. For each p,d∈{0,1}, pair two four-arrow words, both based at 0:

    ABCD with colors (p,1−p,d,d),      A′B′C′D′ with colors (p,p,d,1−d).

Put h=h_ABC, h′=h_(B′C′D′). Take diagonal tops U₀ at 0 and U₁ at 1, and a common S at (1,0). Define

    dU₀=hD,          dU₁=D h+h′A′,
    dS=D U₀+U₁ D−h′ y_(A′D).

The word A′D has signs +− and hence is legal. The displayed differential squares to zero: the −D h D from the first action cancels the D h D from the second, and h′ A′D cancels the differential of the last term. On the first old word the two diagonal outputs read its two rotated presentations. On the second word only U₁ reads the central dimer. Thus these two columns give two diagonal pivots. In primal coordinates the left action of D sends U₀ to S and the right action of D sends U₁ to S; both maps are injective on their one-dimensional domains. The left socle misses U₀ and the right socle misses U₁.

The remaining four words at 0 have AB and CD both legal. For each put U₁ at 1 and a separate S at (1,0), with

    dU₁=h_BCD A,        dS=U₁ D−h_BCD y_AD.

This gives its own diagonal pivot and the right action of D detects U₁. None of these eight S copies at (1,0) adds an HH₁ target: for every primitive return f:0→1 the word Df is forbidden, and U₁ has no left action. Thus [S|f] is the boundary of [U₁|D|f], up to sign, even in the pair where U₀ also acts into S. The only radical action images in this entire diagonal construction are the stated off-diagonal S. The sixty diagonal tops therefore survive in HH₀(B,K), and the sixty ordinary HC₂ classes fill them by the preceding pivots.

All action images in the full construction are independently labelled S copies and are annihilated on both sides by the ordinary radical. The only top spaces with a forbidden endpoint have an injective action on the required side. Distinct top vectors at such a site cannot cancel all these actions: their relevant images lie in different labelled S spaces (and in the paired diagonal block the two tops have different sites and use opposite sides). This proves e₀ soc_left K=0 and (soc_right K)e₁=0.

## The cyclic ranks and the signed unit

For the kernel L of the cyclic projection onto B, H₁(L) consists of precisely the sixty diagonal traces. In degree two every class is represented by primitive-arrow reciprocal traces, using the ordinary boundary of [k,u,v] to reduce a legal quadratic closing block. The one hundred six-arrow pairs give at most one such trace each, the five-cycle generators at most twenty in total, and the diagonal pairs just considered none. The 120 dual cyclic tests prove that dim H₂(L)=120 and the connecting map from the specified old degree-three sector is an isomorphism onto it. These and the preceding sixty diagonal pivots yield the stated low-degree homology by the projection exact sequence.

Before determinant adjustment the coefficient dimension matrix is

    [[ 4, 0, 0, 0, 0],
     [30, 8,22,20, 0],
     [20, 0,24,21,20],
     [20, 0, 1,12,21],
     [21,20, 0, 2,12]].

Since the ordinary Cartan has diagonal 5 and off-diagonal 2, its signed difference with this matrix has determinant −144090. Add three passive copies at (4,2), seventy-seven at (1,3) and one hundred sixty-five at (1,4). These cells all have offsets ±2, all avoid source 0 and terminal 1, and none contributes a diagonal or primitive reciprocal target. After the three copies at (4,2) the signed determinant is −190719 and the cofactors in row 1 at columns 3,4 are 17426 and −9288. The final determinant is

    −190719−77·17426+165·9288 = −1.

The [arithmetic replay](../../../experiments/cartan-determinant-counterexample/verify_five_site_localized_unit.py) constructs the base incidence matrix from the openings and checks the final integer determinant. Any passive degree-one coefficients may introduce higher Tor; the determinant adjustment asserts only the displayed cyclic and one-sided socle properties.
