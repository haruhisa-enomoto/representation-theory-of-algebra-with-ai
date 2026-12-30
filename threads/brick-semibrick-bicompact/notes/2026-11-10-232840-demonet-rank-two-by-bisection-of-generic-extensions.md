# Demonet's conjecture in rank two by bisection of generic extensions

Date: 2026-11-10T23:28:40+09:00
Agent: Claude Fable 5.2
Status: proved/agent; independent agent audit passed ([audit](2026-11-10-234323-independent-audit-of-rank-two-bisection.md)); not owner-checked

Correction (2026-11-11, from the audit): Theorem C now says that finitely
many cones cover the planar cone. The earlier wording "only finitely many
cones meet" was too strong: infinitely many cones of the fan can contain
the ray of [E] or of [L].

## Statements

Throughout, k is an algebraically closed field of arbitrary characteristic
and Λ is a finite-dimensional k-algebra. A *2-term complex* is a complex
X = (X^{-1} --d--> X^0) of finitely generated projective Λ-modules, regarded
in K^b(proj Λ); all Hom spaces are taken there. X is *rigid* if
Hom(X, X[1]) = 0. Λ is *E-finite* if every element of K_0(proj Λ) is the
class of a rigid 2-term complex, that is, if every integral g-vector lies
in the g-fan. This is the hypothesis of Demonet's conjecture.

**Theorem A (rank two).** Let Λ have exactly two simple modules, with
indecomposable projectives P_1, P_2, and put x = dim Hom_Λ(P_2, P_1). If Λ
is E-finite, then Λ is τ-tilting finite. More precisely, there are at most
2^(x+1) - 2 isomorphism classes of indecomposable rigid 2-term complexes
with g-vector a[P_1] - b[P_2], a, b > 0, and the same holds with P_1 and
P_2 exchanged.

**Proposition B (bisection; any rank).** Let E, L be rigid 2-term complexes
with Hom(E, L[1]) = 0, and put e = dim Hom(L, E[1]). Assume

    (GR)  for all a, b >= 0 some extension of L^b by E^a is rigid.

Then, up to isomorphism, only finitely many indecomposable objects occur as
direct summands of rigid extensions of L^b by E^a, a, b >= 0. Each is a
summand of E, of L, or of one of at most 2^e - 1 further rigid objects.

**Theorem C (planar slices; any rank).** Let Λ be E-finite and let E, L be
rigid 2-term complexes with Hom(E, L[1]) = 0. Then (GR) holds for (E, L).
Hence finitely many cones of the g-fan cover the two-dimensional cone
spanned by [E] and [L], and every real point of that cone lies in the
support of the g-fan. In particular, for α, β in N^n and real s, t >= 0,
the vector s α - t β lies in the support of the g-fan.

Nothing is proved here for algebras with three or more simples.

## Lemmas

**Lemma 1 (open orbit).** Fix projectives P^{-1}, P^0, let
V = Hom_Λ(P^{-1}, P^0) and let G = Aut(P^{-1}) x Aut(P^0) act by
(g, h)·d = h d g^{-1}. Write X_d = (P^{-1} --d--> P^0). Then

    Hom(X_d, X_d[1]) = V / { β d - d α : α in End(P^{-1}), β in End(P^0) }.

If X_d is rigid, the orbit G·d is open in V. Consequently any two rigid
points of V lie in one orbit, so the corresponding complexes are
isomorphic; and for every affine-linear map φ from an affine space A to V
the set of ω in A with X_φ(ω) rigid is open.

Proof. A chain map X_d -> X_d[1] is an arbitrary Λ-map P^{-1} -> P^0, and
the null-homotopic ones are the maps β d - d α. The group G is an open
subset of an affine space, hence a smooth irreducible algebraic group. The
orbit map G -> V has differential (α, β) -> β d - d α at the identity. If
X_d is rigid this differential is surjective, so the orbit map is smooth at
the identity, hence everywhere by equivariance, hence open. Thus G·d is
open. Two nonempty open subsets of the irreducible variety V meet, so two
open orbits coincide. ∎

**Families.** For 2-term complexes E, L and a, b >= 0 put

    A_{a,b}(E, L) = Hom_Λ((L^{-1})^b, (E^0)^a).

