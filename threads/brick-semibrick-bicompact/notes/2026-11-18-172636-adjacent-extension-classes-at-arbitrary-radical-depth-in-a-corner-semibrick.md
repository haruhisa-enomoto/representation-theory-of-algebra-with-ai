# Adjacent extension classes at arbitrary radical depth in a corner semibrick

Date: 2026-11-18T17:26:36+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let i be any vertex, B its complementary full corner, R the local
quotient supported on i and J=rad R. Take a finite corner semibrick
Vⱼ, stable for one integral weight with independent ordinary classes.
Let Wⱼ be the coinduction quotient at i. All statements below have
generated duals. The finiteness statements use only the semibrick
condition.

**Theorem.** On each of any chosen distinct members replace Wⱼ by
an arbitrary R-subquotient. An infinite family of coefficient
quotients of fixed source multiplicities and target dimension
satisfying the strict subspace inequalities with common source weights
gives an infinite A-brick family of one vector stable at one
integral weight, provided the quotient diagrams are pairwise
nonisomorphic. In particular a common nonsimple subquotient on
two members suffices. Three linearly dependent adjacent radical
extension classes chosen on three different uniserial Wⱼ also
suffice, wherever those adjacent factors occur.

Suppose instead that the nonzero Wⱼ are uniserial, and that the
entire list of adjacent two-layer extension classes across all
their radical filtrations is linearly independent in
Ext¹_R(Sᵢ,Sᵢ). Each cogenerated brick with restriction in add(⊕Vⱼ)
and nonzero coefficient quotient is then classified by one
effective length lⱼ per occurring summand type and a brick
configuration of as many labeled subspaces in the socle of the
quotient. The lengths range from one to the lengths of the
respective Wⱼ. If there are at most three nonzero Wⱼ, there are
only finitely many such bricks; each restriction has multiplicity
at most one on every type, and every brick in this collection
is individually stable. With four or more nonzero Wⱼ there is
an infinite family of one vector stable at one weight. There is
no bound on the number of loops or on the lengths.

## Lifting from different subquotients on the different summands

On each selected Wⱼ choose R-submodules Lⱼ⊆Hⱼ and put Dⱼ=Hⱼ/Lⱼ.
For multiplicity spaces Eⱼ take a surjection

    f: ⊕ Dⱼ⊗Eⱼ → N

and let U be the preimage of ker f inside ⊕Hⱼ⊗Eⱼ, viewed in
⊕Wⱼ⊗Eⱼ. This gives the cogenerated A-lift X with corner ⊕Vⱼ⊗Eⱼ.
The multiplicity maps on each Eⱼ are all the available corner
maps, by orthogonality. They preserve the fixed lower and upper
submodules and carry U into U' exactly when they carry ker f
into ker f'. Thus the Hom spaces are precisely the commuting
squares of the f diagrams.

Let aⱼ be positive rational numbers, with Σaⱼ dim Eⱼ=dim N and
with dim f(⊕Dⱼ⊗Fⱼ)>Σaⱼ dim Fⱼ for every proper nonempty tuple
of source subspaces Fⱼ. The exact intersection dimension is

    dim(U ∩ ⊕Wⱼ⊗Fⱼ)
        = Σ dim Hⱼ dim Fⱼ − dim f(⊕Dⱼ⊗Fⱼ).

