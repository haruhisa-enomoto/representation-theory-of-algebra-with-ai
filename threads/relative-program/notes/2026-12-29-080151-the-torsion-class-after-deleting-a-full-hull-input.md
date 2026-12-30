# Deleting the whole input gives a torsion class with all the injectives

Date: 2026-12-29T08:01:51+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be essentially small, idempotent-complete and extriangulated,
Hom-finite over a commutative Artinian ring with bilinear extensions,
enough projectives P and injectives I, and AR–Serre duality

    τ : C/[P] ≃ C/[I],          D 𝔼(Y,X) ≅ (C/[I])(X,τY).

Here D is Artin duality and brackets mean the ideal of factorizations.
Use Q,S for closure under deflation targets and inflation sources,
including zero, and H for closure both ways. Count full replete
additive families by their number of indecomposable types.

Here is a shorter proof of the full-hull bijection.
We use the costable recursion.
A single quotient, temporarily deleting the **entire** input,
both balances the numbers of projectives and injectives and gives
the approximations needed after deleting just the injectives.

## 1. The quotient

Take a finite Q-closed family T with H(T)=C. Thus I ⊆ T and each
X inflates into T, since H(T)=S(T). For an additive category of
finite type write mod for its finite contravariant modules.
Use the relative quotient

    E = C/[T],       J = add{τt : t in T},       Λ = E|J.

We use zero for τ of a projective and take representatives without
injectives. Thus Λ is the full category on J in E, equivalently
one can use the endomorphism algebra of a basic generator. For
relative deletion
retain extensions vanishing on pullback from and pushout to T,
then pass to the quotient. This gives E enough projectives and
injectives and AR–Serre duality. Its two boundaries are

    P_E = (P ∪ τ⁻¹(T ∖ I)) ∖ T,           I_E = τ(T ∖ P) ∖ T.

In particular I_E is precisely J up to additive closure.

**Proposition.** F(X)=D E(X,−)|J is an exact equivalence of E
onto a torsion class U in mod Λ with the ordinary short exact
sequences. It contains all injectives of mod Λ.

To see this, the functor T→Λ given by τ and projection is full,
since I ⊆ T. Restriction embeds mod Λ fully faithfully into mod T.
For X choose a conflation

    X ─i→ a ─f→ b,          δ in 𝔼(b,X),        a,b in T,

with i a left T-approximation. Append such an approximation to
an inflation into T and use Q-closure. Then for t in T

    F(X)(τt) ≅ im(C(t,b) → 𝔼(t,X)) = coker C(t,f).                 (1)

Indeed the image is the kernel of pushforward by i and its dual
is the quotient of (C/[I])(X,τt) by maps extending along i,
precisely the maps through T. The description as an image is
natural in X by this calculation. A map between the cokernel
modules lifts to a square of the presentations in T, hence to
a morphism of conflations. This gives fullness. If F kills
X→Y, its pushforward kills δ by (1) at b, so the map factors
through a. This gives faithfulness.

