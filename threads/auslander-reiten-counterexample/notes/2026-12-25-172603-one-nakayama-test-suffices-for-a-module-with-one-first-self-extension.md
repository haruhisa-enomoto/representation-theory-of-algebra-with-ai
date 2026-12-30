# One Nakayama test suffices for a module with one first self-extension

Date: 2026-12-25T17:26:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

A general transfer from a module with one first
self-extension needs **only a strict inequality** on
a complex of maps. In the case of zero positive regular
Ext this leaves one ordinary Hom test.

Use finite left modules over a finite-dimensional algebra
over any field k, and put D=Homₖ(−,k). Write νM for the
Nakayama functor D Hom_R(M,R).

**Theorem.** Suppose

    End_R(M)=k,       Ext¹_R(M,M)=k,       Ext^{>1}_R(M,M)=0.

If also

    Ext^{>0}_R(M,R)=0,                   Hom_R(M,νM)=0,                  (1)

the module M supplies an ordinary Auslander–Reiten
counterexample over a further finite-dimensional
algebra over k. No line at a vertex is required.

More generally it suffices to have, for some h≥0,

    Ext^{>h}_R(M,R)=0,                 top I_R(M,M)<0,                   (2)
    I_R(M,M)=RHom_R(M,R)⊗ᴸ_R M.

The top is the supremum of the cohomological degrees
with nonzero cohomology, with top −∞ for zero. By
tensor-Hom duality (2) under the regular bound says
there are no maps in degrees ≤0 from M to D RHom_R(M,R).
For h=0 only the degree zero test remains, giving (1).
Equivalently the test in this case is
Hom_R(M,R)⊗_R M=0, with no higher Tor hypothesis.
For the finite range in (2) one can truncate the regular
dual above degree h using the kernel and tensor with a
projective resolution of M. Only positions 0,…,h+1
of the latter enter cohomology in degrees ≥0.

The main step is that **the size of the gap below
zero can be increased as much as desired** by an
ordinary construction. In characteristic zero taking
permutation invariants in a tensor power is enough.
In positive characteristic the relevant lower bound
is the sum of digits of the exponent in base p. We
prove both cases together. The hypothesis (1) is
restrictive. For instance it fails for every nonzero
module over a symmetric algebra because then νM≃M.
We make no assertion of necessity for ARC constructions.

## 1. Divided powers and a negative upper bound

Write Γᵐ V=(V^{⊗m})^{𝔖_m}. For m≥1 put

    w(m)=m                              if char k=0,
    w(m)=the digit sum of m in base p   if char k=p>0.

Take the ordinary divided power algebra and module

    G=R^m,           A=(Γᵐ End_R(G))ᵒᵖ,          U=Γᵐ Hom_R(G,M).

The product and action are composition and precomposition
in each slot. The following estimate does not require
the self-Ext assumption. For Ext^{>h}_R(M,R)=0 and
an integer t≥1 we have

    top I_R(M,M) ≤ −t       ⇒       top I_A(U,U) ≤ −t w(m).               (3)

Here is the case h=0 as a first explanation. Take a
projective resolution Q of M. In the divided power
resolution the new regular-dual test is computed by
denormalizing the chain complex

    Hom_R(M,R) ⊗_R Q,

