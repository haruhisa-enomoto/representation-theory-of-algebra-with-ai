# Reflections of three-vertex triangular algebras

Date: 2026-11-11T18:39:30+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

This note continues the
[three-vertex note](2026-11-11-135448-three-vertex-triangular-algebras.md)
and uses its notation. k is algebraically closed. B has three simple
modules S_0, S_1, S_2, a quiver with vertices 0, 1, 2 and arrows only from
smaller to larger vertices, and relations. V and V' are the spaces of
arrows 0 -> 1 and 1 -> 2, of dimensions a >= 2 and b, and I is the space of
relations, a subspace of V tensor V'. K = K^{01} = B/Be_2B is the
generalized Kronecker algebra with arrow space V; P_0 = S_1, P_1, ... and
I_0 = S_0, I_1, ... are its preprojective and preinjective indecomposables.
Modules over a quotient algebra are viewed as B-modules.

This note does not settle Asai for these algebras. It excludes one of the
two cases of Proposition 1 of the three-vertex note under a condition on
B, and normalizes the other case.

Standing situation: (T,F) is a bicompact torsion pair over B that is not
functorially finite, with S_1 in F. By Proposition 1 of the three-vertex
note, S_0 is in T, S_2 is in F, every module of T is generated at vertex 0,
and T ∩ mod K is add(I_0,...,I_j) (the preinjective cut of index j) or
Fac(P_i + P_{i+1}), i >= 1 (the preprojective cut of index i; then
F ∩ mod K = add(P_0,...,P_{i-1})). The proof of that proposition uses
a >= 2 and no condition on b or on arrows 0 -> 2.

## 1. Tilting at a simple module

**Lemma 1.** Let A be a finite-dimensional algebra, (T,F) a bicompact
torsion pair with heart H, and S a simple module with Ext^1(S,S) = 0.

1. If S is in F, then (^perp S, add S) is a functorially finite torsion
   pair, its HRS heart add(S)[1] * ^perp S is mod A^- for an algebra A^-,
   and H is the HRS heart of the torsion pair
   (add(S[1]) * T, F ∩ ^perp S) of mod A^-.
2. If S is in T, then (add S, S^perp) is a functorially finite torsion
   pair, the heart S^perp * add(S)[-1] is mod A^+ for an algebra A^+, and
   H is the HRS heart of the torsion pair
   ({X in T : Hom(S,X) = 0}, F * add(S[-1])) of mod A^+.

In both cases the new pair is bicompact, and it is functorially finite iff
(T,F) is.

Proof. (1) add S is closed under submodules and extensions, and
add S = Sub S is functorially finite. So the pair is a functorially finite
torsion pair and its HRS heart is a module category. T is contained in
^perp S. Now repeat the proof of Proposition 7(2) of the
[rank-two note](2026-11-11-123744-simple-module-envelopes-rank-two-and-apr-tilts.md):
an object of H is an extension of X in T by Y[1] with Y in F; X lies in
the new heart, and the sequence 0 -> tY -> Y -> S^m -> 0 for the pair
(^perp S, add S) shows that Y[1] is an extension of S[1]^m by tY[1]. So H
lies in (mod A^-)[1] * mod A^- and is the HRS heart of the displayed pair.
Bicompactness and functorial finiteness are properties of H
([Claim 1](../CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation)).
(2) is (1) for the opposite algebra and the pair (DF,DT). ∎

For a simple projective S in F, (1) is the APR tilt; for a simple injective
S in T, (2) is the APR cotilt.

**Remark 1a.** The condition Ext^1(S,S) = 0 is not needed if add S is
replaced by Filt(S), the modules all of whose composition factors are S.
Filt(S) is closed under submodules, quotients and extensions and is the
module category of a quotient algebra, so (^perp S, Filt S) and
(Filt S, S^perp) are functorially finite torsion pairs, and the proof of
Lemma 1 applies with the pairs (Filt(S)[1] * T, F ∩ ^perp S) and
({X in T : Hom(S,X) = 0}, F * Filt(S)[-1]). So every bicompact pair can be
moved along irreducible silting mutations at simple modules in F, and
along the dual mutations at simple modules in T, without changing its
heart.