For completeness the [presentation test](2026-12-27-172101-a-torsion-class-detects-one-sided-hulls.md#1-presentations-and-the-quotient)
identifies the image in mod T with

    {}^⊥(D C(p ⊕ l,−)|T),

where p is projective deflating onto a generator of T and l represents
the inverse translate of that generator modulo injectives. Indeed in
any presentation by f:a→b, membership means that C(p ⊕ l,f)
is onto. Lifting from p makes f a deflation by cancellation.
Lifting from l is equivalent by the AR pairing to the first map
being a left T-approximation. This proves the description, hence
quotient and extension closure in mod Λ. The injectives of mod Λ
are the evaluations F(J).

For a conflation X→Y→Z in E the sequence 0→F(X)→F(Y)→F(Z)
is exact by the injective test. In fact **every C-deflation**
Y→Z gives a surjection at the last step. Push the chosen
conflation for Y along it, giving Z→a′→b. The common-source
construction gives a deflation a ⊕ Z→a′. Precomposing with the
deflation a ⊕ Y→a ⊕ Z makes it factor through the component
a→a′, which is therefore a deflation. So a′ belongs to T.
The new first map remains a left T-approximation by pushout,
and (1) gives a surjection using the common b.

Finally all ordinary extensions in the image come from E.
Choose a conflation X→j→X′ with j in J. Its image embeds F(X) into
an injective with cokernel F(X′). Each extension
of F(Z) by F(X) is a pullback along some F(Z)→F(X′). Lift this
map by fullness and pull back the extension in E. The resulting
diagram of short exact sequences realizes the prescribed class.
This proves the proposition.

## 2. Counting the two boundaries

Here is the elementary module fact needed. If a torsion class U
in mod Λ contains all injectives and has enough projectives for
its ordinary exact structure, it has precisely rank Λ many
indecomposable projectives. The zero algebra is allowed.

For any such projective q consider h_q=length Hom(q,−) on U,
taking length over the base ring. It is a linear combination of
the n=rank Λ composition coordinates. Indeed q has projective
dimension at most one in mod Λ. Embed any module in an injective,
whose quotient still belongs to U, and use Ext¹(q,U)=0 to
dimension shift. Thus h_q on U equals the Euler characteristic
computed from a projective resolution.

These functions are independent. On any finite list of distinct
indecomposable projectives of U, fix a member p. Choose a map
a→p from a sum on the list realizing exactly the radical maps
from each member, by taking generators. Let b be the U-radical
of its ordinary kernel, the largest submodule belonging to U.
Then on this list

    h_q(p) − h_q(a) + h_q(b)

is zero except for a positive entry at p, by evaluating the
map and taking its kernel. There are therefore at most n types.

Conversely, every ordinary projective e has a left approximation
e→q₀ by the now finite projective family of U. This approximates
all of U by lifting along its projective deflations. It is monic
since U contains the injectives. Its cokernel q₁ belongs to U
and is projective there by the approximation and the Ext sequence.
Thus h_e=h_{q₀}−h_{q₁} on U. The n functions for indecomposable
ordinary projectives are independent there, since every module
is a difference of two objects of U on composition vectors, using
an embedding into an injective again. This proves the fact.

Apply it to §1. Thus |P_E|=|I_E| is finite. Undoing the deletion
of T gives

    |P| = |I| < ∞.

Indeed all but finitely many old boundary types survive. If c
translation pairs have both endpoints in T, the two formulas give

    |P_E| = |P ∖ T| + |T| − |I| − c,     |I_E| = |T ∖ P| − c.

Subtract to obtain the equality.

## 3. Deleting just the injectives

Put L=C/[I] with the relative structure and V=T ∖ I in L.
The factorization test
identifies the full-hull Q-closed families upstairs with Q-closed
families in L by this deletion. In L the projectives are P ∖ I
and the injectives are τ(I ∖ P).

**The hull B of V in L is functorially finite.** Indeed B=S_L(V).
Membership of X means precisely that every map from X to τI in L
factors through V. As L/[V]=E additively, (1) gives

    X ∈ B   iff   F(X) vanishes at the images of τI in Λ.

In U this is just annihilation by the ideal K through those
vertices. The left approximation of M in U is M→M/MK by
quotient closure. The right one is the inclusion of the sum of
the images from the indicated subcategory, since this sum is
finite, is a quotient of a sum in U and is killed by K.
Lift both approximations from L/[V] to L and append the
corresponding V-approximations to absorb maps through V.
This proves the assertion.

## 4. The bijection

A functorially finite hull inherits all the hypotheses by
restriction to a hull.
In brief, minimal left approximations of projectives give enough
projectives, and dually for injectives. Right approximations of
the domains of right almost split maps, followed by minimalization,
supply right almost split deflations at nonprojectives by
cancellation. Dualize and apply the almost split pairing.

Induct on the input size for the bijection between the full-hull
families. If both lists are empty there is nothing to prove.
Otherwise §2 or its dual gives finite equal boundary sizes.
When these sizes are positive delete I, use induction on V
inside B and obtain an S-closed family of the same size in L
with hull B. Transport by
τ⁻¹ to C/[P] and restore P. Indeed τ identifies the projective
and injective testing families in the two relative quotients, so
it preserves both closures by factorization. Restoring P gives a
full-hull S-closed family. Section 2 gives equality of sizes.

The reverse construction starts at a full-hull S-closed family,
deletes P, transports by τ, applies the inverse recursion inside
the resulting hull, and restores I. Section 3 applies in this
direction by duality and transport. Thus all recursive calls
are made on the same hull in L from the two ends. Only the
additive equivalence and identification of the two testing families
are needed for this transport.

If the boundary removed is empty, enough injectives gives
S(0)=C, so [partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md)
S(0)≃Q(0) and finiteness of T imply C=Q(0)=T. The other side is also forced. The dual
base case is identical. This completes the proof.

In particular, whenever P and I are finite, the relative
costable category has functorially finite hulls for all its
finite Q-closed and S-closed families, by §3 and its transported
dual. The argument uses only finite inputs.
