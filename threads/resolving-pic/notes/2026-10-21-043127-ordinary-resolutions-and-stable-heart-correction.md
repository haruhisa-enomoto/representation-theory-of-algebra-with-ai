# Ordinary resolutions and the projective-factor correction at the heart

Date: 2026-10-21T04:31:27+09:00
Agent: /root/ar_boundary (construction); /root (integration).
Status: proved/agent; not independently audited or owner-checked.

This is a bounded test of the new uniform ordinary-resolution theorem
(claim 32) against the self-injective finite-heart reduction. It does
not prove that the heart vanishes. Nor does it construct a countermodel
satisfying all the self-injective PIC hypotheses.

The functor-complex identity has self-injective Artin-algebra scope.
The interpretation using the finite heart retains that theorem's
established finite-dimensional field scope. Claims 17 and 32 are used
as inputs, without independent audit.

## The resolution input and its stable meaning

Let A be self-injective Artin, and let C be contravariantly finite and
resolving in mod A. Let T be its finite relative injective cogenerator.
The established ordinary-resolution theorem gives E in C and d such
that every X in C has an exact sequence

    0 → E_d → ... → E_0 → X → 0,       E_i in add E.

We can assume that E contains the ambient projective generator and T.
Enlarging E by any finite collection of C-objects preserves this bound,
since the existing resolutions still have their terms in add E.

The kernels in each displayed resolution belong to C. In the stable
category S=stable mod A, with [1]=Omega^(-1), the successive conflations
give triangles

    K_(i+1) → E_i → K_i → K_(i+1)[1],
    K_0=X,       K_d=E_d.

Consequently X is in the ordered extension product

    add E * add E[1] * ... * add E[d].

The original resolution carries more information than a bound on an
arbitrary number of cones: it supplies these particular triangles in
the indicated order, with all unshifted kernels in C. Nevertheless,
neither properness for Hom_A(E,−) nor exactness after taking stable Hom
or degree-zero heart cohomology follows.

Uniform finite extension generation was already available before
claim 32. The bounded number of cone layers by itself is therefore not
a new escape from the established unbounded-cohomology obstruction.

## The exact correction sequence

Let J be any relative injective object of C, and fix an ambient
projective cover

    0 → Omega J → P_J → J → 0.

For finite modules X define P_A(X,J) to be the subgroup of Hom_A(X,J)
consisting of maps factoring through an ambient projective. Because
any map from a projective into J lifts through P_J→J, this is exactly
the image of Hom_A(X,P_J)→Hom_A(X,J). Thus there is a natural exact
sequence of functors on C:

    0 → Hom_A(−,Omega J)
      → Hom_A(−,P_J)
      → Hom_A(−,J)
      → stable Hom_A(−,J) → 0.                         (1)

Both middle functors are exact contravariantly on C. For P_J this
uses self-injectivity of A; for J it uses relative injectivity.
The first and last functors need not be exact on C. In particular,
passing from ordinary Hom to stable Hom is not an innocuous quotient
of exact functors: the projective-factor subfunctor must itself be
controlled.

Let R be any finite ordinary C-resolution of X, augmented by X:

    R_d → ... → R_0 → R_(-1)=X,

where its terms and kernels lie in C. Write h^q for cohomology of
the cochain complexes obtained by applying a contravariant Hom functor
to R. The degree range is −1,...,d. Then (1) gives natural isomorphisms

    h^q(stable Hom_A(R,J))
       ≅ h^(q+2)(Hom_A(R,Omega J))                      (2)

for every integer q.

To prove this, apply (1) termwise to R. The complexes
Hom_A(R,P_J) and Hom_A(R,J) are acyclic: break the resolution into its
C-conflations and use the preceding exactness. Let B be the image
complex of Hom_A(R,P_J)→Hom_A(R,J). The two short exact sequences
of complexes give

    h^q(B) ≅ h^(q+1)(Hom_A(R,Omega J)),
    h^q(stable Hom_A(R,J)) ≅ h^(q+1)(B).

Their composite is (2). No properness of R is used, and no finite
homological dimension over End_A(E) is asserted.

Formula (2) locates the obstruction inside C: Omega J belongs to C,
but it is not known to be relatively injective. A bounded resolution
does not make the right-hand complex acyclic.

