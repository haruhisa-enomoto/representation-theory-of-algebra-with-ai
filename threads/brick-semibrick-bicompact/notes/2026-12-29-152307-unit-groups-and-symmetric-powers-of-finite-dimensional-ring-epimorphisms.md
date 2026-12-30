# Unit groups and symmetric powers of finite-dimensional ring epimorphisms

Date: 2026-12-29T15:23:07+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Let B→S be a unital ring epimorphism of finite-dimensional
complex algebras and suppose B is E-finite. All group
representations are finite-dimensional and rational. Use
the [determinant degree of the semibrick theorem](2026-12-29-152307-invariant-subspaces-in-all-tensor-constructions-on-a-semibrick.md)
at an integral g at which the simple S-modules X_i are stable
of weight zero over B. They are a semibrick by fullness, so
there is such a g.

For **any** representation V of S^×, every B^×-subrepresentation
W has degree at most zero. Equality holds precisely for the
S^×-subrepresentations. In particular restriction from S^× to
B^× is fully faithful and B^×→S^× is an epimorphism of linear
algebraic groups. Moreover for every m≥1,

    (B^{⊗m})^{𝔖_m} → (S^{⊗m})^{𝔖_m}

is a ring epimorphism. No E-finiteness of the invariant
algebras is assumed.

## The first unipotent layer

Put J=rad S, H=S^× and G=∏ GL(X_i). Choose a splitting of the
semisimple quotient of S, identifying H with the semidirect
product of 1+J by G. Write ρ for the given homomorphism on
units and g_b for the image of ρ(b) in G. Let

    L=J/[J,J]

as a vector space, with conjugation action of G. The map
1+J→L given by log modulo commutators is the additive
abelianization for maps to vector groups. Indeed the finite
exponential and logarithm are inverse, products correspond
to addition modulo brackets and a homomorphism to a vector
group must restrict to its derivative on every one-parameter
subgroup exp(t x).

We claim the following. If W is an irreducible representation
of G, p:L→W is G-linear and w∈W satisfies

    p(log(ρ(b) g_b⁻¹)) = w − g_b w       for all b∈B^×,            (1)

then p=0.

For the trivial W, p kills [S,J] since it is invariant under
the chosen semisimple part and kills [J,J]. It therefore
extends by zero on that part to a trace functional on S.
Differentiating (1) shows that the trace vanishes on the
image of B. The map B/[B,B]→S/[S,S] is surjective by the
[trace theorem for full exact embeddings](2026-12-22-042916-cocenters-of-exact-abelian-images-and-a-finite-test-over-every-field.md).
Here the projective trace for ordinary restriction is the
given map on cocenters by using the regular right S-module.
This proves the claim in that case.

For a nontrivial W any such p factors through J/J². In fact
the image of J² in L has trivial G-action, since for any
a∈S and x,y∈J,

    [a,xy]=[ax,y]+[ya,x].

The right side belongs to [J,J], giving the assertion by
connectedness. As a bimodule over S/J, J/J² is a sum of
matrix blocks Hom(X_j,X_i). Under G they are irreducible
for i≠j, and for i=j they split as the scalar part and
the irreducible traceless part when the latter is nonzero.
These nontrivial types are pairwise distinct. Consequently
a nonzero p gives a nonzero bimodule map

    h:J/J² → Hom(X_j,X_i),

with p equal to h or its traceless projection, up to the
identification of W with the given type. This follows by
using the same linear combination of the copies of the
whole matrix block.

Write h also for the linear function on S obtained by
projection along the semisimple part and reduction modulo J².
It is the off-diagonal block of an extension of X_j by X_i
over S, nonsplit since h is nonzero on J. On B, equation (1)
gives, writing b_i for the matrix on X_i,

    h(ρ(b)) = w b_j − b_i w

in the off-diagonal case. In the traceless case the equality
holds up to a multiple of b_i, since (1) first projects
h(ρ(b)) b_i⁻¹ onto the traceless matrices. The scalar error
is zero as well. Indeed the difference on the two sides is
linear on B and is pointwise proportional to b_i on the
units. The exterior product therefore vanishes everywhere.
The image of B on X_i has dimension at least two since X_i
is a brick of dimension at least two. For two linear maps
with pointwise vanishing exterior product, one of rank at
least two, the other is a constant multiple of the first.
This follows by adding two inputs with independent images
and then comparing any further input to these two. At 1 the
error vanishes, so the constant is zero.

Thus the extension splits over B. Fullness of restriction
gives a splitting over S, a contradiction. This proves (1)'s
claim.

## Fixed vectors

Every B^×-fixed vector in an H-representation is H-fixed.
Use a finite H-stable filtration with irreducible G-factors,
on which the radical group acts trivially. Such filtrations
exist by the fixed-vector theorem for unipotent groups and
normality of 1+J. Induct on length, taking a simple submodule
W. In the quotient the assertion holds by induction. For the
given vector v we can therefore choose a G-fixed lift v₀ of
its quotient by complete reducibility in characteristic zero.
Write v=v₀+w with w∈W. Then

    u ↦ u v₀−v₀,        u∈1+J,

is an additive homomorphism into W, equivariant for G. It is
p∘log for p as in (1). The equation there follows from the
B^×-invariance of v, so p=0. Now w is B^×-fixed and therefore
G-fixed by the semibrick theorem. This gives the induction.

For a B^×-stable line in any representation, project it into
the first nonzero factor of a filtration of the same kind.
The semibrick theorem gives nonpositive degree. If the degree
is zero its image is a G-line, so its character comes from G.
Twist by the inverse character and use the fixed-vector result.
This shows that the original line is H-stable. Apply this to
the determinant line of W⊆V in an exterior power. Invariance
of the line is equivalent to invariance of the subspace.
Every H-stable line has degree zero by the characters of G,
as wanted.

Fullness follows on graphs, or by using fixed vectors in a
Hom space. For the last assertion restrict arbitrary modules
over the symmetric tensor algebra of degree m on S to S^×
by s↦s^{⊗m}. An intertwiner on the B-side intertwines all
units of S by fullness, hence the entire algebra by the
spanning assertion of the semibrick theorem. This is the
criterion for a ring epimorphism. It suffices here to use
finite modules, since the maps S→S⊗_B S used in the usual
criterion, with the invariant algebras substituted, are
between finite-dimensional modules.
