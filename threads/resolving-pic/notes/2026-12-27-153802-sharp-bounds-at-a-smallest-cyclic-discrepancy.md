# Sharp modular Cartan dimensions at a smallest cyclic discrepancy

Date: 2026-12-27T15:38:02+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check. Uses
[modular normalization](2026-12-27-153802-modular-cartans-at-each-orbit-length.md), including its
notation and constructions over finite fields. This note gives
necessary conditions for a discrepancy. It does not construct one.

Assume the two geometric permutation characters differ. Extend the
base to the fixed field of a cyclic subgroup G of smallest order m
on which they differ. Write c≠0 for the number of projective labels
minus the number of injective labels fixed by a generator. Thus the
character difference on G is supported on its generators and has
the common value c there. By the geometric count m>1.

Fix any ℓ dividing m, write G=L×C for its ℓ-part and prime-to-ℓ
part, and put b=|C|. Use a complete unramified extension O of ℤ_ℓ
containing all b-th roots of unity. Take a C-eigencomponent
corresponding to a character of order d. All ranks and dimensions
in the next theorem are on this whole component, without taking
L-invariants or a Brauer quotient. Put

    e = μ(d) φ(b)c / (2b φ(d)),      a=|e|/ℓ.

Here μ and φ are the Möbius and Euler functions.

**Theorem.** Both e and a are integers. The nullity of the
projective Cartan matrix D has the following lower bounds.

    sign of e         fraction field of O       residue field of O
    positive               e−a                        e
    zero                    0                          0
    negative              |e|−a                     |e|−a

The residue field bound holds before any normalization. Moreover,
one can replace the pair as in modular normalization, preserving all
character differences, to achieve all the bounds simultaneously,
for every ℓ and every eigencomponent. In the resulting O-matrix the
only nonzero nonunit Smith factors occur when e>0. There they are
exactly a copies of ℓ. The projective class map P and the projective
evaluation map Q=Jᵗ can both be made to have no nonzero nonunit Smith
factors on every such component.

Thus even after achieving the smallest rational nullity, a further
loss of rank modulo ℓ is forced if e>0. In particular this happens
at d=1 for c>0. For c<0 one can apply the theorem to the opposite
exact category, interchanging the two counts.

## Orbit lengths and factorizations

Let T denote the trivial O[L]-module of O-rank one and R the regular
module of its quotient of order ℓ. In the notation of the modular
note write p_j,r_j for the multiplicities of O[L/H] with [L:H]=ℓʲ
in the C-component of U and X respectively. We have

    p₀−r₀=e,      p₁−r₁=−e/ℓ,      p_j−r_j=0 for j>1.          (1)

Indeed the number of L-fixed projective labels minus the corresponding
number of injective labels carries the virtual C-character that is
zero away from generators and c on them. Thus the multiplicity
difference at the chosen character of C is μ(d)φ(b)c/(b φ(d)).
The character sum here uses the reduction of units modulo b onto
units modulo d with constant fiber size, and the sum of primitive
d-th roots is μ(d) by divisor inversion. For any proper subgroup
of L the fixed-label C-character difference vanishes, since every
product with a subgroup of C is still a proper subgroup of G.
Consequently the cumulative differences on L-orbits of length at
most ℓʲ vanish for j≥1, counting each orbit with its length. The
identity 2r_j=p_j+i_j with i_j the injective multiplicity now gives
(1), proving integrality too.

We treat the three-term diagram of equivariant maps

    U −P→ X −Q→ U,                    D=Q P.                    (2)

Independent changes of basis in all three terms are allowed.
Suppose the residue field matrix attains the minima of the modular
note on each π_j. Then (2) splits into an identity diagram on the
common summands of U and X and a residual diagram. The common
summands of each length have multiplicity min(p_j,r_j).

To see this, choose copies of these summands B in the source and
B′ in the target so that the projection of D|B onto B′ is an
isomorphism on each π_j, by using maximal nonvanishing minors there.
It is then an isomorphism over O. On any one length its diagonal
block is invertible over the local group ring, since π_j is ordinary
augmentation followed by reduction modulo ℓ on that block.
Eliminating it leaves the other π's unchanged, as the removed length
is zero there. Proceed by induction. In X take P(B) and the kernel
of the composite of Q with projection to B′. In the source use B
and the kernel of the composite of D with projection to B′.
In the target use D(B) and the kernel of projection to B′. This
gives the indicated splitting, by the decomposition argument for
orbit lattices in the modular note.

