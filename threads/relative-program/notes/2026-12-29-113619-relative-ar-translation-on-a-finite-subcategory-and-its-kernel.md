# Relative AR translation on a finite subcategory and its kernel

Date: 2026-12-29T11:36:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let B be an essentially small idempotent-complete extriangulated
category, linear and Hom-finite over a commutative Artinian ring,
with bilinear extensions. Denote its extension bifunctor by 𝔼 and
use Artin duality D. Let T be an additive subcategory closed under
summands and deflation targets, with finitely many indecomposable
types. Assume every object of B inflates into T. Equivalently, T
has biclosed closure B by the [description of the hull](2026-12-29-025632-projectives-in-a-hull-and-unrestricted-deflation-presentations.md#presentations).

Let P and I denote the projectives and injectives of B. Then I ⊆ T
and B has enough injectives. Indeed repeatedly replace noninjective
summands of a generator of T by nonsplit inflations into T. These
exist by following a nonsplit inflation by one into T. All entries
are radical, so the components to still noninjective summands
eventually vanish by nilpotence on T. Cancel the zero components.
Write T̄=T/[I] and K(A) for the split Grothendieck group of an
additive category A.

**Theorem.** There is an additive functor σ:B→T̄ determined by

    T̄(−,σX) ≅ D 𝔼(X,−)|T.

If B has enough projectives, there is an exact sequence

    0 → K(P) ─ind_T→ K(T) ─σ→ K(T̄) → 0,                              (1)
    ind_T[P] = [a]−[b]   for   P → a → b,  a,b in T,

where the first map in the conflation is a left T-approximation.
In particular

    |ind P| = |ind I| < ∞.

In fact one obtains a preferred basis of K(T) indexed by the
projectives of B and the noninjective objects of ind T. Under σ the
second part maps to the negatives of the corresponding basis
vectors. Also the inflation closure of P has finite type.

There is no AR hypothesis. When B has AR–Serre duality, σ is ordinary
AR translation followed by the right adjoint to the inclusion of T̄
in B/[I], by its defining formula. In the finite-type case compare
[the iterates of the relative translate](2026-12-16-201439-following-inverse-translation-inside-one-closed-family.md).

## 1. Two kinds of defects

Use the category A of deflations f:a→b between objects of T.
Maps are commutative squares modulo those factoring through identity
arrows. Thus a homotopy is the pair (h f, g h) from f to g.
This is the usual category of these presentations in the homotopy
category. It is Krull–Schmidt. Indeed the arrow category is
Hom-finite and idempotent complete, deflations are closed under
summands by cancellation, and passing to the quotient just removes
the identity summands.

In the usual triangle structure on two-term presentations this
subcategory is extension-closed. An extension is represented by
a triangular matrix with the given deflations on its diagonal,
which is a deflation by composing two diagonal steps and a shear.
An object f:a→b is projective there precisely if

    T(a,d) = g T(a,c) + T(b,d) f    for every deflation g:c→d in T. (2)

Indeed this is the vanishing of maps from f to g[1] modulo homotopy.
We can use (2) as the definition throughout. Write R for the full
subcategory of such presentations. The injectives are the arrows
a→0, since each f fits into the triangle f→(a→0)→(b→0)
and these last two objects are injective. Thus the category is
hereditary. No silting or completion result is needed.

The contravariant defect coker T(−,f) records which arrows are
allowed. The other defect will count their projectives. Complete
f to a conflation X ─i→ a ─f→ b with extension δ. Define

    Γ(f) = ker(𝔼(b,−)|T → 𝔼(a,−)|T)
         ≅ coker(T(a,−) → B(X,−)|T).                              (3)

This is a covariant module on T̄ and is contravariant in f by the
kernel formula. Homotopies act as zero. All extension groups here
have finite length by enough injectives.

**All finite covariant modules on T̄ occur as Γ(f).** Take any
projective presentation over T with differential induced by
i:x→a. The module vanishes on I, so all maps from x to injectives
extend along i. Hence i is an inflation by cancellation and its
third term belongs to T. This yields (3).

**Every 𝔼(Y,−)|T is injective over T̄.** In the preceding presentation
the sequence

    T(b,−) → T(a,−) → T(x,−) → Γ(f) → 0

is exact. Applying Hom into 𝔼(Y,−)|T gives exactness in the middle
by the 𝔼-sequence. Thus Ext¹ out of every such module vanishes even
over T. This proves the assertion over T̄ by full faithfulness of
restriction. The formula for σ follows by duality and Yoneda.

## 2. A change of basis

From now on assume enough projectives. For each P in P choose

    P ─j→ A ─c→ B₁

with j a left T-approximation and A,B₁ in T. Append an approximation
to any inflation into T. Denote the arrow c by s(P). For a deflation
p:P→a onto a member of T extend p=v j and put

    q(p) = (v,c) : A → a ⊕ B₁.

This column is a deflation. Lift the second component from a
projective through c, then correct the first via p. Projective
deflations and cancellation suffice. Both c and q(p) satisfy
(2). For a map A→d lift its restriction to P through g, extend
the lift across j, and factor the difference through c.

Both constructions are additive on direct sums and well defined
up to isomorphism in A. Changing the extension v adds a multiple
of c. A left approximation differs from a minimal one by a zero
component, adding an identity summand to the arrow. The minimal
one is still an inflation by cancellation.

**The map K(R)→K(T) taking f:a→b to [a]−[b] is an isomorphism.**
It even has the explicit inverse

    [a] ↦ [s(P)]−[q(p)]                                              (4)

using any projective deflation p:P→a. Minimizing p leaves a
projective source and a deflation. Two minimal ones are isomorphic
by lifting and minimality. An extra summand of P adds the same
s-summand to both terms of (4). Thus (4) is well defined and is
a right inverse.

For the other direction take any f:a→b in R. Then

    q(fp) ≅ q(p) ⊕ f.                                                (5)

Indeed consider the matrix

    [ v   1 ]
    [ c   0 ] : A ⊕ a → a ⊕ B₁ ⊕ b.
    [ 0   f ]

Eliminating the identity gives q(fp) up to sign. On the other
hand (2) writes the upper-right column (1,0)ᵗ as q(p)w+h f.
Row and column operations therefore give q(p) ⊕ f.
Subtract (4) for b using fp from (4) for a using p. Equation (5)
gives [f] as required. In particular R has precisely |ind T| types.

For any inflation X→P compose with j and complete to an arrow
A→b in T. This arrow satisfies (2) by the same lifting proof as for
c, since c factors through it. Thus the first terms of the finitely
many indecomposable presentations in R contain every indecomposable
in the inflation closure of P among their summands. Here one uses
additivity and uniqueness of the first term of a deflation up to
isomorphism. An identity summand adds zero.

## 3. Removing precisely the projective lifts

We claim that Γ gives an equivalence

    Rᵒᵖ / [s(P)] ≃ inj(covariant modules on T̄).                       (6)

Here [s(P)] means the ideal through the additive closure of the
arrows s(P). First, for the chosen j the map c* from 𝔼(B₁,−)|T
to 𝔼(A,−)|T is an isomorphism by approximation and projectivity.
Consequently

    Γ(s(P))=0,        Γ(q(p)) ≅ 𝔼(a,−)|T

by projection onto the first coordinate. By (5) every member of R
is a summand of some q(p), so Γ indeed takes R to injectives.

**Fullness.** For f as in (3), a map Γ(f)→𝔼(a₀,−)|T comes from
a map w:a₀→b by pullback. To see this, compose with B(X,−)|T
and take a conflation X→a′→b′ given by a left T-approximation.
The resulting map out of B(X,−)|T is induced by an element of
𝔼(a₀,X), by the presentation with a′,b′ and exactness at
𝔼(a₀,a′). This element pushes to zero along i by evaluating at
i:X→a. Hence it is w*δ.

Take p:P→a₀ a projective deflation. Lift w p along f and extend
the lift across j to u:A→a. Then f u−w v factors through c, say
as k c. Thus (u,(w,k)) is a map q(p)→f inducing the given map.
Pass to summands using (5). This proves fullness even with arbitrary
target f in A and source in R.

Every injective is a summand of one of the displayed 𝔼(a₀,−)|T
since it occurs in (3). Fullness and Krull–Schmidt imply density.
Indeed a nonzero image of an indecomposable has local endomorphism
ring, and isomorphic nonzero images of indecomposables reflect
isomorphisms by lifting inverse maps and using locality.

**The kernel.** Given a square (u,v):g→f, suppose it induces zero
on Γ. Append a left T-approximation h:X→t to i and write
f⁺:a ⊕ t→b⁺ for the resulting deflation. There is a map
e:b⁺→b with e f⁺=(f,0) realizing, up to sign, the extension
h_*δ with first term t. The t-component of f⁺ is its first arrow.
This is the pushout construction of Nakaoka–Palu,
lines 1683–1775. Since h_*δ belongs to Γ(f)(t), its pullback
along v is zero. Hence v lifts to v⁺ along e. The difference
v⁺g−f⁺(u,0)ᵗ factors through the t-component of f⁺ by exactness.
Thus the square factors through f⁺.

Any such presentation by a left T-approximation of X receives a
map from s(P) for a projective deflation P→X. Indeed push the
conflation for s(P) along P→X. The new middle A′ is a deflation
target of A. To see this, the pushout gives a deflation A ⊕ X→A′.
Precompose by A ⊕ P→A ⊕ X and use commutativity and cancellation.
The new first arrow X→A′ is still a left T-approximation since
every map from P into T extends across j. Thus the resulting arrow
represents f⁺ up to identities. The square from s(P) has a
deflation A→A′ as first component and identity on B₁. Whenever
g belongs to R, (2) lifts the first component of any map g→f⁺
along A→A′ up to homotopy. Subtract that homotopy in both degrees.
The new square lifts, proving (6). No monicity of inflations or
epicity of deflations was used.

The nonzero s(P) for distinct indecomposable P are distinct
indecomposables, by looking at first terms. A summand with zero
first term is an identity arrow. Thus (6) gives exactly the
claimed two sets of basis elements. The map [f]↦[DΓ(f)] with
values in K(T̄) reads off the second set by Yoneda. By (4) it
takes [a] to −[σa] under the change of basis. This proves (1).

For just the basis and exact sequence one can shorten the kernel
argument. If Γ(f)=0 and f belongs to R, its first arrow is already
a left approximation by (3). The lift from s(P) applied to its
identity makes f a summand of s(P). Thus the argument appending h
is only needed for the categorical equivalence (6).

## 4. A hereditary category from one input

For completeness the same presentation category detects the
existence of projectives. Write V for the contravariant defects
coker T(−,f). The following conditions are equivalent.

* B has enough projectives.
* A has enough projectives.
* V is functorially finite in mod T.

For the first implication the matrix in (5) gives the triangle
q(p)→q(fp)→f for any f in A even when it does not split. For the second, take a
projective deflation Q→(a→0) in A. Its triangle has first term K.
The connecting map (a→0)→K[1] induces surjections to all maps
from (a→0) into g[1] for g in A, by projectivity. Equivalently a
map T(−,a)→coker T(−,K) is a left V-approximation. This follows
from the same homotopy calculation as (2), identifying these maps
with the evaluations of the defects at a. Approximating a generator
gives a generator of V by quotients of sums. This is equivalent to
functorial finiteness for a torsion class. The last implication is
[the deflation criterion, §1](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives).

Thus the category from the arrows of T has injective category T.
When it has enough projectives, replacing the injectives by the
projectives changes the basis exactly as in (1). When it does
not, the same class V governs the obstruction to matching.
