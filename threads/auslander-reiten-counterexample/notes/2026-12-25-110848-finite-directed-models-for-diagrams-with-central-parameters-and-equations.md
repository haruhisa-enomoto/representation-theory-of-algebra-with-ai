# A finite directed model for diagrams with central parameters and equations

Date: 2026-12-25T11:08:48+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This gives a way of using the [missing-predecessor theorem](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md)
without proving a normal form or a diagonal resolution for the
ordinary quotient by the relations. The price is retaining the
homotopies for the equations. We give details to distinguish
this from asserting that an equivalence on ordinary solutions
automatically works on the required derived categories.

## The input

Work over a field k. Use the enhanced derived category of
complexes of S=k[z₁,…,z_n]-modules. Form diagrams with

* finitely many vertices and arrows, allowing loops and cycles,
* finitely many parallel-path equations with polynomial coefficients
  in S, each with a **chosen homotopy** between its two sides.

Use sums of paths, including constants. Require also, if desired,
that specified matrices of paths be equivalences. The category
consists of diagrams in the derived category with all coherences
for morphisms, using the stable infinity category or equivalently
the enhanced category of complexes. The homotopies are part of
the data. There are no further relations among them.

**Theorem.** This category is a localization at perfect tests
of a finite directed nonpositive dg category with scalar vertices.
With ordinary arrows and central variables of weight one and
maximum word weight l among the equations (including coefficient
degrees), one may take 1+n+max(2,l) layers of the vertices.
Further open conditions expressed using compositions, sums and
inverses of already invertible matrices are also perfect tests.
A diagram is proper in the finite model if its vertex complexes
have finite total k-cohomology.

## 1. Checking the diagram interpretation

Let R be the dg path algebra over S with the given arrows in
degree zero and a free degree −1 arrow θ_f for each defect f
of the equations, dθ_f=f. Start without the invertibility tests.
Then D(R) for left modules is the category of diagrams just
described. We recall the verification.

A dg module gives complexes and the specified arrows and homotopies.
Conversely take homotopically projective S-models at the vertices.
Maps can be represented by chain maps, and paths between composites
by degree −1 homotopies with the prescribed differential. This
represents any object up to equivalence since the choices of
homotopies are independent. In making this comparison one can take
the diagram category first as the category of objects with arrows
(the pullback of arrow categories over their endpoints), then take
the homotopy equalizer of the two evaluations at each equation,
relative to the fixed endpoints. The latter means choosing paths
in the mapping spaces, without adding any automorphism at a vertex.

Here is a check on the full mapping complexes. For representations
X,Y take the three lists of complexes of S-maps

    vertex maps,      maps along arrows,      maps along equations,

each entry using X at the tail and Y at the head. Use their
total with shifts 0,−1,−2 respectively, and use derived S-maps.
For arrows this is the fibre of the difference of the two
composites from the vertex maps. For a relation one takes the
further fibre imposing compatibility of the two paths. The
boundary of the required homotopy square is the difference of
the two vertex maps composed with the given θ's, corrected by
the path obtained from the arrow homotopies. On a word the
latter is the sum of insertions in its successive slots, with
Y on the left and X on the right. This follows by pasting the
squares for successive arrows. These are mapping fibres in
complexes, so include all higher maps.

Equivalently, this is exactly the comparison from the free
relative diagonal resolution. Write E for the vertex algebra
over S. The multiplication R⊗_E R→R has kernel freely generated
as a graded bimodule relative to the vertices by the formal
differentials ∂a, ∂θ_f of the letters. Indeed cutting any word
at successive positions gives an interval of cuts, with the
successive differences a basis of the kernel. The differential
on these symbols has d∂θ_f=∂f by the Leibniz rule. Taking the
cone of inclusion resolves R. Tensor with X and map to Y. For
vertexwise homotopically projective X this computes derived maps,
since the terms are induced from such complexes with the arrow
symbols preceding the relation symbols. The cut differences
give precisely the two composites, and ∂f gives the insertions
above. In this model restriction of a map to the vertices and
its coherences evaluates on the vertex, marked arrow and marked
relation generators respectively: the differential of each
generator is the boundary of the corresponding coherence.
Thus the comparison is fully faithful. The same calculation
works with the additional internal grading used below.

