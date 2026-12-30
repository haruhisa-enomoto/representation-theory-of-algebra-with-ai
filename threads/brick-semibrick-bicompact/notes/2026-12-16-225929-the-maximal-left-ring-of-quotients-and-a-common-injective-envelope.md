# The maximal left ring of quotients and a common injective envelope

Date: 2026-12-16T22:59:29+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B at the strict cut (t,f) over algebraically closed k. Use its
simple target F and cofinal sequence of stages S⊂F. Take left
modules, h=f[1]*t and H=Ind h. No escape assumption is needed.
Write E for injective envelopes in H and set

    I = E(DB),       Δ = End_H I,        Z = Hom_H(DB,I).

Thus Z is a left B-module in the
[category of exact functors](2026-12-16-113110-the-minimal-definable-category-of-exact-functors-at-the-cut.md)
𝒟 and Δ=End_B Z. We use ordinary composition.

## Results

* E(X)≅I for every nonzero X∈h. In particular I≅I⊕I.
* (Δ/rad Δ)ᵒᵖ is the maximal left ring of quotients of F over B.
  Here the latter ring is the opposite endomorphism ring of
  the injective envelope of the left regular F-module. It is
  simple, and its regular module is isomorphic to its square.
* Write b:DB→I for the inclusion. In the flat module F⊗_B Z the
  vector 1⊗b generates a copy of F. Modulo the singular submodule
  this inclusion is the injective envelope over F. Under the
  identifications the composite from Z to this envelope has kernel
  (rad Δ)Z and is onto. Singularity for left F-modules means having
  essential left annihilator.

## A functor from the large heart

For X∈H put

    L(X) = colim_S Hom_H(DS,X).

Here DS=D(S_B) and all transition maps use the duals of
inclusions. These duals are monomorphisms in h since the duals
of the relative stage quotients belong to f. We use the sequence
with these relative signs as in Claim 95. At a fixed stage
precompose with duals of left multiplications by its elements.
This defines a left F-action on the colimit. The functor L is
left exact and preserves filtered colimits.

For X∈h it identifies with

    Hom_{Fᵒᵖ}(G_X(F),F),           G_X(F)=H⁰(DX⊗ᴸ_B F).

Indeed duality X↦(DX)[1] gives the opposite small heart at (D f,D t).
On that side the colimit is Hom((DX)[1],F[1]), by finite presentation.
Use the adjunction of [Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).
Thus L(X) embeds in a finite free module, as G_X(F) is finitely
presented. Also L(X)≠0 for X≠0 by the same claim. In particular
L detects monomorphisms in h. We have

    L(DB)=F,          L(DS)=F,          L(D(pS))=Fp

for idempotents p∈S. The first two identifications agree along the
dual stage inclusion into DB. This follows by multiplication
S⊗_B F=F, or by the full restriction on maps into F. For the
summand use the corresponding idempotent. In particular any
F-map Fp→L(X) is induced on L by a map D(pT)→X for some later
stage T. Represent the value on p at such a stage and restrict
the representative along the summand inclusion D(pT)→DT.

If J is injective in H, then on h the functor Hom_H(−,J) is
G_−(Z_J) with Z_J=Hom_H(DB,J) by Claim 120. Hence

    L(J) = colim_S S⊗_B Z_J = F⊗_B Z_J,

flat by [Claim 131](2026-12-16-205705-flat-modules-from-exact-functors-and-a-self-orthogonal-pair.md).
At J=I the map L(b) is the displayed regular inclusion of the
statement.

## Matching essential subobjects

A subobject is essential if it meets every nonzero subobject
nontrivially. Every nonzero subobject in H of X∈h contains a
nonzero subobject in h, by taking the image of a nonzero map
from h. A map from a sum of objects D(pT) into X is monic if
its L-map is monic. Apply the finite test to the finite subsums.
If also the L-image is essential in L(X), then the image in X
is essential, by left exactness and the observation on subobjects.

For any two nonzero X,Y∈h we now match essential left submodules
of L(X),L(Y), each a direct sum of modules Fp with the **same**
idempotents in the two sums. This will suffice since we can lift
each pair of maps from Fp using a common stage T, giving isomorphic
essential subobjects of X and Y in H.

Both modules sit inside finite free row modules, and have countable
k-dimension. Exhaust both by finite-dimensional spaces. At any step
the previous finite sums are split summands of their ambient free
modules, with a nonzero remainder in each of L(X),L(Y). Use a
projection onto each previous sum. Take the complementary projections
of the next finite spaces, lying in the respective remainders.
Enlarge each projected space within the remainder to dimension n+1,
for a common n≥1, with the projected space in the first n basis
vectors. This is possible since every nonzero remainder has infinite
dimension. Indeed F is simple and infinite dimensional, hence has
no nonzero finite-dimensional module.