## 2. The two reflections of B

Let J = I_1 be the injective hull of S_1; it is the K-module (V^*, k) and
is injective over B. Let R = P_1 be the K-projective cover of S_0, the
module (k, V, 0). Let C be the subspace of V' spanned by the contractions
(xi tensor 1)(r), xi in V^*, r in I.

**Lemma 2 (forward reflection).** Assume that B has no arrow 0 -> 2 and
that J is in T. Put B^+ = A^+ of Lemma 1(2) for S = S_0, with torsion pair
(T^+,F^+). Then:

1. the simple B^+-modules are J, S_0[-1] and S_2; B^+ is again a
   three-vertex triangular algebra, with source J, middle vertex S_0[-1]
   and sink S_2; it has a arrows from the source to the middle vertex and
   dim V' - dim C arrows from the source to the sink;
2. J is in T^+, and S_0[-1] and S_2 are in F^+;
3. the B^+-modules in T^+ without composition factor S_2 are the
   K-modules in T without direct summand S_0.

Proof. mod B^+ = F_0 * add(S_0)[-1] with F_0 = S_0^perp, the modules
without direct summand S_0; here F_0 is a torsion class and add(S_0)[-1] a
torsion-free class. For a map f between modules of F_0, the kernel of f in
mod B^+ is an extension of the largest summand of coker f in add S_0,
shifted by -1, by ker f, and its cokernel is the quotient of coker f by
that summand. So f is a monomorphism in mod B^+ iff f is injective and
coker f has no summand S_0. The nonzero submodules of J are the modules
(W,k,0) with W a subspace of V^*, and the quotient by (W,k,0) is a sum of
copies of S_0. So the only nonzero subobject of J in F_0 is J. Hom(S_0[-1],J) = Ext^1(S_0,J) = 0, so
J is simple in mod B^+. S_2 is simple because
Hom(S_0[-1],S_2) = Ext^1(S_0,S_2) = 0; this uses the assumption. S_0[-1]
is simple because Hom(F_0,S_0[-1]) = 0. There are three simple modules.

Extensions in mod B^+ are Hom(-,-[1]) in the derived category of B. So
Ext^1(J,S_0[-1]) = Hom(J,S_0) has dimension a,
Ext^1(S_0[-1],S_2) = Ext^2(S_0,S_2) is the dual of I, and
Ext^1(J,S_2) = Ext^1_B(J,S_2). The other six groups vanish:
Ext^1(S_0[-1],J) = Ext^2(S_0,J) = 0 and Ext^1(S_2,J) = 0 and
Ext^1(J,J) = 0 because J is injective;
Ext^1(S_2,S_0[-1]) = Hom(S_2,S_0) = 0; Ext^1(S_2,S_2) = 0;
Ext^1(S_0[-1],S_0[-1]) = Ext^1(S_0,S_0) = 0. So the quiver of B^+ has the
stated shape. The projective cover of J over B is P(S_0) tensor V^*, with
kernel generated at vertex 1 by the kernel of V^* tensor V -> k and at
vertex 2; a map of this kernel to S_2 is a functional on V' vanishing on
C. So Ext^1_B(J,S_2) is the dual of V'/C. This proves (1). (2) holds
because T^+ = {X in T : Hom(S_0,X) = 0} and F^+ = F * add(S_0[-1]).

(3) The classes of J, S_0[-1], S_2 in the Grothendieck group are
a[S_0]+[S_1], -[S_0], [S_2]. So for a B-module X in F_0 the multiplicity
of S_2 as a composition factor in mod B^+ is dim X_2. A module of T with
X_2 = 0 is a K-module. ∎

**Lemma 3 (backward reflection).** Put B^- = A^- of Lemma 1(1) for
S = S_1, with torsion pair (T^-,F^-). Then:

