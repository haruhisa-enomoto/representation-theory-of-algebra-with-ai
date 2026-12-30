# Finite-field ARC and Tachikawa: descent and delayed detection

Date: 2026-11-11T11:52:02+09:00
Agent: OpenAI Codex /root
Status: proved/agent for the deductions below; not independently audited or owner-checked

## Scope

This is a directed investigation of ARC and Tachikawa II over finite fields.
Neither conjecture is resolved here. All modules are finite left modules.
The existing infinite-order counterexamples are used at their recorded
evidence level, not independently re-audited. No publication novelty is claimed.

The intended arithmetic intuition is that finite coefficient fields prevent
an infinite scalar orbit. The investigation tests whether this forces a
homological return. Two distinctions are essential: the dimensions of
syzygies need not be bounded, and finitely many Ext conditions do not capture
all positive degrees uniformly as the field and algebra vary.

## 1. Rigidity descends geometrically

Let k be a field, A a finite-dimensional k-algebra, K/k an extension and M
a rigid d-dimensional A_K-module, where rigid means Ext^1(M,M)=0.
In a common algebraically closed overfield Omega of K, let kbar denote
the algebraic closure of k inside Omega. There is a finite algebraic
extension k'/k inside kbar and an A_k'-module N such that

    M_Omega is isomorphic to N_Omega.

This is geometric descent; it does not assert that k' embeds into K.

Proof. The representation scheme rep_d(A_kbar) has finitely many
irreducible components. At a rigid representation the tangent space equals
the tangent space to its change-of-basis orbit. The stabilizer is the unit
group of its endomorphism algebra and is smooth. Thus the orbit is open
in the representation scheme near that point, hence is an open orbit.
The elementary tangent argument is also recorded in the
[bounded-rigid-syzygy note](../../homological-implications/notes/2026-09-13-050726-one-noncyclotomic-factor-and-rigid-self-ext-detection.md), Section 1.

The kbar-points of a variety over kbar are Zariski dense after any
algebraically closed extension: expand a polynomial with coefficients in
the extension in a finite kbar-linearly independent coefficient basis to
reduce this assertion to density over kbar. Consequently the open orbit of
M_Omega contains a point defined over kbar. Its finitely many matrix entries
belong to one finite extension k'/k. This is N.

Ext in every degree commutes with scalar extension, by a resolution with
finite projective terms. Projectivity is reflected by field extension:
a nonsplit finite free presentation has a nonzero extension class which
remains nonzero. Therefore all positive self-Ext vanishing, regular-target
Ext vanishing, and nonprojectivity transfer between N and M geometrically.

In particular, for a fixed prime p the following statements are equivalent,
separately for ARC and for Tachikawa II:

1. The conjecture holds for every finite-dimensional algebra over F_p
   (self-injective algebras for Tachikawa II).
2. It holds over every finite extension of F_p.
3. It holds over every field algebraic over F_p.
4. It holds over every K for every algebra A_0 tensor_k K with k algebraic
   over F_p and A_0 finite-dimensional over k (self-injective in the TC2 case).

For 1=>2, regard a finite-extension algebra and module simply as objects
over F_p. Their underlying ring, projectivity, and Ext groups do not change;
dimensions grow by the extension degree. For 2=>3 descend the finitely many
structure constants to a finite field; faithful scalar extension reflects
each vanishing and projectivity. For 2=>4 first descend A_0 to a finite
field, then use the rigidity descent above on a putative counterexample.
Self-injectivity also descends: D(A) is projective exactly when A is
self-injective, and this condition is preserved and reflected by extension.
The reverse implications are inclusions of scopes. The same argument works
with symmetric algebras throughout, using descent of the symmetrizing form.

This is an equivalence, not a proof of its assertions. In particular,
restriction of an A_k'-module to A need not preserve self-orthogonality:
the valid restriction above keeps the algebra's underlying ring too.

## 2. A fixed algebra has a finite rigidity-based detection cutoff

For any fixed finite-dimensional A/k and d there is an integer N(A,d)
such that, over every field extension K/k, every d-dimensional A_K-module M
satisfies

    Ext^i(M,M)=0 for 1<=i<=N(A,d)
        => Ext^i(M,M)=0 for every i>0.

There is an analogous cutoff with M direct_sum A_K in the target.
No projectivity conclusion is included without ARC or TC2.

Proof. There are only finitely many rigid d-dimensional geometric orbits:
each is open in an irreducible component, and two distinct open orbits
cannot occupy the same component. For each rigid orbit which is not
self-orthogonal, choose its first nonzero positive self-Ext degree. Take
the maximum of this finite list and 1. Geometric rigidity descent puts
every module passing degree one into this finite list of orbits, and
faithful scalar extension transfers all the Ext conditions. For the
ARC version include the first nonzero regular-target degree when it exists.

The proof supplies existence, not an algorithm or numerical value. In
particular, detecting an orbit which vanishes in all degrees is still the
original homological difficulty.

## 3. No cutoff depending only on dimensions works over finite fields