Choose one stage A containing the entries of both lists of basis
rows. By the [compression in F](2026-12-16-024234-prescribing-a-linear-map-on-the-whole-hom-space-between-two-long-labels.md#a-compression-in-f)
there are a nonzero idempotent p, a single r∈pF and, for a basis
of A*, elements c_λ∈Fp with

    r z c_λ = λ(z) p         for all z∈A.

Extend the choice of c_λ linearly. For either list v_1,…,v_{n+1}
the rows r v_j generate a split copy of (Fp)^{n+1} in the ambient
free module. Indeed coefficient functionals dual to the rows are
sums of functionals on individual entries. Substituting the
corresponding c_λ in columns gives right inverses with products
δ_ij p. The splitting restricts to the remainder.

Add just the first n summands to both previous sums. The last
summands ensure the nonzero remainders persist. For every nonzero
row x in the prescribed space, either x already belonged to the
old sum or r x belongs to the new sum and is nonzero, as seen
on the complementary projection. Thus the unions are essential.
This proves the matching and the common envelope assertion.

## Singular elements and the ring of quotients

Write M=L(I) and N for its singular submodule. Recall that the
singular elements form a submodule by finite intersections and
preimages under right multiplications. The regular F-module is
nonsingular since its singular submodule is a proper two-sided
ideal and F is simple. In particular N∩F=0, using L(b).

We claim that every u∈M outside N has some left multiple in
F which is nonzero. Represent u by a:DS→I. If ker a is essential
in DS, then u∈N. Indeed for any 0≠x∈F represent x by a map
c:DT→DS at a later stage. Its L-map is nonzero. Its kernel
cannot be essential in DT. To see this, the map of the opposite
small heart to which c corresponds is detected by postcomposition
to F[1], exactly by L(c)≠0. The
[superfluous image test](2026-12-16-085915-a-single-evaluation-for-independent-morphisms-of-the-tilted-heart.md#intrinsic-description-of-the-ideal)
of Claim 100 gives the assertion by duality. For subobjects
of DT the test in h suffices by the subobject observation above.
Restrict c to a nonzero finite subobject on which it is monic.
By essentiality one can restrict further to a nonzero finite
subobject mapping into ker a. Applying L now gives a nonzero
element of Fx killing u, by left exactness and detection of
nonzero objects. This proves singularity.

Thus for u outside N some nonzero finite subobject of DS maps
monically into I. Restrict further so its image lies in DB, by
essentiality of b. Applying L gives a nonzero multiple of u in F
as claimed. In particular M/N is an essential extension of F and
is nonsingular, since any nonzero singular submodule would meet F.

In fact M/N is injective over F. Given a map from a left ideal K
to M/N, choose in K a maximal independent sum of nonzero left
ideals Fp with p idempotent. It is essential in K. Every nonzero
left ideal contains such an idempotent, by taking a nonnilpotent
left multiple of a nonzero element and using local finiteness and
polynomial Fitting decomposition. Such a multiple exists since
the Jacobson radical is zero. On each Fp lift the map into M by
projectivity. As above, realize the inclusion into F and the lift
to M by maps from the same D(pT) to DB and I respectively. Their
sum into DB is monic by the finite tests. Extend the map into I
over DB by injectivity. Applying L and reducing modulo N extends
the given map on the independent sum. It then agrees on K since
the quotient by an essential submodule is singular and M/N is
nonsingular. This is the left ideal test for injectivity. Explicitly,
for an arbitrary partial extension and a new vector, apply the
test to the ideal taking the vector into the current domain, and
then use maximality. Thus M/N is the injective envelope of F.

The action of Δ on M/N induces

    Δ → End_F(M/N).

This map is onto. Indeed the value on 1 of a given endomorphism
lifts to M, represented by some DS→I. Extend across DS⊂DB⊂I,
then use that endomorphisms agreeing on F agree everywhere by
essentiality and nonsingularity. Its kernel consists exactly of
operators d with essential kernel in I. For the forward test on
such d, use the preceding singularity argument on db. Conversely
if ker d is not essential, then on some nonzero finite subobject
of DB the map db is monic into DB after restriction, using the
essential inclusion twice. This gives a nonzero multiple of
L(db)(1) in F.

These operators form the Jacobson radical of Δ. For essential
kernel, every 1−c d fixes an essential subobject and is monic,
hence split monic by injectivity and therefore invertible. If
d is monic on a nonzero subobject, extend its inverse there to
some c and 1−c d fails to be monic. Finally Z=Δ b by injectivity
and the image of z=d b in M/N is the value at 1 just computed.
This proves the kernel and surjectivity assertions, since every
value on 1 occurs by injectivity over F. The extension of the
B-action is the original one by the identification L(DB)=F.

The opposite endomorphism ring of M/N contains F by extending
right multiplications, uniquely by essentiality and nonsingularity.
For a nonzero endomorphism its value on 1 has a nonzero left
multiple in F. Hence every nonzero two-sided ideal of the opposite
endomorphism ring meets F nontrivially, proving simplicity. The
square assertion follows from I≅I² by taking maps exhibiting the
isomorphism and reducing modulo the radical.

This identifies the quotient of the flat module M by its singular
part. It does not prove flatness of M/N or regularity of F.