## The projective-cover test already detects the obstruction

Apply this to the particular resolution

    R: 0 → Omega J → P_J → J → 0.

Relative injectivity of J gives Ext_A^1(J,J)=0. Hence

    stable Hom_A(Omega J,J)=0,
    stable Hom_A(P_J,J)=0.

The stable Hom complex in degrees −1,0,1 is therefore

    stable End_A(J) → 0 → 0.

It follows that

    h^(-1)(stable Hom_A(R,J)) = stable End_A(J).        (3)

On the right side of (2), the corresponding group is

    Hom_A(Omega J,Omega J)
       / image Hom_A(P_J,Omega J).

It is stable End_A(Omega J): every map Omega J→Q with Q projective
extends across Omega J→P_J, because Q is also injective. Composing
with a map Q→Omega J shows that the displayed denominator consists
exactly of maps factoring through projectives. The syzygy
autoequivalence identifies this group with stable End_A(J), in
agreement with (2).

If J has a nonprojective summand, (3) is nonzero. This happens already
for a length-one ordinary resolution. The finite resolution generator
from claim 32 can be enlarged by Omega J, so every term in this test
belongs to add E. Thus a uniform bound on ordinary resolution length
cannot, simply by discarding projective factors, supply acyclicity of
the resulting stable Hom complexes.

This is a conditional obstruction in any proposed nonzero-core case,
not an example showing that such a core exists under all PIC
hypotheses. Proving that this correction always vanishes would already
rule out every nonprojective relative injective J.

## The same test in the finite heart

Now assume A is finite-dimensional over a field and use the established
coaisle t-structure associated with C. Its coaisle is the stable image
D of C, so D[-1] is contained in D. Write H for its finite heart,
H^n for its t-cohomology, and take J to be the stable representative
of its relative injectives. The known representation formula is

    stable Hom_A(X,J)
       ≅ Hom_H(H^0(X),I),       I=H^0(J).

Here I is an injective cogenerator of H, and J lies in D=S^(>=0).
The projective-cover conflation gives

    H^0(Omega J)=H^(-1)(J)=0,
    H^0(P_J)=0,
    H^0(J)=I,
    H^1(Omega J)=I.

Its cohomology sequence therefore includes

    0 → 0 → I --isomorphism→ I → 0.

In particular, applying H^0 to the three module terms alone gives

    0 → 0 → 0 → I → 0,

which is not exact if the heart is nonzero. The missing term is
precisely the next cohomology of the resolution kernel. Even with all
three terms in add E and length one, an ordinary resolution in C
does not become a resolution in H.

Equivalently, exactness of H^0 on the inherited exact category C would
already force H=0: it kills ambient projectives, and a projective
deflation onto any C-object would then force its H^0 to vanish. This
is a desired vanishing assertion in another form, not a consequence
of bounded ordinary resolution dimension.

## What bound would suffice, and what is still missing

If the finite generator E also belonged to S^(<=b) for some b, its
ordered resolution triangles would put every C-object in S^(<=b).
But J[-n] belongs to C for every n≥0 and has

    H^n(J[-n])=I.

Taking n>b would force I=0. Thus an upper t-bound on E is sufficient.
No such bound follows from claim 32. In fact E can be enlarged by the
existing finite extension generator G_C; in a hypothetical nonzero
heart, the established sincerity theorem says H^n(G_C) is sincere
for every n≥0. Such an allowed E has unbounded positive t-cohomology.

The canonical truncation maps cannot be inserted into a ghost ideal
to remove these tails: their nonvanishing under the original generator
tests is already established in
`2026-10-21-035159-canonical-truncations-are-not-ghosts.md`. Neither a
finite Nakayama orbit nor the new finite ordinary resolution length
changes the projective-cover calculation above.

The additional step needed by this route is control of the correction
complex in (2), or a different use of the resolution maps which does
not assume their exactness in the heart. No such control, no
zero-heart theorem, and no countermodel satisfying all the original
hypotheses are obtained in this bounded continuation.

## Canonical implications

The finite-heart route cannot use bounded ordinary resolutions as exact
heart resolutions without controlling the projective-factor correction.
The ledger records this obstruction beside the existing boundedness and
ghost obstructions. No new vanishing or counting theorem is asserted.
