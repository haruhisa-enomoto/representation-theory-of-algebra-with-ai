# Sign and map tests when the lifted family is one short of full rank

Date: 2027-01-01T01:20:22+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let Γ be finite dimensional over a field, N a basic self-orthogonal right
Γ-module of projective dimension at most two with n(Γ)−1 summands.
Use the right orthogonal D of N in Dᵇ(mod Γ), with vanishing in **all**
degrees. Suppose D contains two nonzero objects which

* have division endomorphism rings and no negative self-Hom, and
* are not shifts of one another.

The integral equations χ(Nᵢ,z)=0 for all summands, in ordinary composition
coordinates, cut out a rational line by the
[projective-dimension-two independence theorem](../../self-orthogonal-pathologies/notes/2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md).
Here χ is the Euler pairing with a perfect complex on the left.

This line has a **nonnegative generator** z. For a projective P write z(P)
for the value of dim Hom(P,−) on z. For an injective I write z(I) on the
injective side for the value of dim Hom(−,I). These two conventions agree
on the same vertex with its projective and injective representatives.
There are two further restrictions.

1. For any map P→Q of finite projectives for which
   Hom(Q,N)→Hom(P,N) is onto, we have z(P)≤z(Q).
2. Put B=Dₖ Ext²_Γ(N,Γ), with Dₖ the vector-space dual. For any map J→I
   of finite injectives for which Hom(B,J)→Hom(B,I) is onto, we have
   z(I)≤z(J).

In particular the support of z meets both the top of N and the socle of B.
For the first assertion take Q a sum of the projectives at top vertices.
For each indecomposable P, maps P→Q can be chosen so that the required
surjectivity holds, by factoring a basis of maps to N through its projective
cover. Apply the dual argument to B.

## The sign