Here is a general spreading argument, which also proves a stronger
fixed-characteristic version. Choose a vector-space basis of an algebra
A over Q or F_p(t), together with matrices for M. Their multiplication,
unit and action constants define free models over a localization R of
Z or F_p[t]. Associativity and the module identities hold identically.
If A is symmetric, include a symmetrizing functional and invert its
pairing determinant. All fibers then remain symmetric.

To preserve nonprojectivity, use the canonical free surjection A^d -> M
given by a basis of M. An A-linear section is a solution of a finite
inhomogeneous linear system. There is no solution generically. Invert
nonzero minors realizing the generic ranks of its coefficient and
augmented matrices; these ranks remain unequal in every remaining fiber.
Thus every remaining module is nonprojective.

Use the ordinary bar resolution P_i=A tensor_k A^(tensor i) tensor_k M.
After applying Hom_A(-,M) or Hom_A(-,A), its cochain terms are finite free
R-modules. Every fiber is the corresponding bar cochain complex. For
degrees through N, invert minors realizing the generic ranks of the
finitely many differentials involved. All larger minors vanish
identically, so ranks agree exactly with the generic ranks and the
specified cohomology groups vanish in every remaining fiber. This uses
only a finite initial segment, separately for each N.

Over Z a localization removes finitely many primes, proving the rational
assertion with exactly the dimensions of Claim 24. The models here use
multiplication tables; they are not asserted to be every coefficientwise
reduction of an arbitrary redundant quiver presentation.

**Fixed characteristic.** Fix any prime p. By
[Claim 3](../CLAIMS.md#3-symmetric-tachikawa-ii-and-arc-counterexamples-over-every-field-with-an-element-of-infinite-multiplicative-order)
there is a symmetric counterexample (A,M) over F_p(t). Fix its dimensions
a_p and d_p once and for all. For every N, the preceding argument gives a
nonzero polynomial g_N(t) such that all fibers with g_N(t)!=0 are
symmetric, nonprojective, and satisfy the ARC vanishings through N.
Every F_(p^r) with more elements than deg(g_N) contains an eligible value
of t. Thus even in one fixed characteristic and with fixed algebra and
module dimensions, arbitrarily long vanishing windows occur over finite
extensions. The dimensions do not depend on N or r. No exact values of
a_p and d_p are claimed here.

Consequently a finite-degree projectivity test cannot depend only on
algebra dimension, module dimension and characteristic, independently of
field size. It cannot depend only on the two dimensions even if one
restricts to prime fields. A cutoff depending on the actual algebra is
not contradicted. These are existence theorems, not computed finite-field
examples or certified first-nonzero-degree formulas.

## 4. Why the recurrence and automorphism routes do not yet prove TC2

Bounded minimal syzygy dimensions plus rigidity and eventual self-Ext
vanishing imply projectivity over every field, as proved in the linked
bounded-rigid-syzygy note. Thus boundedness would resolve the target, but
finite-field counting alone supplies no such bound.

This failure is concrete even over F_2: the
[24-dimensional symmetric exterior cover](../../homological-implications/notes/2026-09-09-181902-exterior-covers-and-unbounded-compatible-rigid-syzygies.md)
has a rigid simple S whose syzygies are all rigid with

    dim Omega^n S = 2n^2+4n+1.

It has Ext^3(S,S) of dimension 10, so is not a TC2 counterexample.
It rules out using rigidity and finite coefficients alone to bound
syzygy dimensions. Even arbitrarily many compatible rigid summands exist
over that same finite-field algebra.

Likewise, the finite order of algebra automorphisms over finite fields
does not control the order of syzygy. For symmetric algebras the Nakayama
automorphism is already trivial, while the displayed example still has
unbounded syzygies. A full self-orthogonality argument must use more than
these two finiteness observations.

## 5. Remaining target and source boundary

The unresolved target is: a nonprojective module over a finite-field
self-injective algebra has a positive self-extension. The present attack
does not establish an arithmetic recurrence or a growth obstruction using
the full infinite Ext hypothesis. The dimension-only finite-test route is
now excluded by Section 3; the fixed-algebra route in Section 2 remains
non-effective. General ARC is also unresolved.

Local catalog lookup preceded public source checks. Focused web searches
for finite-field Tachikawa, rigidity descent and bounded Betti arguments
did not supply a verified general finite-field theorem. The public OpenAI
formalization scope at https://github.com/openai/math/blob/main/lean/docs/199.md
still concerns the transcendental field F_2(q,H_1,H_2); this is a source
scope check, not new evidence for the finite-field target. All load-bearing
counterexample inputs above are the exact linked repository records.

No new module computation, data output, independent proof audit, or paper
edit was performed. These deductions leave a precise obstruction to this
attack rather than resolving the owner's conjectural expectation.

## Canonical implications

Record the geometric descent and fixed-algebra cutoff together, and the
unbounded finite-field vanishing windows separately. Keep the finite-field
conjectures open. The owner
has authorized a finite-field directed investigation, not a new standalone
full-resolution campaign or a new mathematical thread.
