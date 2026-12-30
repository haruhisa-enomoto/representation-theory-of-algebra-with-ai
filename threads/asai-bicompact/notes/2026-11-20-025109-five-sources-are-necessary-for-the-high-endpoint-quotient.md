# Five sources are necessary for the high endpoint quotient

Date: 2026-11-20T02:51:09+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Suppose finite compatible rational tests on the elliptic graph pass the general two-length residues at arbitrarily good primes of unbounded order and have no nonzero finite rational common orthogonal. Work over the algebraic closure of ℚ. Any source-generated module D in the torsion class with x sources and y sinks satisfying 3y>7x has **x≥5 and at least two independent first relations**. Its number of independent corner relations beyond the last multiples of the first relations is at least (y−2x)/3. The [endpoint quotient theorem](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#a-quotient-with-the-full-coinduced-middle) forces such a D as a quotient of the incoming generator. This concerns the endpoint slope y/x; the [incoming short ratio](2026-11-19-205959-three-source-generators-on-the-elliptic-residue-route.md) optimizes a different function.

### Corner relations beyond the first relations

Write S for the source of D, H for the four first directions, W for the four last directions and C for the four corners. Let R⊂H⊗S be the first relations and K⊂C⊗S the corner relations. Put e=dim WR and g=dim(K/WR), so e+g=4x−y. In the Y projection of R let T be the span of all source coefficients and write t=dim T. The Y projection of WR is the whole C_Y⊗T. Indeed W acts on H_Y by the whole space of two-by-two matrices into C_Y, so any one coordinate can be sent to either output with the other coordinate killed. In particular e≥2t.

The pure Y projective P_Y=(1,2,2) embeds in a general residue and therefore has zero Hom from the incoming generator in characteristic zero, by the [pure Y submodule construction](2026-11-19-182721-linking-short-blocks-forces-ratio-three.md#removing-the-hypothesis-on-j). Thus D has zero Hom to P_Y. To define a map, choose a functional on S annihilating T. The Y firsts in P_Y are free and all X firsts vanish, so every first relation and every last multiple is respected. Each of g further corner relations imposes at most two scalar conditions, as the sink of P_Y has dimension two. It follows that x−t≤2g. Together with e≥2t this gives

    4x−y = e+g ≥ 2x−3g.

In particular e<4x−y whenever y>2x. A second fact we shall use is that any source-generated torsion module with free first row and p>0 sources has sink dimension strictly less than 4p/5. It is induced from its endpoints. The [free-first submodule theorem](2026-11-19-174530-free-first-arrows-inside-the-mixed-elliptic-bricks.md) gives an endpoint submodule of the outgoing generator of dimensions (a,b) with a>16b/5, since the incoming generator is source-generated. At sink dimension at least 4p/5 its Euler pairing with (a,b) is positive, contradicting compatibility by induction adjunction.

### Expansion of the first relations

Suppose R contains no nonzero pure tensor h⊗s in either single colour. This holds when x is least among the torsion quotients of the incoming generator with 3y>7x. A pure tensor would kill both corners of its colour on ks. Killing this source line loses at most two sink dimensions and gives a smaller high quotient. At x=1 the original ratio itself rules out the tensor.

Choose a last direction w₀ invertible in both colours, identifying C with H, so R⊂WR. Put h=e−dim R. For any lines l_X⊂H_X and l_Y⊂H_Y the intersection

    A = R ∩ ((l_X⊗S) ⊕ (l_Y⊗S))

has dimension at most h. Its projection to the Y coordinate is injective, by the pure-tensor hypothesis. Choose a last direction killing l_X but nonzero on l_Y. The directions killing the two lines form distinct two-planes in W, since their projective lines would otherwise be common to the determinant quadrics. This direction maps A injectively into a single pure Y arrow line tensored with S. Its image is in WR and disjoint from R, proving the bound.

Now choose a point of the common elliptic quartic in ℙ(W). Its matrix w has rank one in each colour. Both its kernel on H⊗S and its image are sums of two arrow lines tensored with S as above. The bound gives dim ker(w|R)≤h and dim(wR∩R)≤h. Also wR/(wR∩R) embeds into WR/R and has dimension at most h. Thus dim R≤3h, or

    dim R ≤ 3e/4 ≤ (14x−4y)/4 < 7x/6.

Here the middle inequality uses g≥(y−2x)/3. The argument depends only on the two matrix presentations of the elliptic graph and absence of single-colour pure tensors in R.

### Up to four sources

The rank q of a first relation is the dimension of its source coefficient space U⊂S. Its last multiples have dimension at least two for q=1, at least three for q=2, and four for q≥3. A rank-two colour projection already gives four because W acts by every matrix in that colour. If both projections have rank one, their kernels in W are two-planes lying on the respective determinant quadrics. The planes cannot coincide since the two quadrics meet in a smooth elliptic quartic, which contains no line. The two projections together therefore have rank at least three. A pure rank-one projection gives two. These cases also cover q≥3, which needs a rank-two colour projection.

Choose D of least x among any examples with x≤4. It has a nonzero first relation by the free-row inequality. Killing the submodule generated by U leaves x−q sources, and loses at most 4q−dim(Wr) sinks for a relation r with support U. With one source, y≥3 leaves at most one corner relation, too few. With two sources, y≥5 and e≤2, so q=1. Killing its line leaves at least three sinks on one source. With three sources, y≥8 and e≤3, so q≤2. Killing the support leaves at least six sinks on two sources or three sinks on one. Each smaller quotient violates the choice of x.

With four sources, y≥10 and e≤5. A relation of rank one or two would leave at least eight sinks on three sources or five sinks on two. If a relation has rank three, its four last multiples survive inside C⊗U. Project S onto the remaining source line. Any nonzero projected first relation would give at least two new dimensions of WR modulo C⊗U, contrary to e≤5. Hence the quotient has a free first row and at least 10−(12−4)=2 sinks, contradicting the free-row inequality. All nonzero relations would therefore have rank four. Identifying H⊗S with four-by-four matrices, a relation space of dimension at least two meets the determinant hypersurface over the algebraic closure. Thus R is one-dimensional, spanned after a source change by the full relation Σ hᵢ⊗sᵢ. A torsion module on this first cut with at least six sinks is excluded by the [twelve-arrow family](2026-11-19-180823-twelve-corner-maps-after-fixing-one-full-first-relation.md#a-submodule-in-the-residue-bricks). This proves x≥5.

### One first relation in arbitrary dimension

Suppose R=kr, of source rank q≤4. Killing its support gives p=x−q free sources, with at least 4p−g sinks. Since x≥5, the free-row inequality gives g>16(x−q)/5. On the other hand g<5x/3−dim(Wr). Using the three lower bounds on dim(Wr) above, these two inequalities rule out q≤3 for x≥5 and rule out q=4 for x≥6. The sole case left is x=5, q=4. Here y≥12 and the first cut is the direct sum of the four-source full-relation cut and a one-source free cut.

At any multiplicity of this fixed first cut and any fixed sink size, the possible native structures form an affine space: the last arrows are equivalent to arbitrary linear maps from the surviving corner space to the sink. At a common amplification, the twelve-arrow construction gives incoming vanishing on the full-relation part with six sinks per copy. The free-first submodule theorem gives incoming vanishing on the free part with two sinks per copy, by adding sink simples to the ratio 4/3 and taking a suitable multiple. Take the direct sum and add further sink simples to reach y sinks per copy. The incoming generator kills the sink simple because it embeds in a residue. This gives an incoming-vanishing open. A sum of copies of D gives an outgoing-vanishing open in the same affine space because D lies in the torsion class. Their intersection gives a nonzero finite common orthogonal, which descends by restriction of scalars. This excludes the last case.
