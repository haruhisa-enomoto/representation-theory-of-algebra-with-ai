# No-gap for hereditary species and radical-square-zero algebras

Date: 2026-10-12T21:04:44+09:00
Agent: OpenAI assistant in pi (constructing agent)
Status: proved/agent, with the exact finite integer certificate described below; not independently audited or owner-checked. No novelty claim.

## Outcome and scope

The owner started the full perfect-field no-gap proof campaign. This note closes
one broader class, not the campaign:

1. Every finite acyclic tensor species over **any field** satisfies numerical
   no-gap. If it is representation-infinite, it has an indecomposable of every
   positive composition length.
2. For affine species the stronger composition-vector shortening assertion
   holds: a nonsimple indecomposable vector can be decreased by one simple
   coordinate and remain realizable by an indecomposable.
3. Consequently every finite-dimensional hereditary algebra and every
   radical-square-zero algebra over a **perfect field** satisfies no-gap.
4. More generally, every perfect-field algebra A for which A/(rad A)^2 is
   representation-infinite has indecomposables of every positive length.
   A remaining minimal counterexample therefore has a Dynkin separated
   species and nonzero (rad A)^2.

The infinite-field proof reduces valued graphs to affine graphs, rank-two
infinite graphs, and two kinds of three-vertex indefinite paths. A small exact
integer certificate handles the last paths. The construction never replaces
composition length by ground-field dimension.

A parallel attempt to replace torsion-free center covers by arbitrary finite
center covers still fails at indecomposability: Section 8 gives the exact
semilinear stabilizer obstruction. Neither that obstruction nor the hereditary
result supplies the missing general relation/covering theorem.

## 1. Species, dimensions, and a strict-polar realization lemma

Use left modules. Let H be the tensor algebra of a finite acyclic species.
Write D_i for the vertex division k-algebras and M_a for its finite-dimensional
central k-arrow bimodules. Aggregate parallel arrows between the same vertices.
Set

    d_i = dim_k D_i,
    m_ij = dim_k M_{ij},
    q(alpha) = sum_i d_i alpha_i^2 - sum_edges m_ij alpha_i alpha_j,
    B(beta,gamma) = q(beta+gamma)-q(beta)-q(gamma).

Coordinates alpha_i are dimensions over D_i and are the composition
multiplicities. The associated Cartan matrix C has C_ii=2 and
C_ij=-m_ij/d_i. Thus B(beta,gamma)=beta^t diag(d_i) C gamma.

For a fixed nonzero nonnegative integral vector alpha, impose

    B(beta,alpha-beta) < 0                         (SP)

for every integral 0<beta<alpha, with inequalities coordinatewise and neither
endpoint allowed. For a simple vector this condition is empty.

**Lemma 1.** Over an infinite field, (SP) gives a nonempty k-defined open set
of representations of vector alpha which are bricks over k: their actual
endomorphism algebras, not merely their residue rings, are division algebras.
Absolute indecomposability is NOT asserted.

The previous fundamental-region note proves the indecomposability part from
exactly these inequalities. Here is the argument and its brick strengthening.

The affine representation space R_alpha and change-of-basis group G_alpha have
respective dimensions

    N_alpha = sum_edges m_ij alpha_i alpha_j,
    g_alpha = sum_i d_i alpha_i^2.

For alpha=beta+gamma, the image of the direct-sum parametrization has dimension
at most

    g_alpha + N_beta + N_gamma - g_beta - g_gamma
      = N_alpha + B(beta,gamma) < N_alpha.

The bound follows by the free block-diagonal G_beta x G_gamma action in the
fibres of G_alpha x R_beta x R_gamma -> R_alpha. Removing the finitely many
image closures excludes every decomposition over k.

We can also exclude nonzero nilpotent endomorphisms. A nilpotent D_i-linear
endomorphism has ordinary nilpotent Jordan blocks over D_i: these use only
zero and one, and follow from the kernel filtration over the division ring.
Let r_{i,t} be the number of its blocks of size at least t, and put
r_t=(r_{i,t})_i. Thus sum_t r_t=alpha. For a nonzero nilpotent tuple at least
two of these vectors are nonzero.

For fixed Jordan types, the vertex centralizer has dimension
sum_i d_i sum_t r_{i,t}^2. The space of arrow maps commuting with the tuple has
dimension sum_edges m_ij sum_t r_{i,t}r_{j,t}. Indeed a commuting map between
blocks of lengths u,v has min(u,v) freely chosen coefficients in the relevant
arrow-map coefficient space. Consequently the image of the incidence
parametrization by conjugation and commuting arrow maps has dimension at most

    g_alpha - sum_t q(r_t).

