# Prescribing the middle extensions on a fixed Serre subcategory

Date: 2026-12-16T19:57:09+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [five-level example](2026-12-12-gorenstein-symmetry-simplified-proof.md)
over any field. Keep the ordinary A, its embedding F and its
twist Φ on 𝓗 fixed. There are n=17 labels. Between the first
two vertices p,o there are r=n+1 independent arrows, one common
arrow per label and one extra on label o. Put α₀ equal to the
sum of the common arrows and complete to a basis α₀,…,α_n.
Let 𝓡 consist of modules supported on these two vertices with
α₀ invertible. It identifies with finite-dimensional modules
over k⟨x₁,…,x_n⟩ by using α₀ to identify the two spaces.
This is a Serre subcategory of a **single semistable phase**
in the union by [the stability argument](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md#4-stable-objects-from-the-finite-stages).
The linear change of arrow basis on the two-vertex category
does not affect the proof there.

For any square matrix P over

    k⟨y₁,…,y_n⟩ ⊗ₖ k⟨x₁,…,x_n⟩ᵒᵖ

and any X,Y in 𝓡 let P(Y,X) act on copies of Homₖ(X_p,Y_p)
by u⊗vᵒᵖ acting as a↦u(Y)a v(X).

**Theorem.** There is a degree-three fully faithful lift of
F in which, naturally for all X,Y in 𝓡,

    Hom(X,Y[2]) ≃ ker P(Y,X),          Hom(X,Y[3]) ≃ coker P(Y,X).      (1)

The same formulas hold in the triangulated union and on every
simultaneous translate. In the resulting large-shift ordinary
examples R, for the [finite-global-dimension resolution](2026-12-16-140631-gluing-along-the-singularity-category-recovers-an-ordinary-endomorphism-algebra.md)
Λ=End_R(R⊕M)ᵒᵖ one has A=Λ/ΛeΛ and

    Ext²_Λ(X,Y) ≃ ker P(Y,X),          Ext³_Λ(X,Y) ≃ coker P(Y,X).       (2)

Here X,Y are **ordinary modules** over that quotient. Also
D Ext^d_Λ(X,Λ)≃F X, R=eΛe has finite left and infinite right
regular dimension, and d can be taken arbitrarily large.
For any finite collection of choices of P one may take the
same Euler form of the degree-three lift for all of them and
the same d. This does not assert that R or Λ is unchanged.

Thus already on the stable objects of dimension (1,1) in this
chart, any closed subscheme of 𝔸ⁿ×𝔸ⁿ can occur as the locus
of maximum possible middle extension dimensions for a specified
size of P, in the determinantal scheme structure. For equations
f₁,…,f_h use any lifts of the polynomials to the tensor algebra
above and use them as the first row of an h-by-h matrix with
the other entries zero. The locus of dimension h in each
of (1)–(2) is defined by all entries, retaining nilpotents.
This uses the determinantal structure on the affine chart.
The affine coordinates
are the scalar values of the arrows after α₀ has been set to 1.

In particular the discrete Euler data and the whole filtered
abelian category with its action do not determine even which
pairs on this chart have nonzero third extensions in the lift.

## 1. Fixing the Euler form and the two lower terms

Use [Part 2](2026-12-12-gorenstein-symmetry-simplified-proof.md#part-2-comparison-after-reduction-to-degree-zero)
of the simplified proof with its displayed presentation.
Write Q₂,Q₁,Q₀ for the relation, arrow and vertex projectives.
No displayed relation has both ends among p,o. Thus on these
two vertices the count matrix α of Q₀−Q₁+Q₂ restricts to

    [ 1   −r ].
    [ 0    1 ]

We use row for input and column for output. Fix an invariant
matrix χ₀ restricting here to

    [ 1     −r ].
    [ r+1   −r ]

To see this, write l for the ones column off p and z for
the common multiplicities there, with z_o=z_t=1. Set

    χ₀ = [ 1         −r lᵗ ],
         [ (r+1)l       D  ]

with D symmetric, D_{oo}=−r and Dz=−l. One can set all other
entries away from the t row and column to zero, then solve
for the t row and column, ending with the diagonal. Direct
multiplication gives Tᵗχ₀T=χ₀ for the vertex matrix T.

Use [the block elimination of Part 3](2026-12-12-gorenstein-symmetry-simplified-proof.md#part-3-removing-the-discrepancy-by-two-extra-degrees)
in the notation of that proof, writing I for its submodule of
identities and J for the alternating form
b(X)p(Y)−p(X)b(Y). Use the positive and negative lists of
α−χ₀ for W₀,H₀. On p,o these are

    W₀ : r+1 copies of [o,o],       H₀ : r+1 copies of [o,p],

where the brackets denote projective symbols here. In the
upper left block W₀→H₀⊕I put a map D₀₀ from the first list
to the second by α₀ in the output, and zero elsewhere.

This variation of the original zero block is allowed.
Indeed after substitution the upper left entry of the
Schur complement becomes ΓD₀₀−A₁ P_c⁻¹ B₁, with P_c the
invertible common block. As before A₁ is a split injection
and B₁ surjects onto ΓH₀⊕U⊕I. Hence one may prescribe
the difference arbitrarily by lifting from the projective
ΓW₀. Prescribe D₀₀ on the retained lists and the complement
isomorphism as in Part 3. The counts match by invariance of
χ₀. The other two prescribed entries are unchanged. The Euler
matrix after adjoining B pure lists is χ₀+BJ.

## 2. An arbitrary matrix in the restriction

Use the common positions of [the path prescriptions](2026-12-12-gorenstein-symmetry-simplified-proof.md#the-paths-needed-in-part-3).
Let u be the common position physically at o, and v the
exchanged position. Thus g_u restricts to α₀, g_{v,o} to the
extra arrow, and these positions account for all arrows to o.
Here g_{y,i} denotes a path reading just label i at position y,
g_y their sum. The positions v on label t and the original
common t position account for all coordinates physically at t.

In the pure block of Part 3 all terms involving the extra path
E disappear on restriction to p,o since E ends at c on the line.
The terms that can survive are in its matrix C of tensors of
paths. We show how to realize **any** N-by-N tensor matrix on
the r arrows on a fixed N of the B copies, with α₀⊗α₀ on
each remaining copy and no cross terms on restriction. A tensor
γ⊗δ acts on coefficients by a↦γ(Y)a δ(X). Transpose copy
labels if necessary to write the Hom map in column convention.

In addition to the original seven positions (including v)
reserve u and two more positions w,w′ physically at c,
disjoint from the sixteen feedback positions. This is possible
with the original large multiplicity. Keep the exchanges on
the sixteen and on the remaining h≥1 positions separately.
Use B divisible by 16 and h.

On the ordinary copies use identity tensors on the ten
positions with just the following extra term per copy,

    −(g_{v,o}−g_{w,o}) ⊗ (g_{v,o}−g_{w,o}).

In ΓC this simply exchanges v,w at the pair of old labels
(o,o), and does nothing to the other pairs. In particular it
does not affect any physical t position, and it removes the
extra-arrow square on restriction, leaving just α₀⊗α₀.

On the N distinguished copies replace the whole block at
u,v,w,w′ by a matrix on the first two and last two positions
of the form

           [ D   1 ].
           [ 1   0 ]

Here D uses precisely the prescribed tensors of the r arrows
to o, each available as g_{u,i} or g_{v,o}. In ΓC these give
a block D on u,v on each old label pair, with the indicated
identity cross blocks given by g_u⊗g_w, g_w⊗g_u and likewise
v,w′. This matrix is invertible independently of D. All cross
blocks disappear on restriction. Use **only ordinary copies**
for the finite sets needed for A₁,B₁ and the perturbation
in the seven positions of Part 3. Those paths go through x
at c with endpoints at c or physically at t. They leave the
restriction unchanged. Their inverse entries are unchanged
too, since they meet v only at physical t, and never meet
the exchange at (o,o). One may always include intermediate
scalar steps at x at both ends.

For the last Schur entry the two b positions are unchanged.
One still has to write C+diag(E⊗E) as a sum of tensors of
the form γ_column⊗δ_row in Part 3. The term count is at most

    12 B + B/16 + B/h + O(1).

Indeed the ten identity positions, the one correction and
E use at most twelve per copy. Each full exchange group
costs one. All distinguished entries and perturbation terms
are fixed before B is increased. This fits into 16B for large
B, with every tensor using permitted paths. The same l,r
prescriptions and elimination now reproduce the full matrix.
Here the letters l,r of the prescription are unrelated to
the counts above. This produces a periodic partial diagonal
and hence the lift by [the realization theorem](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md).
No feedback along the extra path survives on our two vertices.

## 3. Reading the maps

On modules supported on p,o the off-diagonal couplings through
the t symbols disappear. The W₀,H₀ part of Hom is the map

    Homₖ(X_o,Y_p) → Homₖ(X_o,Y_o),                a ↦ α₀(Y)a

on r+1 copies. It is invertible in 𝓡. The terms from Q₂
vanish, and H maps to zero in degree one on chains.
The pure part of Hom is the prescribed matrix from
Homₖ(X_o,Y_p)ᴺ to Homₖ(X_p,Y_o)ᴺ and additional copies
with α₀ on both sides. The latter are invertible on 𝓡.
Thus any square matrix whose entries are sums of constant
terms, left operators, right operators and products of one
of each is realized in precisely degrees two and three.

For general P use the elementary linearization trick. To
replace a product UV add an identity block and put U and −V
in the off-diagonal positions, subtracting UV in the old
position. The Schur complement recovers the old matrix.
Do this one monomial at a time, splitting a word of positive
length ≥2 into shorter words. The sum over monomials of their
length minus one, counting only nonconstant terms, decreases
at each step. Equivalently all operations take place over the
free tensor product algebra in the statement before evaluation.
They preserve the two-term complex up to contractible summands,
naturally on arbitrary inputs and over commutative base rings.
This proves (1) and the assertion about determinantal schemes.

The identification with Ext over Λ uses the [corner calculation](2026-12-16-141033-two-finite-tests-on-the-vertices-of-an-algebra-of-finite-global-dimension.md)
and [the two summands of the mapping complex](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md).
The subcategory supported on the omitted vertices is the
finite-total category of the tensor algebra used in the
construction. The second summand on the zero-action modules
starts in degree d−3. Use d sufficiently large, at least 7.
The first summand gives (1), which proves (2). All size and
shift requirements for finitely many P can be met at once.
