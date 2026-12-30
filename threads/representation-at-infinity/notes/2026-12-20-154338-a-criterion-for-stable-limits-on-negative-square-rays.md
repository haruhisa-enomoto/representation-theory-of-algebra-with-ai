# A criterion for stable limits on negative-square rays

Date: 2026-12-20T15:43:38+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be a finite acyclic quiver over algebraically closed k of any
characteristic. Let θ be an integral weight. A semistable representation
has weight zero and all its subrepresentations have nonpositive weight.
For stability require strict inequality on proper nonzero subobjects.
Write W for the full category of θ-semistables. It is a length abelian
extension-closed subcategory with simple objects the stable modules,
by applying the weight to kernels, images and short exact sequences.

Fix a vector d for which

    ⟨d,d⟩<0,           there exists a θ-stable object of vector d.       (1)

Write C_ss(d) for the closure of h_X with X semistable of vector nd,
n≥1. It is compact and convex by direct sums. Use pointwise
convergence and write h^out(M) for the value determined from h by
[the outgoing Hom formula](./2026-12-20-145434-translation-on-limits-of-hom-dimensions.md).

**Theorem.** Inside C_ss(d) the limits of stable representations
of vector nd with n tending to infinity are exactly the closed face

    h(S) = h^out(S) = 0             for every θ-stable S.               (2)

Equivalently test every object of W. The same face is obtained by
letting stable representations on the ray escape arbitrary finite
lists. For every point of the face and every neighborhood, there
is a stable representative of vector nd in that neighborhood for
*every sufficiently large n*.

This includes every rational imaginary slope of strictly negative
square for a wild Kronecker quiver. For completeness, if d=(p,q)
and θ=(q,−p) for m arrows from 1 to 2, any destabilizing proper
nonzero vector (a,b)≤(p,q) has a>0 and b/a≤q/p. Then
⟨(a,b),(p−a,q−b)⟩=a(p−a)−(ma−b)(q−b)<0, since
q−b≥q(p−a)/p and (m−q/p)q/p>1, treating a=p separately.
Choosing the vertex subspaces and imposing the zero blocks in
the arrows shows that such subobjects are absent from a general
representation. For related finite stability and torsion results
see the [Kronecker slope calculations](../../large-torsion-fibers/notes/2026-11-28-113747-torsion-fibers-at-every-numerical-slope-of-a-wild-kronecker-quiver.md).

The proof proceeds by making one semistable representation stable
at a cost controlled by the largest multiplicity of a simple in its
socle or top *inside W*. Its length or Loewy length in W can be
arbitrarily large. We give the details because first-order arguments
for varying subobjects can fail under ramified specialization.

## 1. A deformation joining two summands

Let X be semistable and B stable, with B absent among the composition
factors of X in W. Suppose for each simple S in W we have

    hom(S,X) ≤ ext¹(S,B),           hom(X,S) ≤ ext¹(B,S).              (3)

Here dimensions and Ext are over k and in the ambient quiver category.
There is a stable representation on the spaces of X⊕B obtained by
changing only the two off-diagonal blocks in each arrow.

Choose ξ in Ext¹(X,B) such that pullback gives injections

    Hom(S,X) → Ext¹(S,B)

for all S. Indeed prescribe the images of a basis independently on
the socle in W. Restriction onto that socle is surjective by heredity.
Dually choose η in Ext¹(B,X) with injective pushforward on Hom(X,S)
by prescribing it on the top. Represent the classes by off-diagonal
arrow blocks C:X→B and D:B→X, using the usual vertexwise splittings
of extensions. Consider the arrow matrices

    [ X_a    t D_a ]
    [ t C_a   B_a  ].

We prove that a general scalar t works. If the geometric generic
representation had a destabilizing subobject, take it over a finite
extension of k(t) and extend to a discrete valuation ring above
t=0 by properness of the product of Grassmannians. The residue
field is k. The special fiber gives a proper nonzero subobject
of X⊕B of nonnegative weight. It has weight zero by semistability
and is in W. Since X and B have disjoint composition factors, it
is N⊂X or N⊕B with N⊂X. Indeed projection to the simple B is
zero or onto, and in the latter case the resulting graph map
B→X/N is zero.