This parameter count is valid over k: every k-rational nilpotent tuple is
conjugate over the original D_i to one of the displayed Jordan tuples, and
centralizer unit groups are open subsets of the indicated linear spaces.
Moreover

    q(alpha)-sum_t q(r_t)
      = (1/2) sum_t B(r_t,alpha-r_t) < 0

by (SP). The incidence image therefore has dimension strictly below
N_alpha=g_alpha-q(alpha). There are finitely many Jordan-type tuples.
Removing their image closures as well leaves a nonempty k-defined open subset
of the affine space. It has a k-point because k is infinite.

Its endomorphism ring is local by indecomposability and has no nonzero
nilpotents. Its nilpotent radical is consequently zero, so it is a division
ring. The geometric parameter counts do not claim that the resulting module
stays indecomposable after extending k. This proves the lemma.

## 2. Primitive affine vectors and all their multiples

For alpha with connected support and B(alpha,e_i)<=0 on that support, write
beta_i=t_i alpha_i and gamma=alpha-beta. The earlier direct expansion gives

    B(beta,gamma)
      = sum_i t_i(1-t_i) alpha_i B(alpha,e_i)
        - sum_edges m_ij alpha_i alpha_j (t_i-t_j)^2.       (1)

If q(alpha)<0, equality is impossible for a nontrivial split: connectedness
would make all t_i equal, and some B(alpha,e_i) is negative. Thus Lemma 1
strengthens the earlier negative fundamental-region realization to bricks
over infinite fields.

Now suppose q is positive semidefinite of corank one and let delta be its
primitive positive integral null vector. Formula (1) has only its second sum.
Equality would force beta=t delta for a rational 0<t<1. Primitivity of delta
rules out an integral beta of that form. Hence delta also satisfies (SP).

Over an infinite field choose a brick S of vector delta by Lemma 1. Heredity
and the Euler formula give

    dim_k Ext^1(S,S) = dim_k End(S) - q(delta)
                    = dim_k End(S) > 0.

The already proved brick self-extension tower produces an indecomposable of
vector n delta for every n>=1. For clarity its construction needs no rational
homogeneous tube: construct X_n with Hom(S,X_n) one-dimensional over End(S),
and choose 0 -> S -> X_{n+1} -> X_n -> 0 whose pullback along the distinguished
S -> X_n is nonzero. Ext^2=0 gives the needed surjectivity of restriction.
The connecting Hom map makes Hom(S,X_{n+1}) one-dimensional again. Every
nonzero direct summand of an S-filtered module receives a nonzero map from S,
so each X_n is indecomposable. The full proof is in Section 3 of the
[valued-species note](2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md).

Over finite fields the checked Deng–Xiao theorem already realizes all positive
roots, including every n delta. No rational-point claim for a nonempty open
set over a finite field is used.

## 3. Affine species have composition-vector shortening

Dlab–Ringel's main theorem, printed pp. 3–4, gives the real-root part for every
modulation of an affine valued graph: the discrete indecomposable vectors are
exactly the positive real roots. All other indecomposable vectors are positive
multiples of the primitive null vector. Their definition of a root on printed
p. 2 is a Weyl translate of a simple vector, so their word "root" at this point
means real root in modern terminology.

Section 2 independently supplies every null multiple over infinite fields;
Deng–Xiao supplies finite fields. Thus the indecomposable composition vectors
are exactly all positive roots of the affine Cartan matrix, over every field.
The modulation duality required by Dlab–Ringel applies to finite-dimensional
central bimodules between finite-dimensional division k-algebras; printed
p. 5 explicitly includes this scope. For our left-module convention apply
the right-module statement to the opposite species.

Every nonsimple positive root alpha has alpha-e_i positive for some i. One
can use the standard root-shortening argument already recorded in the thread:
the positive root Lie algebra in characteristic zero is generated by its
simple root vectors; Jacobi rewrites each homogeneous component of height
n>1 as a sum of brackets with one simple generator. This is a combinatorial
fact about the Cartan matrix, not a change of the module coefficient field.

Root realization now gives composition-vector shortening. Since the n delta
have unbounded heights, all positive numerical lengths occur.

This theorem does not say that the shorter module is a submodule or quotient
of the original one. It also does not automatically transfer to a tilted
algebra with different length weights.

## 4. The two three-vertex indefinite paths

Consider

    C = [ 2 -a  0 ]
        [-b  2 -c ]
        [ 0 -d  2 ],

