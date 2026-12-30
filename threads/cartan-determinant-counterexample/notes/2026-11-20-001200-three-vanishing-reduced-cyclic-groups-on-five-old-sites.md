# Three vanishing reduced cyclic homology groups on the cyclic five-site source

Date: 2026-11-20T00:12:00+09:00
Agent: /root/dg
Status: proved/agent over ℚ, unaudited.

Reduction is relative to the split primitive idempotents E.

On the five cyclic sites there are two physical arrows of each step ε=±1, with colors 0,1. A same-sign pair is legal precisely when its colors differ. Every +− pair is legal, every −+ pair forbidden, and every path of three arrows is zero in the ordinary algebra B. The two-degree source R=B⊕K[1] uses semisimple K with twelve diagonal copies at each site, one copy per ordered neighboring pair, and arbitrary multiplicities at offsets ±2. We specify a normalized ternary class such that

    HC̃₀(R)=HC̃₁(R)=HC̃₂(R)=0.

In the formulas y_ab denotes the bar dual of the legal composite ab, with differential d y_ab=ab and every arrow dual closed. All arrow duals and quadratic-path duals are of cohomological degree one. If ab,bc are legal use h_abc=y_ab c+a y_bc. It is closed, since differentiating gives abc−abc. A cobar differential on a K-generator is just notation for its corresponding ternary reading, with physical endpoint and physical path understood. In particular h_abc d and a h_bcd are normalized cocycles whenever their indicated bonds are legal.

## Ordinary cyclic chains through degree two

Over ℚ the reduced cyclic bar decomposes by physical closed arrow words up to rotation. For a primitive word of length n with legal cyclic bond positions P, its chain group is spanned by sets of disjoint legal dimers S, the remaining arrows being singletons. Its cyclic degree is n−1−|S|. The ordinary differential adds an available dimer with the suspended bar signs. One may equivalently compute the reduced cohomology in degree |S|−1 of the independence complex on P in the cyclic bond graph. This follows by adding a dimer at the chosen bond and comparing the sign from its location among the segments with its location among the ordered dimer positions. Every physical word needed below has a forbidden bond. Marking such a bond as the start makes it a persistent cut and gives the ordinary linear-order incidence signs even at a possible cyclic join. For a word with stabilizer one further takes signed coinvariants of the tagged computation, which are exact in characteristic zero. Alternatively, for the degree-two uses below one can see closure directly from the lack of a disjoint further dimer, and the boundary from the all-single chain has a nonzero coefficient at each eligible bond.

A chain in cyclic degree at most two has n≤6. There are no closed words of lengths one or three. At n=2 the signs must be opposite. There is exactly one legal bond, so its rooted complex is acyclic. At n=4 there must be two of each sign. In the alternating case the two legal bonds are disjoint; the corresponding independence complex is a simplex. Otherwise start just after the unique −+ transition. The word has the form abcd with signs ++−−. The central bond bc is legal and da is forbidden. If ab and cd are both forbidden the complex is again a simplex. Otherwise bc is isolated in the independence complex; the remaining vertices form one nonempty simplex, comprising ab, cd, or both. Its reduced cohomology is a single degree-zero line. The physical words have unique root of the specified kind and no stabilizer.

At n=5 every closed path has all steps of one sign, and the five visited sites are distinct. The allowed bonds are the color changes around the five-cycle, so their number is 0, 2 or 4. Two changes give a simplex or two points; four changes induce the four-vertex path, whose independence complex is a tree. Thus no degree-two cohomology class arises at n=5 (the required reduced cohomology degree is one). At n=6 only a set of three dimers could contribute to cyclic degree two. On the six-cycle the only independent three-element sets are the two disjoint alternating triples. Each has an edge in no other triangle, so there is no reduced second cohomology. This remains true after deleting any subset of vertices, and then after taking signed stabilizer coinvariants. There are no further degrees zero or one in these two word lengths.

It follows that HC̃₀(B)=HC̃₁(B)=0 and HC̃₂(B) has exactly sixty basis classes. At each of the five starts the ++−− word has 2⁴−4=12 choices with at least one of ab,cd legal. Use

    [a | bc | d]