1. the simple B^--modules are S_1[1], R and S_2; B^- is a three-vertex
   triangular algebra with source S_1[1], middle vertex R and sink S_2,
   with a arrows from the source to the middle vertex and no arrow from
   the source to the sink;
2. S_1[1] is in T^- and S_2 is in F^-; R is in T^- if R is in T and in
   F^- if R is in F;
3. the B^--modules in F^- without composition factor S_2 are the
   K-modules in F without direct summand S_1.

Proof. mod B^- = add(S_1)[1] * X with X = ^perp S_1. As in Lemma 2, a map
f between modules of X is a monomorphism in mod B^- iff ker f is in
add S_1. A module of X mapping onto R with kernel in add S_1 has top S_0
and dimension vector (1, a+c, 0), so c = 0; a map to R with image in the
radical is zero. So R is simple. S_2 is simple because
Ext^1(S_2,S_1) = 0, and S_1[1] is simple. Ext^1(S_1[1],R) = Hom(S_1,R) has
dimension a; Ext^1(R,S_2) = Ext^1_B(R,S_2) is the dual of e_0Be_2. The
other groups vanish: Ext^1(R,S_1[1]) = Ext^2(R,S_1) = 0 because R has
projective dimension at most one with second term a sum of copies of
P(S_2); Ext^1(S_1[1],S_2) = Hom(S_1,S_2) = 0;
Ext^1(S_2,S_1[1]) = Ext^2(S_2,S_1) = 0; Ext^1(S_2,R) = 0;
Ext^1(R,R) = 0 because R_2 = 0; and the simple modules of B have no
self-extensions. (2) T^- = add(S_1[1]) * T and F^- = F ∩ X, and R is in
X. (3) as in Lemma 2(3), with classes -[S_1], [S_0]+a[S_1], [S_2]. ∎

## 3. The preinjective cut

Say that B is 0-reflective if it has no arrow 0 -> 2, and n-reflective for
n >= 1 if it is 0-reflective and B^+ is (n-1)-reflective. By Lemma 2(1),
B is 1-reflective iff it has no arrow 0 -> 2 and C = V', that is, every
arrow 1 -> 2 is a combination of contractions of relations.

**Theorem 4.** In the standing situation, T ∩ mod K is not add(I_0). If B
is (j-1)-reflective for some j >= 1, then T ∩ mod K is not
add(I_0,...,I_j).