Let n:T→R send 1 to the orbit sum and s:R→T denote augmentation.
They span the maps of O[L]-modules in their respective directions,
with s n=ℓ. For e>0 the residual diagram must therefore be

    T^e −nA→ R^a −B s→ T^e,        D_res = ℓ B A.              (3)

Here A and B are scalar matrices of sizes a by e and e by a.
For e<0 the residual diagram is

    R^a −A s→ T^{|e|} −nB→ R^a,    D_res = n B A s.            (4)

Here the sizes are |e| by a and a by |e|. If e=0 nothing remains.

The residue field lower bounds follow immediately in this
normalized situation. They hold even without normalization.
Indeed work over an algebraic closure of the residue field and vary
P,Q over the product of the two linear spaces of L-module maps.
The locus where Q P attains its maximum rank on vector spaces is
nonempty open. It meets the nonempty open locus attaining all π_j
minima, since these minima are attained by taking identity maps on
the matched blocks and zero elsewhere. This intersection assertion
also follows by multiplying the relevant nonzero minors as
polynomials. The same splitting works there over the residue field
and gives the bounds (3),(4). In characteristic zero the bounds
follow from (1) by decomposing into the individual L-characters of
T and R. Indeed the losses are at least the positive parts of the
multiplicity differences between U and X at these characters.

## Keeping track of both factors under a marked test

We give details so that the modifications of (2) can be used on
maps between *different* orbit lengths. Write Z_g for a tested
orbit, P_{*g} for its marker projectives, and W for the permutation
lattice of this orbit. On the new exact group take as coordinates

    old class,        marker components,
    Hom lengths from the differences Z_g−P_{*g}.

These give an equivariant integral isomorphism with X⊕W⊕W. The
first two coordinates are the forgetful map, hence jointly onto.
For each tested indecomposable the split Euler vector of its
relative almost split sequence before the test has zero in these
coordinates, and the last coordinates give the corresponding unit
vector. This follows by applying Hom from the tested objects,
whose residual division rings are the splitting field. Thus the
coordinate map is surjective, and it is an isomorphism by freeness
and the new rank.

In these coordinates projective evaluation is diag(Q,1,1), using
the differences in the projective row basis. The projective class
map from old projectives and differences alone has marker coordinate
zero. The marker projective columns have identity in that coordinate.
They split off an identity diagram by subtracting the other two
entries times the marker coordinate in X⊕W⊕W, with the corresponding
row operation in the target of projective evaluation. Thus apart
from this identity the modified diagram has maps

    P′ = [ P   t A′  ],           Q′ = diag(Q,1).
         [ t B 1+t²C₀]

Here A′,B,C₀ are the test matrices of the modular note. In the
rest of this proof use β for the test row t B to avoid confusion
with B in (3),(4). After the common identity diagrams in (2) have
also been removed the remaining maps have the form

    P′ = [ u   α ],              Q′ = diag(v,1),                (5)
         [ β   γ ]

where u,v are the residual arrows in (3) or (4). The row β is
restricted to the residual source, and α is the projection of
t A′ to the residual middle term. Indeed subtract the components of
the new column in the matched identity blocks by source operations
and remove the row there by a shear in the middle term and target.
The corner γ will play no role.

## The available rows and columns

Work modulo ℓ on the chosen C-component. Take the marker over
Kᴴ of the modular note with [L:H] equal to the length of each
residual source orbit, hence 1 in (3) and ℓ in (4). The marker W on
this component has one copy of that orbit module. Take t≡1 mod ℓ.

For any nonzero vector z in the multiplicity space of the residual
source, choose β with π_j(β) nonzero on z, where j is the source
length index. This is the row assertion of the modular note, since
the whole residual source on π_j belongs to the Cartan kernel.
It holds also after extension of the residue field, since the
detecting rows there are the scalar extensions of a spanning
family. As in that assertion, choose the marked module with no
projective summand.