applying Γᵐ levelwise, and normalizing back. This follows
from [the calculation of the double complex](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#3-the-test-against-projectives-in-both-variables).
Its homology starts in chain degree t, so we can start
with a complex having no terms below t by splitting
complexes over the field. Any positive divided power
of its denormalization again starts at least at t.

In characteristic zero split m into m ones. In
characteristic p write m as a sum of w(m) powers of p
using its digits. Say these parts are m₁,…,m_s. Then

    Γᵐ V is a natural direct summand of ⊗_{i=1}^s Γ^{m_i} V.               (4)

Indeed the inclusion of invariants has a retraction
up to the multinomial coefficient, obtained by summing
over the shuffles of the blocks. That coefficient is
a unit. In positive characteristic, expand
(z₁+⋯+z_s)^m as the product over digit positions j
of (z₁^{p^j}+⋯+z_s^{p^j}) raised to the j-th digit.
Each digit is smaller than p, so the coefficient at
the specified powers is the product of the factorials
of the digits. Thus the s tensor factors give the
bound st on homology, as justified next.

### The tensor bound for simplicial vector spaces

We use [Dold–Kan](https://stacks.math.columbia.edu/tag/019G)
and its [cosimplicial form](https://stacks.math.columbia.edu/tag/019H).
Normalization is exact. Denormalizing a nonnegative
chain complex gives in simplicial degree j a sum of
terms of chain degrees ≤j, indexed by order-preserving
surjections from [j]. Use the dual convention for
cochains. A chain homotopy equivalence gives a
simplicial homotopy equivalence. Applying any functor
levelwise preserves those homotopy identities. For
the homotopy argument, including tensoring with an
additional factor, see [the explicit interval comparison](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#2-the-resolution-calculation).

For simplicial vector spaces whose normalized homologies
start at t₁,…,t_s, that of their levelwise tensor product
starts at least at Σ t_i. To check this, split the
first normalized complex into its homology and
contractible pairs. A contractible pair gives zero
homology after tensoring by the homotopy observation.
A single line in chain degree j>0 is the quotient of
the contractible pair in j,j−1 by a line in j−1.
Denormalize this short exact sequence and tensor with
the remaining simplicial factors. The long exact
sequence after normalization shifts the homology
calculation for the line in j−1 up by one. The
degree-zero line acts as the constant tensor unit.
Induction gives the assertion, allowing sums since
normalization commutes with them. This proves (3)
when h=0.

## 2. The general estimate

We explain why the two directions of the resolution
in the divided power construction cause no loss in
(3). The following uses the [double normalization
and removal of an exact pair](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#3-the-test-against-projectives-in-both-variables).
We include the reductions for the bound. Put

    F=τ_{≤h} Hom_R(Q,R),             C^{i,j}= F^i ⊗_R Q_j.

Thus 0≤i≤h, j≥0 and the total degree is i−j. The
differentials increase i or decrease j. Use direct
sums on diagonals. The total computes I_R(M,M).
The calculation cited above identifies I_A(U,U)
with the total after the following operations.

* Denormalize C cosimplicially in i and simplicially in j.
* Apply Γᵐ levelwise to the resulting vector spaces.
* Normalize in both directions.

In brief, for projective V the functor sending V to
Γᵐ Hom_R(G,V) takes projectives to projectives and
its Hom to the value at Y is Γᵐ Hom_R(V,Y). This is
[the invariant tensor calculation](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#1-the-ordinary-algebra-and-the-two-modules).
Denormalize Q, use this functor levelwise and normalize
to resolve U, by homotopy invariance on vector spaces.
The Hom spaces between projective terms therefore give
the operation above before truncating F. That truncation
preserves the calculation for fixed j by the same
homotopy argument with a projective second argument.
It preserves the total by filtering by j and taking
the increasing union.

The normalized result is zero for i>mh. Indeed in
an m-fold tensor the change sets of the m surjections
indexing the summands have size at most h each.
For a summand in the common kernel of the
codegeneracies they must cover all i steps, since
a codegeneracy projects onto the components omitting
its step. This bound holds for the invariant tensors
too. In particular all filtrations below on finite
ranges compute ordinary totals.

### Removing the top terms

In C we can quotient out an exact pair in one direction
whenever the pair is a sub-double-complex. The quotient
gives a quasi-isomorphism after the three operations.
Indeed the kernel after a divided power has a filtration
by the number of entries in the pair, with factors
the tensor products of a positive divided power of
the denormalized pair and the complementary divided
power of the quotient. Split as vector spaces levelwise
to see the filtration by taking one representative
placement for each multiplicity, and sum over distinct
placements for the inverse. The filtration itself is
natural. In the direction of the pair each such tensor
is contractible up to homotopy. Normalization in the
other direction takes a summand. Exactness in either
direction gives an acyclic total by the bound in i,
or the increasing filtration by j. This argument
also allows other tensor factors transformed by
divided powers, with a bound in i.

If the highest occupied total degree b is greater
than −t, take a nonzero vector in one bidegree of
degree b. It is a boundary by hypothesis. Lift it
to degree b−1 and consider the least and greatest i
among its nonzero components, discarding components
with both images zero. Only the first can contribute
at its i by the differential decreasing j. Only the
last can contribute at its i+1 by the other differential.
These positions are distinct. Since the answer is in
one bidegree, at least one such extreme component has
just one nonzero image. It and that image form the
required pair. Quotient it out. Repetition removes
all terms of degrees >−t in finitely many steps,
since there are finitely many terms in this range
and degree −t, all finite-dimensional.

### Moving a single bidegree to the vertical axis

We can now work with a double complex supported in
i−j≤−t. Truncate to j≤mh+mt+1 for the bound (3).
This is a sub-double-complex and the transformed
terms in total degrees ≥−mt−1 are unchanged since
the simplicial level uses only the original lower
levels. Apply the retraction (4) levelwise before
normalization. It suffices to treat the tensor of s
divided powers with s=w(m).

Filter the truncated double complex by total degree,
starting at the top, and split each degree into
single lines. This is a filtration by double
subcomplexes since both arrows increase total degree.
The divided power filtration and tensoring over k
reduce us to levelwise tensors of positive divided
powers of denormalized single lines in bidegrees
(i,j) with j−i≥t. Each of the original s factors
contributes at least one positive power.

Here is the reason that only **j−i** matters. For
i>0 use the three-term diagram with lines in

    (i−1,j−1) → (i,j−1) ← (i,j),

both maps identities. Projecting to either outside
line has kernel an exact pair in one direction.
By the pair argument, even in the presence of the
other factors we get identical total cohomology for
the line at (i,j) and the line at (i−1,j−1). Repeat
until each line is at (0,j−i).

There is now only the simplicial calculation. Each
positive divided power starts at least in simplicial
degree t and there are at least s factors. The
tensor bound in §1 gives total top ≤−st. This
proves (3).

## 3. Returning to the self-extension

Now assume the self-Ext hypotheses of the theorem.
Choose m a multiple of dim M with w(m)≥5. For
instance in characteristic p take p^r>dim M and

    m=(dim M)(1+p^r+p^{2r}+p^{3r}+p^{4r}).

In characteristic zero take 5 dim M. The [ordinary
divided power construction](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#2-the-resolution-calculation)
gives U with just the identity and a single first
self-extension and Ext^{>mh}(U,A)=0. Recall the
reason for the special role of degree one. One
takes the cosimplicial divided power of the
denormalization of k in degrees zero and one.
In multiplicity i≥2 from the degree-one term the
dual normalized chains are indexed by compositions
of i into positive parts, with differential merging
neighbors. They form the shifted augmented simplex
on the i−1 cuts and are acyclic. Only multiplicities
zero and one remain.

Take J₀ a sum of m/dim M copies of DR. It is injective
with dim Hom_R(M,J₀)=m. Thus the [exterior power target
and induction](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#4-add-the-line)
use J=Λᵐ Hom_R(G,J₀) and give an ordinary algebra
A' and a module U' having a line at the new vertex.
Indeed [U,J] is the determinant of Hom_R(M,J₀),
one line in degree zero. Adjoin a sink with row
D J and induce U from A. The induced resolution is
exact by the vanishing of higher Ext to J. It has
the original Hom complexes between all its projective
terms by adjunction. Hence U' keeps both the ordinary
self-Ext and **the whole I complex** of U. It also
keeps the regular bound, since the extra projective
has zero restriction.

By (3) we have top I_{A'}(U',U')≤−5. Apply either
the [tensor cube](2026-12-25-155402-a-cycle-of-complexes-for-a-one-sided-ext-calculation.md#3-the-bound-needed-by-the-cube)
or the [double mapping cylinder](2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#2-algebraic-form-and-the-exact-test-for-the-maps)
with a=1 and h there taken to be mh. This proves
the theorem. All internal proofs used here have
status proved/agent.

When the original gap is already at least five
and a vertex line is present one can omit this
operation entirely. Its point is to replace any
fixed negative bound by **strict negativity alone**,
including when the characteristic divides m!.
