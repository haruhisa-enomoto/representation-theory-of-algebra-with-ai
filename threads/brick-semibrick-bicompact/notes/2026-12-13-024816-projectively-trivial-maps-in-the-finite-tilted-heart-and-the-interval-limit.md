# Projectively trivial maps in the finite tilted heart and the interval limit

Date: 2026-12-13T02:48:16+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum model](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
over an algebraically closed field, at the non-functorially finite
torsion pair (t,f) with a nonzero strict separator θ. Write h for
the HRS heart f[1]*t in the bounded derived category of finite
left B-modules, H for the [large heart](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md),
D for k-duality and R for the [original interval limit](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md).
Do not assume its simple sizes escape.

In h let P be the ideal of projectively trivial maps. A map into X
belongs to P if it lifts through every epimorphism onto X,
equivalently if its pullback on Ext¹ against every object is zero.
Let I be the dual ideal of injectively trivial maps. Count powers
of an ideal by sums of composites.

## The criterion

For each X∈h the following two conditions are equivalent.

* P(−,X)=0.
* I(X,−)=0.

The objects satisfying them form a subcategory closed under finite
sums, subobjects and quotients. For U∈f the object U[1] satisfies
them exactly when U admits an R-action over B. For T∈t the object
T satisfies them exactly when T admits such an action. Moreover
in H the sum of all images in B[1] of maps in P is precisely

    R/B ↪ B[1],

with quotient R[1].

Consequently all of the following are equivalent.

1. The simple restrictions of the original interval algebras
   stabilize.
2. Some nonzero X∈h satisfies the two conditions.
3. P is nilpotent as an ideal of h.
4. I is nilpotent as an ideal of h.

In the other case every nonzero X∈h admits a nonzero composite of
arbitrarily many projectively trivial maps ending at X and a nonzero
composite of arbitrarily many injectively trivial maps starting
at X. Thus this distinction in the behavior of R can be made
intrinsically in the small tilted heart at the cut.
There is no
finite-length assumption on h.

## Testing the ideal

In a Hom-finite abelian category P(Y,−) sends epimorphisms to
surjections. Indeed among the maps Z→X which are epic there is one
for which the induced image on Hom from Y is P(Y,X). These images
are downward directed by pullbacks, so use minimum dimension.
For a given epimorphism W→X first choose such a Z→W. Every map
in P(Y,X) lifts to Z, so its lift to W through Z is in P(Y,W).
In particular P(−,X)=0 is preserved by quotients. Preservation
by subobjects and finite sums follows from the ideal property.

Use classical full chambers approaching θ from strictly below
coordinatewise as in the [interval construction](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md).
Write M for a tilting generator there, N for τ M, where τ is
Auslander–Reiten translation. The chosen presentation of M is a
projective resolution and its Nakayama image is isomorphic to N[1].
In fact Hom(M,B)=0 by the signs at the regular module, and
the dual test on DB gives the first assertion. One has M∈t, and
each fixed T∈t belongs to Fac M eventually, by the strict signs on
its finitely many quotient classes.

Each fixed X∈h is an epimorphic image in h of a sum of copies
of M for all sufficiently late choices. For T∈t take the evaluation
from copies of M. Its ordinary kernel is in Fac M by applying
Hom(M,−) and using the tilting torsion pair. Thus the map is epic
in h. For U∈f an ordinary surjection from a finite free module
gives an epimorphism onto U[1] from copies of B[1], since B∈f.
The tilting sequence

    0 → B → M₀ → M₁ → 0,              M₀,M₁∈add M,

gives the epimorphism M₁→B[1]. For a general X lift maps to H⁰X
over the sequence with kernel H⁻¹X[1] in h, using projective
dimension at most one for M. Together with the maps to the
kernel this gives the assertion. Hence P(−,X) is detected with
these sources M by precomposition.

Write tN for the torsion radical and fN for the quotient. We have

    D P(M,X) ≅ im( Hom(X,N[1]) → Hom(X,(fN)[1]) ),                 (1)

where these Hom spaces are in the derived category. Indeed the
Nakayama pairing identifies D Hom(M,X) with Hom(X,N[1]).
Annihilating P(M,X) amounts to taking the span of the composites

    X → Y[1] → N[1],           Y∈h.

This follows by dualizing the pullback tests, since Ext¹ in the
heart is derived Hom into the shift. Every Y→N factors through H⁰Y
and hence through tN. Conversely take Y=tN. This identifies the
annihilator with the image of Hom(X,(tN)[1]), proving (1).

All the maps on the right of (1) are injectively trivial. Indeed
Hom(Z,N[2]) is dual to Hom(M,Z[−1]) and so vanishes for Z∈h.
This proves that I(X,−)=0 implies P(−,X)=0. Use the same proof in
the opposite heart under X↦(D X)[1]. Here the lower choices come
from the upper chambers of the original construction, with the
opposite pair (D f,D t) and separator −θ. This proves equivalence.

## The trace in B[1]

Use faithful classical intervals with lower generators M_j as
above, upper classes containing t, algebras S_j of natural
operators, and R=colim S_j. Since R/B is a directed union from
t and R∈t^⊥ on the left, the inclusion in the statement is an
exact sequence in H with quotient R[1].

At X=B[1] formula (1) identifies P(M,B[1]) with D(fN) inside
Ext¹_B(M,B)=D N. Every such element is the connecting class of
some M→R/B. Indeed by the [tensor calculation](2026-12-12-224121-the-image-of-the-interval-limit-and-maps-between-tilting-generators.md)
the projection N→fN gives a bimodule map

    M⊗ₖD(fN) → R/B

for which the connecting classes are exactly the functionals on N
obtained from fN. This applies to any of the lower choices M.
By the epimorphisms from sums of M all images of maps in P into
B[1] therefore lie in R/B.

For the reverse inclusion, S_j/B belongs to Fac M_j and we can
cover it in h by copies of M_j as above. Every map M_j→S_j/B
has connecting class in D(fN_j). Indeed tN_j belongs to the
defining interval, being in t and receiving no maps from M_j.
All maps B→tN_j extend to S_j by evaluation. The connecting
class consequently pushes to zero along each of these maps.
Pairing with the inclusion tN_j→N_j by Nakayama duality gives
the assertion. Thus the composite S_j/B→R/B→B[1] has image
contained in the stated sum. Take the filtered colimit in H,
which on this system in t is the ordinary one by finite type.
This gives equality. We do not assert that every individual map
into the trace belongs to the ideal.

## Ordinary modules and nilpotence

For U∈f, vanishing of P(−,U[1]) is equivalent to every B→U
inducing zero on the trace just computed. Necessity follows by
postcomposition. For sufficiency use the epimorphism from copies
of B[1] to U[1] and surjectivity on P from any fixed source.
This is exactly the condition that every map B→U extend to a
B-map R→U. Extensions are unique since Hom_B(R/B,U)=0. If
φ_u extends the map taking 1 to u, then r u=φ_u(r) defines
the action, by uniqueness applied to the maps r↦φ_u(rs) for
fixed s. An action always supplies such extensions. The dual
statement for T∈t follows from the equivalence of the two
conditions, since the opposite intervals give the opposite
algebras by vector space duality.

If a nonzero X satisfies the conditions, at least one of H⁻¹X[1]
and H⁰X does as well by subquotient closure. Thus R has a nonzero
finite module, which forces stabilization by Claim 94. Conversely
under stabilization all sufficiently long labels admit R-actions
by that claim, since they admit the action of any one fixed
sufficiently late interval. Thus each such positive label and
the shift of each such negative label satisfies the conditions.

In fact these signed long labels filter every object of h. For
a shorter positive label take an ordinary surjection from a
sufficiently long positive label. Its kernel belongs to f and
its shift is the cokernel in h. Each negative factor of this
kernel has strictly smaller absolute θ-value than the shorter
positive label. Dually embed a shorter negative label in a
sufficiently long one. The argument uses the
[fixed-label maps](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Induct on the finitely many absolute values of the short labels,
then use ordinary relative-simple filtrations and the two
cohomologies in h.

Thus under stabilization there is a fixed m such that
Pᵐ(−,B[1])=0. Indeed take m to be the filtration length just
obtained for B[1]. Any projectively trivial map into a filtered
object factors into the penultimate subobject since there are
no such maps into the last quotient. Iterate with the preceding
arrows of a composite, using the ideal property. Each power Pᵐ
still sends epimorphisms to surjections in its last variable by
lifting the last arrow. Thus Pᵐ vanishes into all subquotients of
finite sums of B[1]. These include all U[1] with U∈f as above and
all T∈t. For the latter use an ordinary projective presentation
with kernel K∈f to embed T into K[1] in h. Consequently P²ᵐ=0
on h by the two cohomologies. Use duality for I.

Finally if every nonzero X has P(−,X) nonzero, the same holds for
all powers. Take a nonzero map Y→X in P with image Z. A nonzero
composite of the preceding length into Z lifts to Y by the
epimorphism property on that power. Composing gives the induction.
Use duality again. This proves the criterion.

## Canonical implications

Claim 94 has an equivalent formulation in the finite tilted heart.
It distinguishes the two alternatives without deciding which occurs.
The criterion does not use the disputed short-extension inference.