In the first case let L be the family of subobjects over the
valuation ring, with arrow matrices L_a in vertexwise bases.
Write f,g for its projection matrices to X,B respectively.
The lower block of the subobject equation is

    g_j L_a − B_a g_i = t C_a f_i                for a:i→j.

Here g vanishes on the special fiber. In fact all its entries are
divisible by t, also when the ramification index exceeds one.
Otherwise divide by their smallest uniformizer power and reduce,
giving a nonzero morphism N→B, impossible. Divide the equation
by t and reduce. The result splits the restriction of ξ to N
by the ordinary graph equations. This contradicts injectivity
upon restriction to a simple in N. In the second case take the
dual of the quotient, a family specializing to a nonzero subobject
of the dual of X, and use the dual argument with η and a simple
quotient of X/N. This proves geometric generic stability. At a
fixed vector stability is open, by the same proper incidence
varieties for the finitely many possible destabilizing vectors.
A k-point of that open in the line gives the claim.

In particular (1) implies existence of stable modules of vector
rd for every r≥1. Given one for r use it as X and take B of vector
d, distinct if r=1. The two cross extensions have dimension
−r⟨d,d⟩≥1, so (3) holds. At each such vector there are infinitely
many stable isoclasses. The open stable locus has dimension larger
than a single orbit by 1−r²⟨d,d⟩, since a stable object has scalar
endomorphisms. Thus B can always be chosen outside any finite list.

## 2. When a cross Euler pairing vanishes

For any simple S of W with vector u we have

    ⟨u,d⟩≤0,            ⟨d,u⟩≤0,

by choosing a distinct stable representation of vector d. We
claim that if either pairing is zero and S occurs as a composition
factor of a semistable X of vector nd, then S is exceptional.