Use the [two tilted hearts and their exact functor](../../self-orthogonal-pathologies/notes/2026-12-04-130806-tilting-at-full-rank-in-projective-dimension-two.md#two-tilted-hearts).
In the second heart H the functor Φ=Hom(N,−) to mod End(N) is exact and
essentially surjective. It has a fully faithful left adjoint obtained by
lifting projective presentations. On H every other shifted Hom out of N
vanishes. Its Serre kernel K consists of objects with standard cohomology
F in degree −2 and T in degree −1, where F and T belong respectively to
the torsion-free and torsion classes of the first tilt. Here the assertion
on the two degrees follows from the torsion sequence of the second tilt,
as in the cited proof. The bounded t-structure restricts to D with heart K,
since Φ of each H-cohomology object computes the corresponding shifted
Hom from N by truncation.

If the line had both signs in any generator, a positive integral linear
combination w of ordinary composition multiplicities could be chosen
vanishing on it. Each Y in K would then satisfy w(F)=w(T) since [Y] lies
on the line. We recall why this makes H a length category. This is the
[full-rank length argument](../../self-orthogonal-pathologies/notes/2026-12-04-130806-tilting-at-full-rank-in-projective-dimension-two.md#the-serre-kernel-has-finite-length)
with ordinary length replaced by w.

Call the common value d(Y). In an exact sequence Y′→Y→Y″ in K the loss
d(Y′)+d(Y″)−d(Y) is the weight of the image of F″→T′ in ordinary
cohomology. Hence d(Y)≥max(d(Y′),d(Y″)), and equality with both for
positive values is impossible since it would give F″≅T′. Cutting a
filtration in two gives by induction a bound of 2^{d(Y)}−1 nonzero
factors. For every X in H, its standard degree-zero cohomology has
weight bounded by w(N) dim Φ(X), since this cohomology comes from the
first-heart quotient of copies of N in the second torsion sequence,
using evaluation on a basis. In an ascending or descending chain of
subobjects of X the Φ-images eventually stabilize. The successive
differences from the object at stabilization then belong to K. In the
ascending case these are subobjects of a fixed H-object, so d is bounded
by the weight of its standard degree −2 cohomology. In the descending
case they are quotients of a fixed H-object, so the degree −1 cohomology
sequence and the degree-zero bound on their kernels again bound d.
The filtration bound proves stationarity.

Now H has n(Γ) simples by its Grothendieck rank. Each simple maps to
zero or a simple under Φ, by lifting a subobject via the left adjoint and
taking its image. Thus K has at most one simple, as the target has n(Γ)−1.
In a length heart with one simple, any two nonzero objects have a nonzero
map using a simple quotient and a simple subobject. Any object of D with
no negative self-Hom must consequently lie in one K-cohomology degree.
Otherwise project to its highest cohomology, map nontrivially to the
lowest, and include at the corresponding negative shift. A heart object
with division endomorphism ring must be simple by the same simple
quotient and subobject argument. This contradicts the prescribed pair
in D and proves the sign assertion.

## Adding two sources

Use the convention that a source attached by X has projective radical X,
and that the new projective at the source is Pₛ. The old modules inflate
by zero. First attach a source s by a finite injective cogenerator I.
Adjoin Pₛ to the inflated family N. The result N′ over Γ′ is self-orthogonal
of projective dimension at most two, since the old projective resolutions
remain projective and Pₛ restricts to I. Its right orthogonal is D inflated
by zero. Indeed vanishing against Pₛ means the s-coordinate complex is
acyclic, and the old subdiagram then gives a quasi-isomorphism. Thus the
new line has generator z′ with old values z and new value zero.

Take a map f:P→Q as in test 1. Over Γ′ use the monomorphism

    P → Q ⊕ Pₛᵃ

given by f and the maps P→I from a basis. It is monic by cogeneration.
For its cokernel V, pd V≤1 and Ext¹(V,N′)=0 by construction. Attach one
more source t by V and coinduce N′ to the new algebra, adjoining the
simple at t. Coinduction here has t-coordinate RHom(V,−), and is fully
faithful as the right adjoint to exact restriction with identity counit.
It sends N′ to an ordinary module. This module is an extension of copies
of the simple at t by the old inflated N′. The new simple is injective
and has projective dimension at most two. It is left orthogonal to the
coinduced modules by adjunction. These facts give again a basic self-
orthogonal family one short of full rank and of projective dimension at
most two.

The new right orthogonal is the coinduction of the previous one.
Indeed the unit into coinduction of the restriction has cone supported
at t, hence in the thick subcategory generated by the simple at t.
For an object in the right orthogonal of that simple the cone remains
in the same orthogonal and therefore vanishes. Thus the prescribed pair
persists. The new line has old values z′ and t-value

    χ(V,z′)=z(Q)−z(P).

This follows directly from the projective presentation of the simple at
t, or from the coinduction formula. Since it has a positive old entry the
sign assertion proves test 1.

## The opposite test

Write C for a minimal projective resolution of N in degrees −2 through
zero. The three-term projective complex
C′=Hom_Γ(C,Γ)[2] over Γᵒᵖ is presilting, with H⁰(C′)=Ext²_Γ(N,Γ).
Its right orthogonal is anti-equivalent to D by vector-space duality.
Indeed RHom(C′,Z) computes C⊗_Γ Z up to shift, dual up to shift to
RHom_Γ(N,Dₖ Z).

Use the [three-term diagram construction](../../self-orthogonal-pathologies/notes/2026-12-04-002823-three-term-presilting-and-one-sided-approximations.md#three-consecutive-projective-terms).
View the summands of C′ as modules over the three-position diagram algebra
of complexes over Γᵒᵖ. Add all identity disks on indecomposable projectives.
This gives a self-orthogonal module L of projective dimension at most two,
one short of full rank. Its right orthogonal consists of the right
orthogonal of C′ placed at position three. In fact right orthogonality to
the disks makes the first two positions acyclic, so the last-position
subcomplex is a quasi-isomorphism. The projective resolution of a diagram
with projective terms, tested against an object supported at the last
position, computes RHom(C′,−) up to shift. Equivalently its three terms
after applying Hom are Hom out of the three successive projective terms
of C′ with differentials by precomposition. This works termwise for a
bounded complex of targets. Thus the two objects required in the sign
test are still available and the new numerical line has generator z at
the last position and zero elsewhere, using the dual simple labels.

Dualize J→I to a map a:P→Q of left projectives. Its test on H⁰(C′)
is surjective by the hypothesis in 2. Use the diagram-projective map
from the last-position stalk of P to the sum of the last-position stalk of
Q and the identity disk on P in positions two and three, with components
a and the identity at position three. Applying Hom into L gives a
surjection. For the C′ component this is exactly surjectivity modulo the
image of the last differential, by projectivity of P and Q. For the disks
it is immediate. Test 1 for L gives z(I)≤z(J), as claimed.

## Application to the corner question

In the notation of [the two orthogonality conditions](2027-01-01-005206-two-orthogonality-conditions-for-corner-summands.md),
suppose the excess h=r−n is positive and g=h+1. Then the coinduced sum
N over Γ has n(Γ)−1 summands. Each of the g≥2 perfect Γ-simples T killed
at e satisfies RHom_Γ(T,N)=0. Its derived Nakayama image
Dₖ RHom_Γ(T,Γ) belongs to D by perfect duality. These images meet the
pair condition because derived Nakayama is fully faithful on perfect
complexes. All the tests therefore apply. To compute the line, one may
use any such Nakayama class which is nonzero. At least one is nonzero
because the Euler form on the span of the g simples is nonzero by
the argument with a quotient-projective module in the linked note.
In particular all these restrictions are necessary in the first remaining
case d=4, where g=b=2 and h=1.