The available columns α span all maps W→X_res modulo those
factoring through u. Indeed before projection the terms from
projective covers and marker projectives lie in the image of P
on maps from W. The other term of the column is the class of an
arbitrary object of the resolving category over Kᴴ with all its
twists. We explain why these span the needed maps even between
different orbit lengths. The integral split presentation U⊕W_core→X,
with W_core the injective lattice, uses classes of minimal special
precovers of simples and of core objects. Maps from ℤ[G/H] into
the source of this presentation are generated by H-orbit sums of
labels. Such a sum of classes is realized over Kᴴ. First realize
one label over the field fixed by its stabilizer in H, as in the
modular note, then restrict scalars to Kᴴ. Extension back to K gives
the orbit sum. These maps still span all maps after passing to any
residue field since invariants of permutation modules have the same
orbit sum basis there and the presentation splits equivariantly.
Taking C-eigencomponents gives all L-maps on this component.
Projection to the chosen residual summand proves the assertion.

For the same prime the other simple C-components can be protected
by choosing the multiplicities of conjugate test modules as in
the modular note. On them the row and the correction to the
identity corner vanish. An upper triangular P′ with identity new
corner, together with Q′=diag(Q,1), then gives the old diagram plus
an identity by a shear in the middle and target. Other primes are
protected by t≡0 there as before. The conjugate eigencomponents
of one simple over 𝔽_ℓ have identical ranks, so need not be
separated. The rational minima can be preserved by taking t large.

## Completing the rank adjustments

Continue to work modulo ℓ and first make A of maximal rank. If it
has smaller rank choose z≠0 in its kernel and choose β detecting z.
There is a map w:W→U_res with

    β w=1,                u w=0.

In (3) take a scalar multiple of z. In (4) take z as a column
of constant group ring entries. Its image under β is a unit since
its augmentation is nonzero, so compose with the inverse of this
unit. Choose α whose scalar vector is outside the image of A,
possible by the column assertion. The image under (5) of the new
matched source vector (w,0) is (0,1), and the second arrow maps
this vector to (0,1) too. Split off this identity diagram.

On the remaining source, consisting of (x,y) with β x+γ y=0,
the new first arrow has image im u+im α. Indeed any (x,y) may
be adjusted by a multiple of (w,0) without changing its first
output coordinate. The residual source is still a sum of the same
orbit modules, since the removed copy was split off from a free
module over the local group ring of this orbit. The second arrow
is unchanged there. Thus A gains rank and B keeps its rank.
All the π_j minima persist since the same common blocks and one
new identity were split off. These ranks are intrinsic after
removing the common blocks, being the ordinary residue field ranks
of the two arrows minus the total size of those blocks. In
particular we can return to the O-decomposition each time.
By performing the same construction in the dual orientation at
the inverse C-character, make B of maximal rank as well. Indeed
this transposes and reverses (2), interchanging n and s under
orbit duality.

In (3) the product B A now has rank a modulo ℓ. In (4) it may
still have smaller rank. If so choose z≠0 in ker(B A) and β
detecting z. As before there is w with β w=1, now satisfying
v u w=0. Choose α with v α outside the image of v u, in the
sense that its image is not contained there. This is possible
since B has full row rank and the columns span modulo maps through
u. The new matched vector (w,0) has image (u w,1), with second
image (0,1). Split off this identity using the old residual middle
term as complement to the graph of u w. On that complement v is
unchanged. On the remaining source, given by β x+γ y=0, the image
of the composite is im(v u)+im(v α), since adjustments by (w,0)
do not affect the first coordinate of the composite. Thus B A gains
rank. Iterating gives rank a, forcing both factors to have all the
required ranks as well.

This works simultaneously for the finite set of primes dividing
m, by the protections just described. In (3) and (4) the matrices
A,B and their product now have full possible rank modulo ℓ. Since
n and s are individually split over O as O-linear maps, the only
nonunit nonzero factors occur in (3), where the composite contains
the scalar ℓ. This gives exactly the asserted Smith factors and
proves the theorem.