where (ab,cd) is (3,2) or (3,3). Each of a,b,c,d is a positive integer.
There are eight labelled possibilities. Every orientation of the path is
allowed: the symmetric form and the realization estimate do not depend on
its orientation.

**Lemma 2.** Over every infinite field, each of these species has a brick
of every positive composition length.

Here is a finite certificate plus an unbounded argument. For each row choose
a positive fundamental vector p with Cp<=0 and q(p)<0, and write P=sum p_i.
For each residue r modulo P choose another such vector v_r with height
congruent to r. Then all

    v_r + t p,    t>=0,

are positive negative-fundamental vectors and hence satisfy (SP). Thus every
height n>=max_r height(v_r) is covered. The remaining finite prefix is checked
by (SP), with an explicit vector of each height.

The tail data, with v_r listed in residue order starting at zero, are:

| (a,b,c,d) | primitive symmetrizer | p | v_0,v_1,... | prefix cutoff |
|---|---|---|---|---:|
| (1,3,1,2) | (6,2,1) | (1,2,1) | (1,2,1); (1,2,2); (2,4,4); (1,3,3) | 10 |
| (1,3,2,1) | (3,1,2) | (1,2,1) | (1,2,1); (2,5,2); (4,8,2); (2,4,1) | 14 |
| (3,1,1,2) | (2,6,3) | (1,1,1) | (1,1,1); (3,2,2); (6,4,4) | 14 |
| (3,1,2,1) | (1,3,6) | (2,2,1) | (2,2,1); (3,2,1); (6,4,2); (4,3,1); (7,5,2) | 14 |
| (1,3,1,3) | (9,3,1) | (1,2,1) | (1,2,1); (1,2,2); (1,2,3); (1,3,3) | 7 |
| (1,3,3,1) | (3,1,3) | (1,2,1) | (1,2,1); (1,3,1); (1,6,3); (1,4,2) | 10 |
| (3,1,1,3) | (1,3,1) | (1,1,1) | (1,1,1); (2,2,3); (3,2,3) | 8 |
| (3,1,3,1) | (1,3,9) | (1,2,1) | (1,2,1); (2,2,1); (3,2,1); (3,3,1) | 7 |

For a connected species the actual d_i are one common positive multiple of
the primitive symmetrizer; this does not change any strict sign.

The verifier stores all finite-prefix witnesses explicitly, checks all eight
Cartan possibilities, checks every tail inequality and residue, and checks
B(beta,alpha-beta)<0 for EVERY proper integral split of each prefix vector.
It passes 76 prefix vectors and 2,339 split inequalities. The longest prefix
ends at height 13. It performs exact integer arithmetic only, with no field
sampling and no algebra/module backend. The numerical certificate has that
finite scope; the displayed addition argument is what covers unbounded
heights.

Program:
`experiments/no-gap-indecomposable-lengths/verify_small_valued_species_lengths.py`.
Full reproducibility record:
[small-valued species certificate](../../../results/no-gap-indecomposable-lengths/small-valued-species-length-certificate.md).

## 5. An elementary valued-graph reduction

Let the edge weight of a valued graph be the product of its two valuations.
A connected symmetrizable valued graph which is not Dynkin contains, after
deleting vertices and whole edges, one of:

- a two-vertex edge of weight at least four;
- an affine valued graph;
- a three-vertex path with successive weights (3,2) or (3,3).

Here are all cases; this is the human unbounded classification step, not a
claim obtained by testing small graphs.

An edge of weight at least four gives the first case. Otherwise all weights
are 1,2,3. If a weight-three edge has a neighbouring edge, the neighbour has
weight 1,2, or 3. Weight 1 gives the rank-three affine G-type graph; the other
two weights give the last cases. An isolated weight-three edge is Dynkin G_2.
Thus assume all weights are 1 or 2.

If a simple cycle has no weight-two edge, it is affine A-type. It cannot have
exactly one weight-two edge: the vertex-dimension ratios are 1 on the other
edges and 2 or 1/2 on that one, which cannot multiply to 1 around the cycle.
With at least two weight-two edges, take a path between two consecutive such
edges, including both of them. This is an affine path with double end edges
and single intervening edges. Thus a graph avoiding the required subgraphs is
a tree.

