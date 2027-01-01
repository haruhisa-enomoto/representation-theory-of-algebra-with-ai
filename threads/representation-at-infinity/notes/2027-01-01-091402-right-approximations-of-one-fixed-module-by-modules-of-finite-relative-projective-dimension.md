# Right approximations of one fixed module by modules of finite relative projective dimension

Date: 2027-01-01T09:14:02+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

For a finite generator G write 𝒫_G for the full subcategory
of modules admitting a finite resolution by add G which
remains exact under Hom(G,−). Write 𝒫(B) for the ordinary
finite-pd subcategory of finite right B-modules.

**Theorem.** Over any fixed field take one of the following
fixed algebras A.

* Any wild finite acyclic quiver algebra.
* Any split radical-square-zero quiver algebra with a wild
  separated component.
* The symmetric commutative algebra of dimension five in
  [the fixed-module theorem](2027-01-01-090351-finite-relative-projective-dimension-of-one-fixed-module-is-undecidable.md).

There is a fixed absolutely indecomposable A-module X
such that the following questions, with a basic finite
generator-cogenerator G as input, are undecidable.

1. Does X have a right 𝒫_G approximation?
2. Is 𝒫_G contravariantly finite?

One can take X exceptional in the acyclic case and use the
same fixed number of summands as in the
[acyclic](2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md)
and [separated](2027-01-01-091035-the-decision-dichotomy-at-radical-square-zero-and-a-finitistic-bound-for-split-extensions.md)
dichotomies. We also get undecidability of **ordinary**
right 𝒫(B) approximation of DB for connected split basic B
with 36 simples and radical tenth power zero. Equivalently
one can ask if a single finite-pd B-module cogenerates
𝒫(B). For these reductions the answers are affirmative on
halting and negative otherwise, with integral inputs over
every field simultaneously.

## Repeating every edge

Start with the
[36-simple construction](2027-01-01-090046-undecidability-on-thirty-six-simples-with-graded-cartan-inverse-of-degree-at-most-fifteen.md)
of /root. Change just the square-zero ideal by using **two**
copies of it. Thus write B=C⋉(I⊕I), with C of global
dimension at most seven. The global dimension is still
finite on halting and the right little finitistic dimension
still infinite otherwise. Indeed every derived edge product
of length j is replaced by 2ʲ copies. This leaves the
vanishing, highest nonzero degree, test complexes and
truncations in §§2,4 there unchanged. It also preserves
the radical bound, vertex count and connectedness.

We need a stronger conclusion at the **last** Betti
number than growth in the middle of a long resolution.
For every finite module Z let βₙ(Z) denote the number of
indecomposable summands in its nth minimal projective term,
counting multiplicity. We have

    2ʳ divides βₙ(Z)       for n≥8r+1,    r≥1.                     (1)

