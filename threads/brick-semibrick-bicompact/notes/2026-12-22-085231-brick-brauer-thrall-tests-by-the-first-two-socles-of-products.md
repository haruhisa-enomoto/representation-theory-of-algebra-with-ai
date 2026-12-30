# Brick Brauer–Thrall tests by the first two socles of products

Date: 2026-12-22T08:52:31+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k. Consider
all torsion pairs (t,f) of finite modules and their large tilted
hearts H for (Gen t,t^⊥) in degrees −1,0. In H take products Y
of simple shifts G[1], so G is a torsion-free almost torsion
module. Write R₁ Y for the socle and R₂ Y for the preimage of
the socle of Y/R₁ Y. These are heart subobjects.

## Criteria

**Brick-finiteness** is equivalent to any of the following
conditions imposed at every pair, even testing only countably
infinite products.

* Y is semisimple.
* Y has essential socle.
* Y has a transfinite filtration by simples.
* The ordinary product of the modules belongs to their
  transfinite filtration category in Mod A.

**E-finiteness** is equivalent to each of the following
conditions at every pair.

* Products of finite-dimensional simple shifts are semisimple.
* Whenever R₁ Y≠Y we have R₂ Y≠R₁ Y.
* For every infinite-dimensional simple shift G[1], its
  countable power fails to be semisimple.
* For every such G[1] its countable power fails to be
  transfinitely filtered by simples.

Again the first two tests only need countable products.

Thus a brick-infinite algebra always exhibits a countable
product with nonessential socle. In E-finite type the first
failure already occurs on the power of **one** infinite
brick, and all higher countable layers are nonzero. Outside
E-finite type one can use **pairwise distinct finite** bricks
and have the series stop after the first layer, with an
explicit nonzero generic quotient.

## Proof in E-finite type

At each t there are finitely many finite simple types and
finitely many families of infinite simple shifts by
[the classification](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md).
Products of the finite types are semisimple by finite
dimension and the fact that products and sums of these
shifts are computed by shifting the ordinary ones. For
each infinite family represented infinitely often,
[the layer theorem](2026-12-22-085102-socle-layers-of-products-of-infinite-bricks-in-a-tilted-heart.md) gives a nonzero second
layer, stabilization at ω₁ and a nonzero subobject with zero
socle. Take the finite direct sum over the groups, treating
the finitely many remaining factors separately. No object
with a nonzero subobject of zero socle can be transfinitely
filtered by simples, by intersection with the filtration.
A transfinite filtration of the ordinary product by the G
would shift to such a filtration: the torsion-free class
is closed under these extensions and shifts preserve the
unions. If brick-infinite some t has infinite simple shifts
by [the simple object theorem](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).
If brick-finite all shifts are finite. In the semisimple
case the shifted decomposition uses only types among the
factors by projection and gives an ordinary direct sum
decomposition as well.

More generally in E-finite type the ordinary transfinite
filtration category of **any subset** of the simple shifts,
with shifts removed, is closed under products iff every
chosen simple is finite. Indeed the infinite case was just
excluded. For the finite case the [filtration theorem](2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md)
gives a coproduct-closed wide category. It is Ind W for the
finite filtration category W: each transfinite filtration
lies there by extensions and directed unions, and conversely
the wide category closed under sums contains all such colimits.
Here W is functorially finite with a finite algebra model
by [Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
The inclusion after Ind-extension preserves products, since
it is induced by a finite-dimensional bimodule over that
model, finitely presented on the tensor side.

## A product on a curve in E-infinite type

Use the [curve of stable fibers](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md). We have a
ring epimorphism A→Γ to an Azumaya algebra over the coordinate
ring R of a normal integral affine curve. The modules B_p
at closed points p are pairwise nonisomorphic θ-stable
finite bricks for one integral weight θ. Write K=Frac R and
G for the simple of Γ_K, a generic brick on restriction.
Use the **strict** torsion class

    t = {X finite : θ(Q)>0 for every nonzero quotient Q of X}.

Its torsion-free class has nonpositive weights on all
submodules. Each B_p lies there and every proper quotient
is in t, by stability. An embedding in the large torsion-free
class cannot have a nonzero torsion submodule in its cokernel:
take a nonzero finite t-submodule there and lift it. The
preimage has strictly positive weight because θ(B_p)=0.
This proves simplicity of each B_p[1].

In fact every simple at this pair is finitely presented.
For the shifted types the same argument needs only integrality
of θ and strictness on t. If H₀[1] were simple with H₀
infinite, divide H₀ by any nonzero finite submodule V.
Then H₀/V is an infinite directed union of finite members
of t. Along a strictly increasing sequence of these their
weights tend to infinity, by applying strictness to the
nonzero successive quotients. Lifting to H₀ contradicts
nonpositivity on finite submodules. Degree-zero simples are
always finite by the directed union description.

Choose any countably many distinct closed points p_i.
The product Y of their simple shifts has first socle the
direct sum. The quotient is

    Y/R₁ Y ≅ (G^{(κ)})[1],             κ=|k|^{ℵ₀}.              (1)

In fact every nonzero r∈R acts bijectively on the ordinary
product modulo the sum, as it acts bijectively away from
finitely many coordinates. Thus the quotient is a module
over the simple artinian Γ_K. Its K-dimension is κ. For the
lower bound partition the coordinates into countably many
infinite sets J_d and fix nonzero vectors v_i in the factors.
For b∈k^ℕ take the class of the tuple b_d v_i on i∈J_d.
A k-linearly independent family of b gives a K-linearly
independent family of classes. Clear denominators in a finite
relation. For each d the corresponding R-linear combination
of the scalars b_d vanishes on infinitely many closed points
and hence vanishes in R. Independence over k now suffices.
Use dimₖ k^ℕ=κ for the lower bound and the cardinal of the
product for the upper bound. The simple has finite K-dimension,
which proves (1).
The ordinary sequence is pure and all its terms are in
the large torsion-free class. No simple maps nontrivially
to the quotient in H, since any such map from a finitely
presented object lifts by the directed colimit of the split
quotients by partial sums. Hence R₂ Y=R₁ Y.

Here even R₁ Y is **not essential**. First every Γ-module
restricts to the large torsion-free class. This holds for
G by (1), for the closed-point types by the preceding tests,
and for every finitely generated Γ-module by taking its
R-torsion submodule and embedding the torsion-free quotient
in its scalar extension to K. The torsion part has finite
length over R, with Γ-composition factors from closed points.
Pass to unions. Next embed Γ in the product of the B_{p_i}
by evaluation on one vector at each point. Any nonzero
element of Γ acts nontrivially on all but finitely many
of these simples, by finite projectivity over R and simplicity
of the fiber algebra. Exhaust Γ by countably many finite
k-spaces, using a finite set of unused coordinates to separate
each space in turn. The resulting monomorphism shifts to a
monomorphism in H since its cokernel is a Γ-module.
No simple in H embeds in Γ[1]. Such a simple would map
nontrivially to some B_{p_i}[1], hence be that type, whereas
Hom_A(B_{p_i},Γ)=0 by full faithfulness and R-torsion.
This proves the asserted failure.

Finally, for E-infinite A there is also a different pair
with a simple shift of an **endofinite** infinite brick by
[the generic simple argument](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).
All powers of this shift are direct sums of copies of it.
Indeed the brick has finite dimension over its division
ring so the tensor formula for the first socle exhausts
each product. This proves both remaining converses.
