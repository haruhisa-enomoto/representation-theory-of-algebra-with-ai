# A three-generator brick passing the elliptic residues at short ratio 11/3

Date: 2026-11-19T20:58:40+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

On the [rational elliptic graph algebra](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md) there is a brick M of dimensions (3,10,7) with incoming short ratio 11/3. It passes a general two-length residue brick of each good order d≥7. Any compatible pair passing these residues at infinitely many primes of unbounded order whose incoming generator surjects onto M has a nonzero finite rational common orthogonal.

### The generators and the short block

Use source generators e₀,e₁,e₂. Kill the two X first arrows on e₀. For bases x₀,x₁ and y₀,y₁ of the two **corner** spaces impose

    x₁e₁ = x₀e₂,     y₁e₀ = y₀e₁,     y₁e₁ = y₀e₂.

These generate all the defining relations of M as a quotient of three source projectives. The multiples of the first relations kill both X corners on e₀. Write Pⱼ for the two-arrow pencil of dimensions (j,j+1) given by multiplication of binary forms by the two variables, and Iⱼ for its dual of dimensions (j+1,j). The Y corners form P₃ with its own four-dimensional sink. The X corners on e₁,e₂ form P₂ with an independent three-dimensional sink. This gives the stated dimensions. Killing all X first arrows is functorial under endomorphisms and leaves the entire source with Y pencil P₃. Its endomorphisms are scalar, and the source generates M. Thus M is a brick, even after scalar extension.

Write P for the full characteristic-zero short block. Its source is B⊕C with Y coefficient space B of dimension four and X coefficient space C of dimension two. Its Y and X corners on those coefficients are I₃ and P₂, respectively. Since the equations above impose separate corner conditions, a map M→P amounts to a pair of pencil maps P₃→I₃ and P₂→P₂. The first has six parameters and the second has one. More explicitly, the source rows of the first map are successive shifts of a sequence of six entries. Applied to a quadratic q in the source of P₃, its four outputs pair that sequence with the products of q by binary cubics. Killing one nonzero q imposes four independent conditions. Killing two independent quadratics imposes at least five, since their two four-dimensional spaces of cubic multiples are distinct. The nonzero X map has source rank two.

For a source quotient of dimension two obtained by killing one generator combination, at most 2+1 maps remain independent. For a one-dimensional source quotient at most 1+0 remain independent. The full source thus maximizes the number of independent maps divided by the source dimension, at 7/3. The [short ratio formula](2026-11-19-191728-source-extensions-detected-by-a-gap-between-short-block-ratios.md#source-maps-for-the-full-short-block) gives 6−7/3=11/3.

### The residue incidence

Work on a good geometric fibre. Let g be the freely variable map from the 5d-dimensional Y input to the 3d-dimensional X input. The source of the residue module is its graph. The [corner pencil decomposition](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md#the-y-corner-pencil-on-an-isomorphic-line-block) gives Y pencil I₃ to the power d+1 together with P_(d−4). The X pencil is P₂ to the power d−1 together with P_(d+2). A prospective map gives a Y source tuple (b₀,b₁,b₂) from P₃ into this Y pencil and an X tuple (0,c₁,c₂) from P₂ into the X pencil. Their spaces have dimensions 6(d+1)+(d−6)=7d and (d−1)+(d+1)=2d. Here maps between preprojectives are polynomial multipliers. In particular c₁,c₂ are independent whenever the X map is nonzero, and any nonzero Y component in P_(d−4) has source rank three. The only remaining condition is g bᵢ=cᵢ, with c₀=0.

Stratify by the dimension of the span of the bᵢ. All nonzero pairs of tuples may be taken up to a common scalar. For fixed consistent tuples of span r, their gluing equations have codimension 3dr in the space of g.

- At rank three the parameter space has dimension at most 7d+2d−1=9d−1.
- At rank two with nonzero X map one must have b₀=0. The polynomial calculation above leaves two parameters on each I₃, and the high preprojective component vanishes. The parameter dimension is at most 2(d+1)+2d−1, less than 6d.
- At rank two with zero X map, choose the kernel line in the three-dimensional source. This gives at most 2+2(d+1)−1 parameters, again fewer than 6d.
- At rank one the X map vanishes. Choose the kernel plane. Each I₃ contributes at most one parameter, giving at most 2+(d+1)−1<3d. Rank zero gives only the zero pair.

Each incidence projects to a subset of smaller dimension than the space of gluings. The general g is surjective, gives a brick, and has Hom(M,W(g))=0.

### The quotient that prevents a counterexample

Kill e₀. The two remaining generators have four free first arrows each. The X sink still has dimension three and the Y sink loses the two independent corner images of e₀, leaving dimension two. This quotient is induced from a four-arrow endpoint representation of dimensions (2,5). If a compatible pair as in the statement had no finite witness, the endpoint restriction of its outgoing module N would contain a subrepresentation of dimensions (a,b) with a>8b/3. The four-arrow Euler pairing against it is 2a−3b>0. This gives a nonzero map of endpoint representations, hence a native map from the induced quotient to N. Composing with the given surjections contradicts compatibility. This argument allows arbitrary additional input and output summands. [Endpoint bound and induction](2026-11-19-174530-free-first-arrows-inside-the-mixed-elliptic-bricks.md)