In particular natural operations on these diagrams can be made
directly with sums, fibres, splittings and compositions in the
enhanced S-module category. Inverses of equivalences carry
contractible coherent choices. Pulling back a path along an
equivalence of mapping spaces gives a path with the same
coherences. These operations can equally be applied to diagrams
of diagrams, so equivalences obtained this way include their
action on higher maps. A k-linear equivalence of the resulting
module localizations is represented by a derived bimodule:
compose with extension and restriction for the localizations
and evaluate on the free module with its commuting right action.
The comparison with tensor then follows on free sums, cones
and their geometric realizations by the free bar resolution.
Here restrictions preserve sums since the tests are perfect.

## 2. Finite layers

Give θ_f weight m_f=max(1,weight of f). Put l₀=max(2,l).
Introduce a central homogenizing letter t of weight one and
put S'=k[t,z₁,…,z_n]. Let H be the free graded dg path algebra
over S' with dθ_f the homogenization to weight m_f using t.
This is a Rees algebra for the indicated weights. Its graded
module basis over S' consists of all words including the θ's.
The weight grading is separate from cohomological degree.

We need a resolution of H as a graded dg bimodule relative to
k[t], with vertex-pair cells generated at weights from 0 through
h=n+l₀. First use the cut resolution of §1 over S'. Its three
successive pieces have cells

    H e_j ⊗_{S'} e_i H

in generator weights 0,1,m_f, with cochain shifts. Resolve each
such cell over k[t] by the Koszul complex on the n differences
of the central variables in H e_j ⊗_{k[t]} e_i H. Generator
weights increase by at most n. This is a resolution: over
S'⊗_{k[t]}S' the differences are independent polynomial variables
after a change of coordinates. The two word factors are graded
free over the coefficient rings and their internal differentials
commute with the differences. Exactness follows by the finite
Koszul direction, or weight by weight, where all complexes
are bounded. Reassemble the pieces by cones. The connecting
maps lift as weight-zero chain maps since the resolved sources
are finite filtered sums of shifted free dg vertex pairs over
k[t]. This proves the resolution assertion. As right H-modules
the pair cells are homotopically flat: the other factor is
filtered free over k[t] by words with increasing numbers of θ's.
The same argument applies on the left.

Use the finite category B with objects (i,a), 0≤a≤h and
morphisms from (i,a) to (j,b) given by e_j H_{b−a} e_i, zero
in negative weight. All positive weights have finite-dimensional
pieces. B is directed, nonpositive, with scalar diagonal.
Repetition places an R-module complex on these layers with
the t links identity. For M in D(R) tensor the preceding
resolution over H with M[t], which repeats it in every
nonnegative weight. Keep weights 0 through h. A free pair at
weight a gives exactly the B-projective at (j,a) with
coefficient e_i M, since M[t] is free over k[t] as a graded
complex. This is a finite filtered resolution of repetition.
The left adjoint to repetition sends these projectives to
R e_j. On the attaching maps the result is specialization
t=1: a free pair map uses words on the two sides and the
right word acts on M, with t acting by the identity. Each
generating weight was retained. The specialized resolution
is the diagonal resolution over k of R, since all terms and
H are homotopically flat over k[t]. Hence the counit is
invertible.

The image consists of the objects with invertible t links on
cohomology. In the heart identify all copies by those links.
The layer-one arrows and z's then agree by the two-step
squares. The commuting relations hold, and the homogenized
defects vanish by the θ differentials. Conversely these are
exactly the ordinary H⁰R actions. Indeed the degree-zero
generators and their products generate the heart algebra,
and boundaries impose the displayed defects. For arbitrary
objects use truncation triangles and the homotopy limits
and colimits of truncations, as in [the ordinary layer proof](2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md#why-the-finite-directed-algebra-suffices).
Products and sums are preserved by repetition and detected at
the vertices. Thus no boundedness is required.

Finally the t links and matrices of arrows are tested by cones
of maps of finite projectives. After inverting the links we
can test a matrix of arbitrary path expressions on cohomology
by introducing successive intermediate variables. Each new
defining row solves for one variable using a link, an identity
or a matrix already required invertible. Elimination gives
precisely the stated test. These perfect tests generate the
localization kernel by successively killing maps from all their
shifts as in the [finite lifting argument](2026-12-25-005643-bounded-degrees-in-the-lift-and-one-number-of-simples.md#1-lifting-a-cone-without-accumulating-degrees-along-a-denominator).
In particular the equivalences here have the meaning required
for the missing-predecessor construction.