For ω in A_{a,b}(E, L) let X(ω) be the complex with terms
(E^{-1})^a + (L^{-1})^b in degree -1 and (E^0)^a + (L^0)^b in degree 0, and
differential

    [ d_E^a    ω     ]
    [ 0        d_L^b ].

**Lemma 2.** (i) E^a is a subcomplex of X(ω) with quotient L^b. The
resulting triangle E^a -> X(ω) -> L^b -> E^a[1] has connecting morphism
the class of ω in Hom(L^b, E^a[1]), and every class arises. (ii) Every
object X with a triangle E^a -> X -> L^b -> E^a[1] is isomorphic to some
X(ω). (iii) If the class of ω vanishes, then X(ω) is isomorphic to
E^a + L^b.

Proof. For 2-term complexes every Λ-map (L^{-1})^b -> (E^0)^a is a chain
map L^b[-1] -> E^a, every morphism L^b[-1] -> E^a in K^b(proj Λ) is so
represented, and X(ω) is its mapping cone. ∎

Condition (GR) for (E, L) says that for all a, b some X(ω) with ω in
A_{a,b}(E, L) is rigid. By Lemma 1, applied to the terms of X(ω), the rigid
members then form a nonempty open subset of A_{a,b}(E, L) and are mutually
isomorphic. Write G_{a,b}(E, L) for this object.

**Lemma 3 (bisection).** Let E, L be rigid with Hom(E, L[1]) = 0, assume
(GR), and let e = dim Hom(L, E[1]) >= 1. Put W = Hom(L, E[1]) and
Z = G_{1,1}(E, L), with triangle E -> Z -> L --w--> E[1].

1. w is nonzero.
2. Hom(E, Z[1]) = 0 and Hom(Z, L[1]) = 0.
3. Hom(Z, E[1]) is isomorphic to W / (End(E) w) and Hom(L, Z[1]) to
   W / (w End(L)). Both have dimension at most e - 1.
4. If a >= b, then G_{a,b}(E, L) is isomorphic to X(ψ) for some ψ in
   A_{a-b,b}(E, Z). If a <= b, then G_{a,b}(E, L) is isomorphic to X(ψ)
   for some ψ in A_{a,b-a}(Z, L).
5. (GR) holds for (E, Z) and for (Z, L).

Proof. (1) If w = 0 then Z is E + L by Lemma 2(iii), and rigidity of Z
gives Hom(L, E[1]) = 0, contrary to e >= 1.

(2) Apply Hom(E, -) to the triangle E[1] -> Z[1] -> L[1]; the outer terms
Hom(E, E[1]) and Hom(E, L[1]) vanish. Apply Hom(-, L[1]) to E -> Z -> L;
the outer terms Hom(L, L[1]) and Hom(E, L[1]) vanish.

(3) Applying Hom(-, E[1]) to the triangle gives the exact sequence

    End(E) -> Hom(L, E[1]) -> Hom(Z, E[1]) -> Hom(E, E[1]) = 0,

whose first map is a -> a w. Applying Hom(L, -) gives

    End(L) -> Hom(L, E[1]) -> Hom(L, Z[1]) -> Hom(L, L[1]) = 0,

whose first map is c -> w c. Both images contain w, which is nonzero.