This follows from
[the stable range calculation, §5](2027-01-01-083838-all-four-finitistic-dimensions-infinite-with-zero-positive-hochschild-homology.md#a-lower-bound-at-every-high-resolution-degree)
of /root/singularity. Here are the details. Use homological
degrees and put

    J=I⊕I,     S=B/rad B=C/rad C,     L=Z⊗ᴸ_B C,
    D_j=L⊗ᴸ_C J^{⊗ᴸ_C j}⊗ᴸ_C S.

From J→B→C obtain the triangle L⊗ᴸ_C J→Z|_C→L→
over C. Tensoring with j more J factors and S gives
D_{j+1} and D_j on the two sides of a complex with
homology in degrees 0 through 7(j+1). Thus

    Hₙ(D₀) ≅ H_{n−r}(D_r)          if n≥8r+1.

Indeed n−j≥7(j+1)+2 at each of j=0,…,r−1. The left
dimension is βₙ(Z) by minimality and split basicness.
The right side has the indicated multiplicity since
all r factors are doubled. This proves (1). For example
there cannot be modules with a fixed nonzero Betti
number recurring at unbounded positions, even if it is
always the last Betti number.

## The ordinary obstruction

For any finite-dimensional B, a right 𝒫(B) approximation
of DB exists if and only if there is T in 𝒫(B) such that
every member of 𝒫(B) embeds in some finite sum of copies of T.
Indeed embeddings into sums of DB lift to sums of the
approximation by factoring each coordinate. Conversely,
given T, take the evaluation by a basis of Hom(T,DB). Any
map to DB from a submodule of a sum of T extends to that
sum by injectivity.

Suppose the program does not halt, but such a T exists
with pd T=d. Choose Z₀ of finite projective dimension m>d
using the infinite right little dimension. Repeatedly take

    0 → Zⱼ → T^{aⱼ} → Zⱼ₊₁ → 0.

Each cokernel again has finite projective dimension.
The connecting maps for Ext into S give isomorphisms

    Ext_B^{m+j}(Zⱼ,S) ≅ Ext_B^{m+j+1}(Zⱼ₊₁,S).

Their dimensions are the Betti numbers, so this contradicts
(1) since βₘ(Z₀)>0. This proves failure of the approximation.
On halting the subcategory is the whole module category.

## Transfer to a fixed X

Use the right B-module realization in the proofs cited
in the theorem, with the modified B. We recall exactly
what is used. In the hereditary case B occurs as the
endomorphism ring of a module M. The generator-cogenerator
adds all projectives and injectives. In the other cases
first work on separated diagrams. Then B is the diagram
endomorphism algebra of M and we include all the indicated
source projectives and sink injectives in the diagrams,
together with the simples over A, and also A itself in
the symmetric case. Write FZ=Z⊗_B M, in the latter cases
also assembling the resulting diagram into an A-module.
The realization calculations give

    Z∈𝒫(B)   ⇒   FZ∈𝒫_G.

On the chosen component of the hereditary or separated
quiver use the functor Φ=Hom(M,−), in that diagram category.
The fixed test X there satisfies

    Φ X ≅ (DB)^t           for t>0,                                (2)

by (3) of the acyclic proof or (4) of the fixed-module
proof. We also use X for its assembled module as appropriate.

Suppose Y→X is a right 𝒫_G approximation. In the hereditary
case remove the injective summands of Y, which have no maps
to X. Keep only its part on the chosen component and call
the result Y₀. Then Φ Y₀ has finite B-projective dimension.
Indeed Hom(G,Y₀) has finite projective dimension over End G
and its component at the injectives vanishes. Its projective
resolution therefore restricts at M to a projective
B-resolution by the triangular form.

For the diagram cases first remove the simple summands
of Y and, in the symmetric case, its projective summands.
All remaining summands are diagram modules. In the symmetric
case this uses that a nonzero action of the socle on a
module gives an embedded copy of the regular module, by
essentiality of the simple socle, which then splits off.
Remove the injective diagram summands too and write Y₀ for
the remaining diagram on the chosen component. The same
conclusion holds. Indeed Hom(G,Y₀) modulo maps through
the simples has finite projective dimension over the
endomorphism algebra modulo those labels, since its
kernel is projective and inflation preserves Ext. In
the symmetric case restrict further to the diagram
idempotent, which preserves projectives. The resulting
diagram Hom module vanishes on the injective labels,
so the triangular argument gives Φ Y₀∈𝒫(B).

Now given Z∈𝒫(B), any B-map Z→Φ X corresponds by
adjunction to a diagram map FZ→X. It lifts to an
A-map by taking the diagonal blocks in the two diagram
layers, or is already such a map in the hereditary
case. Factor through Y and pass back to diagrams.
Composites through the simples disappear, and those
through the regular summand in the symmetric case also
factor through the simple, since the incoming image
lies in its radical. Injective diagram summands have
zero maps to X. Consequently the original map factors
through Φ Y₀→Φ X. This gives a right 𝒫(B) approximation
of (2), hence of DB by taking a direct summand. This
is impossible on a nonhalting input. On halting the
global dimension of End G is finite and 𝒫_G consists
of all the modules. This proves the theorem.