Proof. Index 0. Let T ∩ mod K = add(S_0). For X in T the quotient X/X_2
is a K-module in T, so it is a sum of copies of S_0, and X_1 = 0. So T is
contained in mod B/Be_1B, and B/Be_1B is the path algebra of the quiver
with the arrows 0 -> 2, a hereditary algebra. The restricted pair is
bicompact, hence functorially finite there
([Claim 4](../CLAIMS.md#4-asai-holds-for-gentle-geometrically-irreducible-radical-square-zero-piecewise-hereditary-and-tame-algebras),
[Claim 6](../CLAIMS.md#6-quotient-detection-and-boundary-annihilator-reduction-for-asai)),
so T = Fac G for a module G. A torsion class of the form Fac G is
functorially finite. This contradicts the standing situation.

Index j >= 1, by induction on j. Let T ∩ mod K = add(I_0,...,I_j) and let
B be (j-1)-reflective. Then J = I_1 is in T and Lemma 2 applies. The pair
(T^+,F^+) is bicompact and not functorially finite, B^+ is a three-vertex
triangular algebra with a arrows from the source to the middle vertex,
its source simple is in T^+ and its other two simples are in F^+. So
(B^+,T^+,F^+) is again in the standing situation. Its quotient by the
sink idempotent is the generalized Kronecker algebra K^+ on J and
S_0[-1], and by Lemma 2(3)

    T^+ ∩ mod K^+ = add(I_1,...,I_j).

This class has exactly j indecomposable objects. A preprojective cut of
K^+ has infinitely many, so it is the preinjective cut of index j-1. If
j = 1 this contradicts the case of index 0, which needs no condition on
B^+. If j >= 2, B^+ is (j-2)-reflective and this contradicts the
induction hypothesis. ∎

**Lemma 5.** Let E be the representation of the a-Kronecker quiver with
V' at the source, e_0Be_2 at the sink, and the maps v' -> vv' for v in V.
Write P_0, P_1, ... for the preprojective representations of this quiver,
P_0 the simple one at the sink.

1. The number of arrows 0 -> 2 of B is the multiplicity of P_0 in E.
2. If B has no arrow 0 -> 2, the representation attached to B^+ in the
   same way is the reflection of E at its sink: I at the new source, V' at
   the new sink, and the contractions I -> V' by the elements of V^*.
3. B is n-reflective iff E has no direct summand among P_0,...,P_n.

Proof. (1) The arrows 0 -> 2 form a complement of the image of
V tensor V' in e_0Be_2. (2) Let B have no arrow 0 -> 2. The injective
hulls in mod B^+ of S_2, J and S_0[-1] are the B-modules I(S_2), J and
tau S_0: all three lie in F_0; Ext^1_B(Z,-) vanishes on them for Z in
F_0, for tau S_0 by the Auslander--Reiten formula; Ext^2_B(S_0,-)
vanishes on them because 0 -> tau S_0 -> J tensor V -> S_0 -> 0 is an
injective resolution; and their socles in mod B^+ are S_2, J and S_0[-1].
For an algebra, e_xAe_y is the space of maps from the injective hull at y
to the injective hull at x, compatibly with composition. Now
Hom_B(I(S_2),J) is the dual of the component of I(S_2) at vertex 1, that
is V'. Hom_B(tau S_0,J) is the dual of the component of tau S_0 at
vertex 1, that is V^*. Hom_B(I(S_2),tau S_0) consists of the elements of
Hom_B(I(S_2),J) tensor V = V' tensor V whose composite to S_0 is zero;
the composite is the multiplication to e_0Be_2 = Hom_B(I(S_2),S_0), so
this space is I. The composition of an element of I with xi in V^* is the
contraction. (3) A representation of the Kronecker quiver has no summand
P_0 iff the sum of its maps is surjective. The reflection at the sink
kills P_0, sends P_n to P_{n-1} for n >= 1 and sends a representation
without summand P_0 to one with the same number of preprojective summands
of each shifted index (Bernstein--Gelfand--Ponomarev). Use (1), (2) and
induction on n. ∎

**Corollary 5a.** In the standing situation, if E has no direct summand
among P_0,...,P_{j-1}, then T ∩ mod K is not add(I_0,...,I_j). If E has no
preprojective direct summand, T ∩ mod K is a preprojective cut. This
holds for the truncated algebras of the polynomial ring in three
variables, of a three-dimensional Sklyanin algebra and of the algebra
S[e] of
[Claim 24](../CLAIMS.md#24-open-brick-orbits-and-open-wide-loci-do-not-ensure-rigidity-or-approximation).

Proof. The first two statements are Theorem 4 and Lemma 5(3). For the
three algebras E has dimension vector (3,6), (3,6), (4,10). They have no
arrow 0 -> 2 and C = V', so E has no summand P_0 or P_1. The sink
dimension of P_n for n >= 2 is at least 8 for a = 3 and at least 15 for
a = 4, so no P_n with n >= 2 is a summand. ∎

## 4. The preprojective cut can be put in index one

**Proposition 6.** In the standing situation let T ∩ mod K be the
preprojective cut of index i >= 2. Then (B^-,T^-,F^-) is again in the
standing situation, B^- has no arrow from its source to its sink, and the
cut of T^- on its Kronecker quotient is the preprojective cut of index
i-1.

Proof. R = P_1 is in F because i >= 2. By Lemmas 1 and 3 the pair
(T^-,F^-) is bicompact and not functorially finite over the three-vertex
triangular algebra B^-, with source simple in T^- and the other two
simples in F^-. By Lemma 3(3) the torsion-free class of the restricted
pair on the Kronecker quotient is add(P_1,...,P_{i-1}), with i-1
indecomposable objects. For a preinjective cut the torsion-free class has
infinitely many indecomposable objects, and for the preprojective cut of
index i' it has i'. So i' = i-1. ∎

**Corollary 7.** If a three-vertex triangular algebra carries a bicompact
torsion pair that is not functorially finite with middle simple in F and
a preprojective cut, then some three-vertex triangular algebra B carries
such a pair with the same heart and with

    T ∩ mod K = { K-modules generated at vertex 0 },   F ∩ mod K = add(S_1).

If the original index is at least 2, B has no arrow from its source to its
sink. In this normal form the cyclic module P(S_0)/P(S_0)e_2B = R is in T,
and so is every K-module without a simple projective direct summand.

## 5. The free part of a torsion module

Assume that B has no arrow 0 -> 2, put Q = e_0Be_2 and let K_Q be the
generalized Kronecker algebra with arrow space Q. For a K_Q-module
Z = (Z_0,Z_1) let Phi(Z) be the B-module (Z_0, Z_0 tensor V, Z_1), where
v in V sends z to z tensor v and v' in V' sends z tensor v to (vv')z.
These are the modules that are free over K at vertex 0. For a B-module X
generated at vertex 0 let K_0(X) be the smallest subspace of X_0 such that
the kernel of X_0 tensor V -> X_1 lies in K_0(X) tensor V, and put

    X^nat = ( X_0/K_0(X), X_2/K_0(X)Q ),

a K_Q-module generated at its source.

**Proposition 8.** In the standing situation, with no arrow 0 -> 2:

1. Hom_B(X,Phi(Z)) = Hom_{K_Q}(X^nat,Z) for X generated at vertex 0;
2. the class Z_T of all Z with Phi(Z) in T is a functorially finite
   torsion class of mod K_Q, and its torsion-free class is the class of
   all Z with Phi(Z) in F;
3. X^nat lies in Z_T for every X in T.

In the normal form of Corollary 7, Z_T contains the simple injective
module, so Z_T is add(I_0,...,I_j) for some j >= 0 or a preprojective cut.
If Z_T = add(I_0), every X in T satisfies X_2 = K_0(X)Q.

Proof. (1) A map f: X -> Phi(Z) is determined by f_0, because X is
generated at vertex 0: f_1(xv) = f_0(x) tensor v and
f_2(xp) = p f_0(x) for p in Q. The first formula is well defined iff
f_0 tensor 1 kills the kernel of X_0 tensor V -> X_1, that is, iff f_0
kills K_0(X). Then f_2 kills K_0(X)Q, and the remaining condition is that
the induced pair of maps is a map of K_Q-modules from X^nat to Z.
(2) By Lemma 3 the modules of mod B^- without composition factor S_1[1]
form the module category of a quotient algebra with simple modules R and
S_2 and extension space Ext^1(R,S_2) dual to Q; this category is
Phi(mod K_Q), because a module of ^perp S_1 whose class is a combination
of [R] and [S_2] is free over K at vertex 0. The restriction of the
bicompact pair (T^-,F^-) to it is bicompact, hence functorially finite,
and T^- and F^- meet Phi(mod K_Q) in the modules Phi(Z) in T and in F.
(3) For Z in the torsion-free class of Z_T, Phi(Z) is in F, so
Hom_{K_Q}(X^nat,Z) = Hom_B(X,Phi(Z)) = 0. In the normal form R = Phi(I_0)
is in T. ∎

So T is contained in the cocompact class of all X generated at vertex 0
with X^nat in Z_T, which is ^perp(S_1 + Phi(C)) for a cogenerator C of the
torsion-free class of Z_T. For the encoding S[e] of Claim 24 and
Z_T = add(I_0) this says: the component at the last vertex of a module in
T is spanned by the elements xp with p of degree two and x in the part of
the first component that is involved in a linear relation.

## Canonical implications

- New Claim 31: Lemma 1, Theorem 4, Lemma 5, Corollary 5a, Proposition 6,
  Corollary 7, Proposition 8.
- Asai's conjecture stays open for three-vertex triangular algebras.
