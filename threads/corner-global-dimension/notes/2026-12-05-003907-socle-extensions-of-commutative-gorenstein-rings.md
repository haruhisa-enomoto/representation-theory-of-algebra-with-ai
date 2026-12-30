# Level two for socle extensions of commutative Gorenstein rings

Date: 2026-12-05T00:39:07+09:00
Agent: Codex
Status: proved/agent

Let (R,m) be a finite-dimensional commutative local algebra with residue field k equal to its ground field. Write soc R for the annihilator of m. If m²≠0 and dimₖ(soc R∩m²)=1, then

    c.gldim R≤2  ⇔  dimₖ m/(m²+soc R)≤1.

In the affirmative case R is a truncated polynomial ring with additional square-zero socle generators and has value exactly two. The criterion covers every nonzero principal ideal m², including all Hilbert functions (1,e,1). In that last case a negative answer gives value exactly three. When m²=0, R itself is monomial, hence also has level at most two.

## Removing socle generators

Take a complement T to soc R∩m² in soc R. Choose U complementary to T in m and containing m². Since m²⊆U, S=k⊕U is a subalgebra with radical U, and R=S⊕T with UT=T²=0. The socle of S is soc R∩U=soc R∩m², so S is Artinian Gorenstein. Indeed a linear functional nonzero on its simple socle has a multiplication pairing with zero kernel, since every nonzero ideal contains that socle. Its embedding dimension is dim m/(m²+soc R), since U²=m².

More generally, for any such split socle extension of a nonsemisimple self-injective local S, every nonprojective indecomposable S-module X, inflated along R→S, occurs as a summand of a second syzygy over R. Take a minimal presentation over S with second syzygy X; this exists since syzygy is an autoequivalence modulo projectives and minimal syzygies over a self-injective algebra have no projective summands. Its differential f:Sᵃ→Sᵇ has entries in rad S and its kernel is contained in (rad S)ᵃ. Use the same matrix over R. It kills Tᵃ and on Sᵃ acts by f. Consequently its kernel is X⊕Tᵃ as an R-module, because T kills the original kernel. A kernel between projectives is a second syzygy up to projective summands. A level-two host would force S to have finite representation type.

A split commutative Artinian local S has finite representation type exactly when its radical is principal (allowing the zero ideal). A principal radical makes S a truncated polynomial ring, where Jordan chains classify modules. For embedding dimension at least two, quotient by the square of the radical and all but two radical directions to obtain k[x,y]/(x,y)². On kᵐ⊕kᵐ send the first summand to the second by x=1 and y=Jₘ, a single nilpotent Jordan block, and kill the second summand. Endomorphisms on the two diagonal blocks must coincide and commute with Jₘ. The kernel of this diagonal-block map consists of maps from the top to the radical and has square zero. The quotient k[Jₘ] is local, so the module is indecomposable for every m. Inflating to S gives infinitely many types. This proves the necessity. Conversely if S is principal, the presentation of R adjoins to k[x]/(xᴸ) a basis of T killed on both sides by every radical generator. This is a split monomial presentation, hence its corner global dimension is at most two by [the monomial corner theorem](../../self-orthogonal-pathologies/notes/2026-12-04-162956-all-monomial-algebras-are-corners-in-global-dimension-two.md). A nonsemisimple commutative Artinian local ring cannot be hereditary: a nonzero projective ideal is free, and a proper ideal has length less than the regular module. This gives the exact value.

If m² is a nonzero principal ideal, some product yz with y,z∈m generates it by Nakayama's lemma. Then m³=(my)z⊆m²z⊆m³, and inductively mʲ=m²zʲ⁻² for j≥2. The successive nonzero layers of m² are cyclic with simple top, each of dimension one. Multiplication by z induces surjections between consecutive layers. Hence its kernel on m² is exactly the last nonzero layer, also equal to soc R∩m². This verifies the principal-square assertion. If dim m²=1, then m³=0 and the Loewy-length bound gives c.gldim R≤3. Equivalently in this case the level is two or three according as the multiplication form on m/m² with values in m² has rank one or rank at least two.

## A stable-category lower bound after adding socle generators

In the same construction let S be any split commutative nonsemisimple Artinian Gorenstein local algebra, and T any finite sum of residue simples. For R=S⊕T with (rad S)T=T²=0 one has

    c.gldim R ≥ 2 + dim D_sg(S).

Indeed take d=c.gldim R≥2. The lifted projective map above makes each indecomposable nonprojective S-module X a summand of a kernel over R. By [the ambient syzygy resolution](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md), this kernel has a length-(d−2) resolution by sums and summands of one module V: use the kernel of the same lifted map between projectives in the host. Restriction of scalars to S is exact. Thus in the stable category every X is in the closure of V restricted to S under summands, shifts and at most d−2 cones. This category equals D_sg(S). Taking S=k[x₁,…,xₙ]/(x₁²,…,xₙ²) yields c.gldim R=n+1 for n≥1 by the complete-intersection lower bound and the unchanged Loewy length. In particular the corner global dimension is unbounded for split commutative local algebras of each fixed socle dimension t≥2: take dim T=t−1.