Suppose for example ⟨u,d⟩=0 and ⟨u,u⟩≤0. Take another stable S'
of vector u avoiding all factors of X, possible by the orbit
dimension argument. Let T be the direct sum of the other factors
of X after deleting one copy of S. Then Hom(S',T)=0 and

    ⟨u,nd−u⟩ = −⟨u,u⟩ ≥ 0.

Thus equality holds and Ext¹(S',T)=0. A general representation
of vector nd would then have a subobject of vector u, contradicting
stable existence. To see dominance explicitly, in the variety
of representations with a chosen subrepresentation of vector u
consider the split point S'⊕T. The domain is a smooth vector bundle
over a product of Grassmannians. Varying the subspaces gives in
the missing lower-left blocks the image of the map

    (f_i)_i ↦ (f_j S'_a − T_a f_i)_{a:i→j}.

Its cokernel is Ext¹(S',T), by the description of extensions by
blocks. Thus projection has surjective differential there and is
dominant. The vector u is proper since equality with nd would
contradict (1). The other pairing uses the dual argument.
Positive Euler square for the stable S now gives square one and
zero self-extension. Such a module has an open orbit, so at any
bounded vector there are only finitely many such isoclasses.

## 3. Changing the socle and top at low rank

For X as above put

    m = max_S {hom(S,X), hom(X,S)},

over stable S. There is a semistable X' on the same spaces, changing
each arrow by rank at most m, such that

    Hom(S,X')=0  if ⟨u,d⟩=0,     Hom(X',S)=0  if ⟨d,u⟩=0.             (4)

By §2 we need only avoid a finite list of exceptional S with u≤nd.
For a given S let b=hom(S,X). We can arrange an injection
Hom(S,X)→Ext¹(S,X) by restriction of a deformation of X, since
the target has dimension at least b. More precisely embed S^b in
X by a basis of the Hom space. The extension classes in Ext¹(S,X)
are spanned by single rank-one arrow blocks. Choose b independent
such classes, prescribe their blocks separately on the b copies,
and extend vertexwise by zero on complements. Each resulting
arrow change Δ has rank at most b. On the line X+tΔ no nonzero map
from S persists at the generic point. Otherwise scale a map over
k(t) to have nonzero reduction at t=0. Its equation modulo t²
says the assigned extension class pulled back along this nonzero
map is zero, impossible. For b=0 use X itself. The dual argument
kills maps to a given S. The product of the determinantal varieties
of changes of ranks at most m is irreducible. All the required
vanishings are nonempty open conditions there, and semistability
is another such condition since it holds at zero. Intersect them.
This proves (4).

For any stable S we have

    hom(S,X') ≤ min{ |X|/|S|, m + |Q₁| m |S| },

and likewise for maps to S. The first bound uses the socle or top
in W. The second follows by comparing the intertwining equations.
Consequently

    m' = max_S {hom(S,X'),hom(X',S)} ≤ C_Q √(m |X|).

Take r≥m' and B stable of vector rd avoiding the factors of X'.
For every S contributing to either maximum the corresponding
Euler pairing is strictly negative by (4), hence at most −1.
This gives (3) for X' and B. The resulting stable Y has vector
(n+r)d. For the distance ‖h−g‖=sup_{M≠0}|h(M)−g(M)|/|M| we have

    ‖h_Y−h_X‖ ≤ C_{Q,d} (m+r)/n.                                    (5)

Indeed adding B changes the profile by at most 2r/(n+r) by
convexity. The diagonal and off-diagonal changes have total
rank O_{Q,d}(m+r), and each changed arrow of rank a alters
the rank of the Hom equations for M by at most a|M|.

If both pairings are strictly negative on all stable S, one may
use X'=X and r≥m directly. All constants are independent of X.

## 4. Passing from a fixed test to every simple at once

Necessity of (2) follows from orthogonality of distinct simple
objects of W. Vanishing on all W follows by a composition series.
For sufficiency work inside any convex basic neighborhood of h
in C_ss(d). Given ε>0 choose successively N semistable objects
on the ray approximating h there. After choosing each object,
add to the required tests for subsequent choices the finitely
many simples in its socle and top. Require both normalized Hom
values at each of them to be less than ε, possible by (2).
Use repetitions so that the N groups have equal total dimension
and take the sum X. For each simple S the first group meeting it
in the top or socle contributes at most 1/N to either normalized
value, and all later groups together contribute at most ε. Thus

    m/|X| ≤ 1/N + ε.

This proves that m/n can be made arbitrarily small. Take X' as
in §3, so m'/n is arbitrarily small too. For a desired large
integer l use a copies of X', where a=floor(l/(n+m')), and
r=l−an. Then am'≤r<am'+n+m'. Apply §1 to these copies and one
stable B of vector rd. Formula (5) with am in place of m and an
in place of n gives an arbitrarily small error for all sufficiently
large l by first choosing X, then l. Start in a smaller neighborhood
to absorb this error. This proves the theorem.

In particular the stable limits on this ray are convex, despite
the absence of direct sums among stable objects. The face here is
relative to C_ss(d). We make no assumption about recognizing
membership in that compact set from the vector alone.

## 5. The invertible-arrow part of the Kronecker case

For m≥3 take weight (1,−1), d=(1,1), and single out an arrow a.
Inside C(kQ) the condition of zero normalized size of ker a and
coker a cuts out exactly the closure of the representations with
a invertible. In fact for any approximating net with this defect
tending to zero one can pad the smaller vertex space with zeros
to equalize dimensions, then complete a to an invertible map by
a change of rank at most the old total defect. Padding adds only
a negligible direct summand and the rank estimate of §3 applies.

All resulting inputs are semistable. Every composition factor
in W has invertible a by block triangularity. For this face it
is enough in (2) to test the finite simple tuples of m−1 operators,
viewed as representations by adjoining the identity arrow. They
are exactly the stable modules of this chart. Stable modules with
singular a are automatically orthogonal to all the inputs. The
stable limits in the chart therefore form a closed face even of
C(kQ). In the approximating stable modules one can keep a
invertible. Apply the construction in §§3–4 with a invertible
in X and X' (an open condition), choose B with invertible a
using intersection of nonempty opens, and in §1 impose the
same open condition at t=0.