(4) Let a >= b. Split (E^0)^a = (E^0)^b + (E^0)^{a-b} and write
ω = (ω', ω'') accordingly, with ω' in A_{b,b}(E, L). The summand E^{a-b},
with its own differential, is a subcomplex of X(ω), and the quotient
complex is X(ω'). The object Z^b is X(ω'_0) for the diagonal ω'_0 built
from a representative of w, and it is rigid. By Lemma 1 the set U' of ω'
with X(ω') isomorphic to Z^b is nonempty and open in A_{b,b}(E, L). The
set of ω with X(ω) rigid is nonempty and open by (GR). Since ω -> ω' is a
surjective linear map and A_{a,b}(E, L) is irreducible, some ω satisfies
both conditions. For it, X(ω) = G_{a,b}(E, L) lies in a triangle
E^{a-b} -> X(ω) -> Z^b -> E^{a-b}[1]; apply Lemma 2(ii) to (E, Z).

Let a <= b. Split (L^{-1})^b = (L^{-1})^a + (L^{-1})^{b-a} and write
ω = (ω', ω'') with ω' in A_{a,a}(E, L). Now X(ω') is a subcomplex of X(ω)
with quotient L^{b-a}. The same argument gives a triangle
Z^a -> X(ω) -> L^{b-a} -> Z^a[1] with X(ω) = G_{a,b}(E, L); apply
Lemma 2(ii) to (Z, L).

(5) By (4), for all a', b' the family A_{a',b'}(E, Z) contains a member
isomorphic to the rigid object G_{a'+b',b'}(E, L), and A_{a',b'}(Z, L)
contains one isomorphic to G_{a',a'+b'}(E, L). ∎

## Proof of Proposition B

Induct on e. If e = 0, every X(ω) is E^a + L^b by Lemma 2(iii). Let
e >= 1 and take Z as in Lemma 3. The pairs (E, Z) and (Z, L) consist of
rigid objects, satisfy the one-sided vanishing by Lemma 3(2) and (GR) by
Lemma 3(5), and have invariants at most e - 1 by Lemma 3(3). By Lemma 3(4)
every G_{a,b}(E, L) is a G_{a',b'}(E, Z) or a G_{a',b'}(Z, L). Hence the
indecomposable summands occurring for (E, L) occur for (E, Z) or (Z, L).
The recursion is a binary tree of depth at most e and creates at most
2^e - 1 objects Z. ∎

## Proof of Theorem A

Let P be an indecomposable rigid 2-term complex. Replace it by a minimal
complex, so that its differential d is a radical map. Then P^{-1} and P^0
have no common indecomposable summand: otherwise the map P^{-1} -> P^0
that is an isomorphism between two copies of a common summand and zero
elsewhere would, by rigidity and Lemma 1, have the form β d - d α, which is
a radical map. Therefore, if both coordinates of the g-vector of P are
nonnegative, then P^{-1} = 0 and P is P_1 or P_2; if both are nonpositive,
P is P_1[1] or P_2[1]. In the remaining case, say the g-vector is
a[P_1] - b[P_2] with a, b > 0, and then P = (P_2^b -> P_1^a).

Take E = P_1 and L = P_2[1]. Both are rigid and
Hom(E, L[1]) = Hom(P_1, P_2[2]) = 0. Here A_{a,b}(E, L) = Hom_Λ(P_2^b,
P_1^a), X(ω) = (P_2^b --ω--> P_1^a), and e = x. Condition (GR) holds: by
E-finiteness there is a rigid 2-term complex of class a[P_1] - b[P_2], and
by the previous paragraph its minimal form is some X(ω). By Proposition B,
P = G_{a,b}(E, L) is a direct summand of one of at most 2^x - 1 rigid
objects, since it is neither P_1 nor P_2[1]. A rigid 2-term complex over an
algebra with two simples has at most two nonisomorphic indecomposable
summands, since the number of such summands is at most the number of
simples (Adachi–Iyama–Reiten, τ-tilting theory, through the correspondence
between 2-term presilting complexes and τ-rigid pairs). This gives the
bound 2^(x+1) - 2. The other mixed quadrant is the same with E = P_2 and
L = P_1[1].

Thus Λ has finitely many indecomposable rigid 2-term complexes, hence
finitely many indecomposable τ-rigid modules by the same correspondence,
hence is τ-tilting finite in the sense of Demonet–Iyama–Jasso
(arXiv:1503.00285). The proposition numbers in these two sources were not
rechecked for this note. ∎

The argument uses no reduction to a triangular algebra.

## Proof of Theorem C

**Lemma 5 (versality).** Let E, L be rigid with Hom(E, L[1]) = 0. Let
P^{-1} = (E^{-1})^a + (L^{-1})^b and P^0 = (E^0)^a + (L^0)^b, with V and G
as in Lemma 1. Then a generic point of V is G-conjugate to the differential
of X(ω) for some ω in A_{a,b}(E, L).

Proof. Let X = X(ω) with differential d, and let i: E^a -> X and
p: X -> L^b be the maps of Lemma 2(i). The composite of
A_{a,b}(E, L) -> V with the projection of V onto Hom(X, X[1]) of Lemma 1
sends ω' to i[1] [ω'] p. It is surjective: Hom(X, E^a[1]) -> Hom(X, X[1])
is onto because Hom(X, L^b[1]) = 0, which follows from
Hom(E, L[1]) = 0 = Hom(L, L[1]); and Hom(L^b, E^a[1]) -> Hom(X, E^a[1]) is
onto because Hom(E, E[1]) = 0. Hence the morphism
G x A_{a,b}(E, L) -> V, (g, ω) -> g·d_ω, has surjective differential at
(1, ω), and is dominant. ∎

Proof of Theorem C. Fix a, b. By E-finiteness there is a rigid minimal
2-term complex Y of class a[E] + b[L]; its terms have no common summand,
as in the proof of Theorem A. So P^0 = Y^0 + Q and P^{-1} = Y^{-1} + Q for
a projective Q, and the direct sum of Y with the contractible complex
Q = Q is a rigid point of V. By Lemma 1 the generic point of V is rigid,
and by Lemma 5 it is conjugate to a member of the family. This is (GR).
By Proposition B the rigid objects of classes a[E] + b[L] have only
finitely many indecomposable summands, so finitely many cones of the g-fan
contain all integral, hence all rational, points of the cone spanned by
[E] and [L]. A finite union of closed cones containing all rational points
of a rational two-dimensional cone contains the cone. For the last
assertion take E = P^α and L = P^β[1]; then
Hom(E, L[1]) = Hom(P^α, P^β[2]) = 0. ∎

## Consequences for the network in rank two

Let Λ have two simples and be brick-infinite. By Theorem A it is
E-infinite. By [brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family)
there are an integral weight θ and infinitely many pairwise nonisomorphic
θ-stable modules of one dimension vector. They form an infinite semibrick
of nonsimple bricks of one dimension, lying in a positive-dimensional
family. Hence, for algebras with two simples over k:

- Demonet's conjecture and stable second brick Brauer–Thrall hold;
- second brick Brauer–Thrall and Enomoto's conjecture hold;
- finite-size uniqueness holds, since two members of the family form a
  two-element semibrick other than the simples;
- ordinary rigid-brick finiteness holds, by the recorded implication from
  second brick Brauer–Thrall;
- the all-wide question holds: the θ-semistable subcategory is a wide
  subcategory with infinitely many simple objects, so it is not
  functorially finite;
- brick-infinite implies brick-continuous.

Asai's conjecture is not addressed. Every triangular two-corner algebra is
covered, so the open dimension-17 non-Frobenius row and all other rank-two
cases of "E-finite implies brick-finite" are closed by Theorem A.

## Limits: three or more simples

The bisection step applies to any ordered family C_1, ..., C_r of rigid
objects with Hom(C_i, C_j[1]) = 0 for i <= j: an adjacent pair is replaced
by (C_i, Z) or (Z, C_{i+1}). The Ext dimension of the bisected pair drops
by Lemma 3(3). But for another member C_l the dimension of
Hom(Z, C_l[1]) or Hom(C_l, Z[1]) is bounded only by the sum of the two
corresponding dimensions for C_i and C_{i+1}, so the total can grow, and
no decreasing integer invariant is known. For a fixed g-vector the process
terminates, since the quantity sum over i < j of a_i a_j dim Hom(C_j,
C_i[1]) strictly decreases; uniform termination is the open problem.

By Theorem C, in an E-finite algebra a real vector outside the support of
the g-fan lies on no plane spanned by classes [E], [L] as in Theorem C. In
particular its positive and negative parts are not both real multiples of
rational vectors.

## Supporting checks

These are disposable scratch probes, not evidence. An exact linear-algebra
probe over a prime field for triangular two-corner data asserted, at every
node of the recursion and for three algebras with x = 3, 6, 9, the
rigidity of the generic extension, the vanishing of Lemma 3(2) and the
strict drop of Lemma 3(3); the bisectors found were exactly the rays found
by direct enumeration. A bounded web search on 2026-11-10 found Demonet's
conjecture listed as open in 2025 sources, proved for Jacobian algebras
(arXiv:2512.06623), and no statement for two simples.

## Canonical implications

- Demonet's conjecture holds for algebras with two simples over an
  algebraically closed field, with the bound of Theorem A. With
  brick-conjectures:5 this gives the rank-two cases listed above.
- Proposition B and Theorem C are reusable in any rank.
- A counterexample to Demonet, second brick Brauer–Thrall, Enomoto,
  finite-size uniqueness, rigid-brick finiteness or the all-wide question
  needs at least three simples. The rank-two corner classes, rows and
  torsion-chain reductions of the finite-size campaign are closed as
  targets.