for the class on that word. Its ordinary differential vanishes as the two products with the dimer have length three and da is forbidden. The class corresponds to the isolated central dimer, and it is nonzero because at least one outer bond is also eligible.

## The map onto the sixty diagonal traces

Assign to each such word its own diagonal K-generator at the start of a. If ab is legal give it the reading h_abc d; otherwise use a h_bcd, which is defined because cd is legal. The term a y_bc d has coefficient +1 in either convention. On the stated three-factor cycle that term is the only matching evaluation. A cyclic shift cannot activate a reading attached to a different word: the ++−− root following −+ occurs only once. Hence the connecting map from HC̃₂(B) to the sixty diagonal singleton traces of K[1] is an isomorphism. With the suspended cyclic convention in which contraction starting at the first slot has coefficient +1, the displayed basis gives the identity matrix. Reversing the common sign convention changes only the orientations of target generators.

## The map onto the twenty reciprocal-arrow traces

Fix ε and a starting sheet s. The four ε-steps from s end at s+4ε=s−ε. Give the single K at these endpoints the sum over the two choices m∈{0,1}, with t=1−m, of the following same-sign quartic on the indicated four physical arrows:

    h_mtm m = y_mt m m + m y_tm m.

For each m use the length-five cyclic word of ε-arrows with colors m,t,m,m,m starting at s and the chain

    [mt | m | m | m].

Its only legal cyclic bonds are the two incident to the minority color t. They share an arrow, so the independence complex consists of two points. The displayed dimer alone is an ordinary cycle and gives its nonzero reduced degree-zero class, of cyclic degree three. The location and color of the minority determine s,m uniquely even after cyclic rotation. The five sheets on the path are all distinct.

The triple beginning at the dimer evaluates the term y_mt m m with coefficient +1, leaving as the fourth slot the physical ε-arrow of color m from s+4ε to s. To reach another primitive-arrow trace one must again consume a four-arrow window containing that dimer. In every selected four-arrow table the minority is the second arrow. Its location fixes the window; all other cuts of the same five-word give a different placement of the minority. A window on which t is the majority would require more than one occurrence of t. The term using y_tm rather than y_mt cannot read the displayed ordered dimer. Thus the resulting primitive-arrow trace is exactly

    [K_(s,s−ε) | m_(s−ε,s)].

The matching contraction starts at slot one. Swapping its suspended K output, of degree two, with the remaining ordinary arrow, of suspended degree one, has sign +1. In particular the two possible dimer representatives are not to be added: they represent the same one-dimensional class up to sign, and the chosen representative has exactly one matching contraction. The sixty diagonal readings have mixed signs of arrows and cannot act here. An optional offset-two reading could consume three singleton arrows and leave a quadratic composite at the remaining ordinary slot; that output is zero in HH₁(B,K), since the ordinary slot belongs to rad² B. One may in particular take all optional coordinates zero. We obtain twenty independent outputs, one for each s, ε and m.

## The cyclic comparison

Let C be the kernel of the projection from reduced cyclic chains of R to those of B. A singleton K has cyclic degree one. Two K letters have minimum cyclic degree three and their mutual positive products and higher actions vanish. Through the two target homology degrees, root the one-K words at their unique K. Their ordinary differential computes the usual Hochschild complex of B with coefficients K, shifted by one. A two-K word of minimum degree three has zero differential to the one-K component. A ternary contraction on a word already containing K produces an additional K or is zero, so cannot connect to a two-K term in degree two or below. Consequently H₁(C)=HH₀(B,K)=K_diag and H₂(C)=HH₁(B,K). The latter has basis the reciprocal primitive-arrow traces: the outer radical actions are zero and the ordinary two-input boundaries span the composite-arrow slot. Thus there are exactly twenty such traces; neither a diagonal copy nor an offset-two copy contributes one. Also H₀(C)=0.

The first connecting map above is an isomorphism onto H₁(C). The second is onto H₂(C). The long exact sequence, together with the stated old groups, proves the three vanishings. All physical choices can be made with integral coefficients ±1. The use of exact signed cyclic coinvariants and the stated vanishing theorem are in characteristic zero.