In a tree, two weight-two edges likewise give an affine double-ended path.
With exactly one weight-two edge and a branching vertex, take a nearest
branching vertex, the path from it through the double edge, and two other
edges at the branching vertex. This is the affine fork with a double edge at
its other end. If there is no branching, the graph is a path with one double
edge. Let l,r count the vertices on its two sides. For min(l,r)=1 it is Dynkin
B/C; l=r=2 gives F_4. Otherwise it contains the affine F-type path with side
sizes 2 and 3. These identifications depend only on the symmetric normalized
matrix with diagonal 2 and edge entries minus the square roots of the edge
weights, so both possible valuation directions are included.

It remains to consider an unweighted tree. Degree at least four gives the
affine four-leaf star. Two trivalent vertices give an affine D-type tree by
taking a shortest path between them and two extra edges at each end. With
exactly one trivalent vertex, let its arm lengths be a<=b<=c. If a>=2, the
tree contains the affine (2,2,2) star. If a=1 and b>=3, it contains the affine
(1,3,3) star. If a=1,b=2,c>=5, it contains the affine (1,2,5) star. The
remaining triples are the Dynkin D/E trees: (1,1,c), (1,2,2), (1,2,3), and
(1,2,4). A tree without branching is Dynkin A. This proves the reduction.

For a tensor species, deleting vertices and entire arrow bimodules gives an
actual quotient tensor algebra. Its modules inflate with their endomorphism
rings and composition lengths unchanged. No corner embedding with altered
length weights is substituted for this quotient.

## 6. The hereditary theorem

For an infinite field, a connected Dynkin species has finite type by the
checked Dlab–Ringel theorem and has no gaps by its root realization and root
shortening (or by the previously recorded finite-type theorem).

Every non-Dynkin species has a quotient of one of the three kinds in Section 5.
The rank-two theorem in the earlier note supplies every positive length for
the high-weight edge; Section 3 does so for the affine cases; Section 4 does
so for the remaining three-vertex paths. Inflation supplies every positive
length for the original species.

Over finite fields the already source-checked Deng–Xiao root realization and
root shortening give no-gap for all finite acyclic species. Brauer–Thrall I,
or their infinite root systems, gives unbounded lengths in infinite type, so
all positive lengths occur. Disconnected species are handled componentwise.

This proves no-gap for every finite acyclic tensor species over every field.
Over a perfect field, basic finite-dimensional hereditary algebras have
semisimple coefficient complements and tensor-species presentations. Basic
Morita reduction preserves indecomposables and composition lengths. Hence all
finite-dimensional hereditary algebras over perfect fields are covered.
We do not use or claim a coefficient-splitting theorem over imperfect fields.

## 7. Radical-square-zero algebras and the new minimal boundary

Let k be perfect and A basic with J^2=0. A coefficient complement identifies
A with S semidirect J, S a product of division rings. Its separated hereditary
species has two copies of each vertex, with arrows from the top copy to the
radical copy given by J. A representation is a triple (U,V,f), where
f:J tensor_S U -> V. Folding gives the A-module U direct-sum V, with J acting
by f from U to V and killing V.

For a nonsimple indecomposable separated representation, f is surjective:
a complement to its image in any sink space would split off a sink simple.
Thus the radical of the folded module is exactly V. Its endomorphism ring
surjects onto the separated endomorphism ring, with square-zero kernel
Hom_S(U,V), by taking the maps induced on U and V. The block-diagonal maps
give the surjection. Consequently folding preserves indecomposability and
length. Both kinds of separated simples fold to original simples.

Conversely, split an A-module X over S into its top U and radical V. Its
associated separated representation folds back to X. If X is indecomposable,
that separated representation is indecomposable, since a separated direct
sum folds to an A-direct sum. Therefore the hereditary no-gap theorem applies
to its length and folding supplies every smaller length over A.

It also follows that A is representation-finite exactly when its separated
species is Dynkin: in the Dynkin case the finitely many separated
indecomposables cover all A-indecomposables by folding; in the non-Dynkin case
the construction gives all lengths.

For an arbitrary perfect-field algebra, apply this to A/J^2 and inflate.
Thus a minimal counterexample in the existing reduction has J^2 nonzero and
Dynkin separated species. This is stronger than excluding one high-valued
arrow or one local multiple-loop quotient. It does not control the relations
or multiplication between higher radical layers.

## 8. Why finite center-unwinding still needs a new argument

The torsion-free covering proof uses the fact that an indecomposable has no
nonidentity deck stabilizer. That module-specific condition suffices even
when the deck group itself has torsion: the same orbit-Hom formula and
Harada–Sai argument give a local pushdown endomorphism ring. However, finite
center-unwinding does not guarantee this condition, even for characteristic
zero and a semilinear action faithful on the coefficient field.