Indeed the intersection is contained in the upper submodules,
whose intersections with the indicated multiplicity spaces are
Hⱼ⊗Fⱼ, and then it is the kernel of precisely this restricted map.
In the [weight proof for coefficient quotients](2026-11-18-172436-stable-brick-families-over-a-corner-semibrick-at-a-vertex-with-one-loop.md#quotients-of-the-coefficients-and-ordinary-stability)
use χ[Vⱼ]=aⱼ−dim eᵢI(Vⱼ)−dim Hⱼ. The displayed intersection bound
and the same fixed-vector perturbation give one integral A-weight.
This proves the transfer for any fixed multiplicities and target
dimension. The [two-source family](2026-11-18-172436-stable-brick-families-over-a-corner-semibrick-at-a-vertex-with-one-loop.md#quotients-of-the-coefficients-and-ordinary-stability)
applied to two isomorphic nonsimple subquotients proves the pair
assertion. For three adjacent pairs, proportional classes already
give the pair case; otherwise the [dependent triple construction](2026-11-18-172544-stable-brick-families-for-radical-square-zero-coefficients-at-a-deleted-vertex.md#dependent-extension-classes-give-a-stable-family)
applies to the three chosen length-two subquotients.

## Independent actions on the successive radical layers

For Wⱼ of length hⱼ choose a basis wⱼ,₀,…,wⱼ,ₕⱼ₋₁ adapted to its
radical filtration, from top to socle. The image of R on ⊕Wⱼ
lies in k·1+D, with D the direct sum of the strictly lower
triangular matrix algebras in these bases. The first subdiagonal
entries of an element of J are the successive extension functions
in (J/J²)*. Their joint independence says that the image of J
maps onto D/D². Consequently the image of R is all of k·1+D.
To see this, lift each first subdiagonal matrix unit separately.
Products through r adjacent positions then give modulo Dʳ⁺¹ every
matrix unit in Dʳ/Dʳ⁺¹. Successive subtraction and nilpotence
show that every element of D lies in the image.

Take a quotient diagram f:⊕Wⱼ⊗Eⱼ→N with N≠0 and write
uⱼ,ₐ:Eⱼ→N for its maps on the selected basis vectors. The action
on N factors through the image just identified. The radical
operator associated to a matrix unit at (j,b,a), for b>a,
takes uⱼ,ₐ(x) to uⱼ,ᵦ(x) and kills all generators from other
slots. Hence the kernels Kⱼ,ₐ=ker uⱼ,ₐ increase with a; set
Kⱼ,ₕⱼ=Eⱼ. On a brick Kⱼ,₀=0, since a nonzero source map into
that kernel gives an endomorphism acting by zero on N.

Choose Eⱼ,ᵣ complementary to Kⱼ,ᵣ inside Kⱼ,ᵣ₊₁. A vector
x∈Eⱼ,ᵣ has a sequence of images uⱼ,₀(x),…,uⱼ,ᵣ(x), ending in
Z=soc_R N. All earlier image spaces in these sequences are
independent modulo Z, and the last images span Z. Indeed if a
sum of earlier images lies in Z, the adjacent matrix unit in
each slot kills the sum. The corresponding source coefficient
in that slot must belong to Kⱼ,ₐ₊₁, whereas it is a sum of the
chosen Eⱼ,ᵣ with r>a, a complement of Kⱼ,ₐ₊₁. Thus every such
coefficient is zero. Spanning now follows from surjectivity of f.

If Eⱼ,ᵣ and Eⱼ,ₛ are both nonzero with r>s, take a nonzero map
g:Eⱼ,ᵣ→Eⱼ,ₛ, zero on all other source summands. There is a
corresponding map on N that sends uⱼ,ₐ(x), x∈Eⱼ,ᵣ, to uⱼ,ₐ(gx)
and kills the other sequences and the socle. This is well-defined:
earlier slots are independent modulo Z, and the terminal slot
of the longer sequence has zero image on the shorter one. It
commutes with every radical matrix unit because the same g acts
on consecutive slots up to their vanishing. This gives a nonzero
nonscalar endomorphism of the quotient diagram, a contradiction.

Therefore at each occurring j only one terminal slot lⱼ−1
occurs. Its image Cⱼ⊆Z is isomorphic to Eⱼ. The earlier slots
are separate copies of Cⱼ, and the radical matrix units act as
the specified identifications toward its terminal inclusion in Z.
For fixed effective lengths the diagram is determined by the
subspaces Cⱼ spanning Z. Conversely, any such subspaces give an
R-module quotient: truncate each chain to its specified length
and map its terminal copy into Z by the specified inclusion,
identifying their direct sum at the end by the addition map onto Z.
The kernel of this last identification is a semisimple submodule,
so the construction respects the radical operators. For fixed
lengths any map of diagrams is determined by its map on Z, with
its maps on the earlier slots fixed by the generator maps. Conversely
every map on Z carrying each labeled subspace into its counterpart
extends by the same maps on the distinct earlier copies. This proves
the classification, including the scalar-endomorphism test.

## At most three coefficients

If s≤3 types occur, any brick subspace configuration has

    1 ≥ Σ (dim Cⱼ−dim Z/2)² + (1−s/4)(dim Z)²

by its endomorphism equations. For dim Z=1 every nonzero Cⱼ is the
whole line. The only other possibility is dim Z=2 and s=3 with
all three Cⱼ lines. They must be distinct or the stabilizer
contains nonscalars. Three distinct labeled lines in k² give
one orbit and scalar endomorphisms. Thus all multiplicities are
one and only finitely many configurations and effective lengths
occur. A zero coefficient or a zero target gives only finitely
many additional single corner brick lifts.

These individual configurations are stable. If dim Z=1, give
each occurring source weight aⱼ=lⱼ−1+1/s in the quotient test.
The image on a nonempty subset H has dimension
Σⱼ∈H(lⱼ−1)+1, strictly larger than its source weight when H is
proper. For the three distinct lines give aⱼ=lⱼ−1+2/3. The
dimension on a proper subset is Σⱼ∈H(lⱼ−1)+min(2,|H|), again
strictly greater. These are all the source subspaces because
the multiplicities are one. For the additional single-brick
lifts the [single-brick fibre weight](2026-11-18-170245-corner-restriction-and-the-top-socle-multiplicities-of-large-bricks.md#the-fibres-over-one-corner-module)
applies. With four nonzero coefficients, their simple tops give
the four-line family. All arguments work in arbitrary characteristic.