Here is an explicit obstruction to that proposed shortcut. Let C be the
complex path category of the bipartite square, regarded as a real category:
vertices s_0,s_1,t_0,t_1 and one arrow s_i -> t_j for each pair i,j. Let h
swap both subscripts and conjugate all complex coefficients. It is an
order-two real-linear action, free on objects. Its orbit algebra has two
vertex division rings C and an arrow bimodule of rank two on both sides,
with one ordinary and one conjugate coefficient type.

Let N have value C at each of the four vertices and identity along every
arrow. It is a brick with End_C(N)=C and hN is isomorphic to N. The orbit-Hom
formula gives

    End_(C/<h>)(F_lambda N) = C crossed-product <h>
                          = C + C u,
    u^2=1,     u z=conjugate(z) u.

This algebra is End_R(C), hence M_2(R): send z to complex multiplication and
u to conjugation. The two real-dimensional summands C and C u exhaust all
real linear endomorphisms, so this identification is explicit. Consequently
F_lambda N is X direct-sum X with End(X)=R. Its total composition length is
four and each X has length two.

Thus the finite semilinear cover does NOT preserve the length of an
indecomposable after choosing an indecomposable summand. Invertibility of the
deck-group order does not fix the issue. This is an exact symbolic example,
not a computational counterexample to no-gap; its orbit algebra is itself a
rank-two hereditary species covered by the positive theorem.

## 9. Source and computation boundary

- V. Dlab and C. M. Ringel, *Indecomposable representations of graphs and
  algebras*, Memoirs AMS 173, vol. 6 (1976). Main theorem, printed pp. 3–4:
  Dynkin root realization and affine real-root realization/classification.
  Printed p. 2 defines the modulation and dimension vector; printed p. 5
  includes finite-dimensional central bimodules and explains the tensor-ring
  translation. These pages were visually checked in this run at
  `references/derived/pages/indecomposable-representations-of-graphs-and-algebras_p8.png`
  through `_p11.png`. Existing text derivative:
  `references/derived/text/dlab-ringel-graphs-algebras-opening.txt`.
  Original: `[local literature archive: di/dlab-ringel/indecomposable-representations-of-graphs-and-algebras.pdf]`.
  The real-root input is classical and load-bearing. The present null-vector
  argument avoids needing a particular homogeneous-tube form or its rational
  points; it does not claim priority over the classical affine theorem.
- Deng–Xiao, *A new approach to Kac's theorem on representations of valued
  quivers*, Math. Z. 245 (2003), Theorem 3.3(1), has the finite-field scope and
  composition-vector conventions checked in Section 8 of the earlier
  valued-species note. That source check is reused, not independently audited.
- The earlier rank-two root realization and brick-tower argument are used at
  their recorded proved/agent status. The root-shortening Lie-algebra argument
  is also the one already recorded there.
- The new finite calculation is limited to integer quadratic forms, 76 prefix
  vectors, and 2,339 split inequalities, plus the eight tail/residue tables.
  Python 3.12.11 with exact integers, no external packages or QPA. The checker
  does not classify arbitrary valued graphs or compute module categories;
  Sections 1 and 5 supply those mathematical interfaces.
- No independent audit, manuscript edit, or goal-completion claim is made.
  Newly produced data:
  `data/no-gap-indecomposable-lengths/small-valued-species-length-certificate.json`.

## Remaining goal

General perfect-field no-gap remains open. The unresolved minimal-infinite
algebras have uniserial corner bimodules and Dynkin separated species, but
higher products and relations can still cause representation infinity.
The hereditary theorem neither constructs a nonsplit ray cover for such an
algebra nor proves no-gap for arbitrary nonsplit tame-concealed algebras:
passing through a tilting or extension realization can change ordinary length
to a nonconstant weighted length, where the earlier affine residue-gap warning
still applies. The finite center-cover stabilizers in Section 8 are a separate
precise obstruction.

## Canonical implications

- Strengthen the fundamental-region entry with the brick conclusion over
  infinite fields and primitive-null realization; retain the finite-field
  distinction and do not assert absolute indecomposability.
- Add the arbitrary-field tensor-species no-gap theorem, its affine
  composition-vector strengthening, and the perfect-field hereditary and
  radical-square-zero consequences.
- Strengthen the minimal-counterexample boundary to a Dynkin separated species
  and nonzero radical square; keep the general target open.
- Preserve the local chain-ring classification as an independently useful
  result, while placing its high-arrow numerical corollary under the new
  general first-radical-layer theorem.
- Record the owner-approved full-resolution mandate without overwriting the
  historical counterexample-oriented campaign.
