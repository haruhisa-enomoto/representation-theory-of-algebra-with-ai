# Perpendicular functors detect relative projectives in degree three

Date: 2026-09-12T03:45:40+09:00
Agent: /root
Status: proved/agent; AUS-036 remains unresolved

Use finite right modules over a finite-dimensional symmetric algebra S
over any field k. Let R be full, additive, summand-closed, rigid and
functorially finite, with proj S⊆R. As in the
[perpendicular construction](2026-09-12-032056-rigid-perpendiculars-and-the-two-missing-syzygies.md), put

```text
B=R^⊥¹,                 I=add(Ω³R∪proj S).
```

All perpendiculars use ambient Ext¹. The cited proof gives
P(B)=R, I(B)=I and complete cotorsion pairs (R,B) and (B,I).
This note determines the global dimension of the functor category
of B and identifies precisely which of its simple functors have
projective dimension three. It supplies no bound on their number.

Write mod B for finitely presented contravariant additive k-linear
functors B→mod k, and write mod B^op for the corresponding covariant
functor category. For a finite S-module M, set

```text
H_M=Hom_S(−,M)|B,        H^M=Hom_S(M,−)|B.
```

For an indecomposable X∈B, let

```text
s_X=H_X/rad_B(−,X),      s^X=H^X/rad_B(X,−)
```

be the associated simple functors. The radical is the categorical
radical of the Krull–Schmidt category B.

**Theorem.** Both functor categories are abelian with global dimension
at most three. Every H_M and H^M is finitely presented with projective
dimension at most one. Moreover,

```text
pd_mod B(s_X)=3       ⇔ X∈R and X is not projective over S,
pd_mod B^op(s^X)=3    ⇔ X∈I and X is not injective over S.       (1)
```

If R has a nonprojective object, both global dimensions are exactly
three. For such X∈R and every Y∈B, one also has

```text
Ext^j_mod B(s_X,H_Y)=0              for j=0,1,2.                (2)
```

Here Ext⁰ means Hom. The dual assertion holds for noninjective
X∈I and covariant representables. Thus these simple functors have
grade three, where grade is the least degree admitting a nonzero
Ext into a finitely generated projective functor.

## Short resolutions of restricted representables

The completeness of (B,I) gives, for every finite M, a sequence

```text
0→I_M→B_M→M→0,          I_M∈I⊆B, B_M∈B.                       (3)
```

Since Ext¹(B,I_M)=0, its last map is a right B-approximation,
and restriction of Hom gives a projective resolution

```text
0→H_(I_M)→H_(B_M)→H_M→0.                                     (4)
```

Dually, completeness of (R,B) gives
0→M→B^M→R^M→0 and a length-one projective resolution of H^M.

In particular B has weak kernels: for f:B₁→B₀, compose a right
B-approximation of the ordinary kernel with its inclusion into B₁.
The dual argument gives weak cokernels. The weak-kernel criterion
for finitely presented functors therefore makes mod B and mod B^op
abelian. Their projective objects are precisely the representables,
since B is additive and idempotent complete.

The restricted Hom functor M↦H_M is fully faithful on all of
mod S, including modules outside B. Indeed S∈B. Evaluation of a
natural transformation at S gives an S-linear map M→N; naturality
with respect to every map S→B' shows that this map determines each
component at B'∈B. Conversely every module map gives such a
transformation. Consequently

```text
H_M is projective in mod B ⇔ M∈B.                             (5)
```

For the forward implication, a finitely presented projective is a
summand of a representable, hence representable by an object of B;
full faithfulness then identifies M with that object. The dual of
(5) holds for H^M, using that S is an injective cogenerator.

## The global dimension bound and a witness

Take a presentation H_(B₁)→H_(B₀)→F→0 and let K be the
ordinary kernel of the corresponding module map B₁→B₀. Left
exactness gives

```text
0→H_K→H_(B₁)→H_(B₀)→F→0.                                   (6)
```

By (4), pd H_K≤1, so pd F≤3. Duality gives the same bound
for covariant functors.

For an explicit witness, take nonprojective X∈R and a projective
cover P→X. Its kernel ΩX lies outside B by the preceding note.
Equations (4) and (5) therefore give pd H_(ΩX)=1. The functor

```text
F_X=coker(H_P→H_X)=stable Hom_S(−,X)|B
```

has projective dimension exactly three by (6) and dimension shifting.
The equality with stable Hom holds because every map through a
projective into X lifts along P→X. This gives the precise functor
obstruction contributed by the missing syzygy.

If R=proj S, then B=mod S and the same argument with ordinary
kernels gives global dimension at most two. More precisely it is
zero when S is semisimple and two otherwise. In the latter case,
choose a nonprojective X and its projective-cover sequence. For
the displayed F_X,

```text
Ext²_mod B(F_X,H_(ΩX))
    =coker[Hom_S(P,ΩX)→End_S(ΩX)]≠0:
```

the identity cannot extend to P, since that would split the cover
sequence and make X projective. The covariant case is dual.

## Exactly which simple functors attain degree three

First let X∈B be indecomposable and nonprojective over S. Compose
an ambient right almost split map ending at X with a right
B-approximation of its domain. This gives a right almost split
map g:E→X in B. It is epic: the projective cover of X is a
nonretraction from an object of B, so it factors through g.

Set K=ker g. The defining property of g gives

```text
0→H_K→H_E→H_X→s_X→0.                                       (7)
```

Apply Hom_S(R',−) to 0→K→E→X→0 for R'∈R. Because
E∈B=R^⊥¹, this identifies

```text
Ext¹_S(R',K) ≅ s_X(R').                                     (8)
```

The right side vanishes for every R'∈R precisely when X∉R:
if X∈R, its value at X contains the nonzero division ring
End_S(X)/rad End_S(X); if X∉R, no object of R has X as a
summand, so all maps R'→X are nonretractions. Thus

```text
K∈B ⇔ X∉R.
```

Equations (4), (5) and (7) prove (1) for nonprojective X.
Explicitly, when K∉B its representable restriction has projective
dimension exactly one, and dimension shifting in (7) makes
pd s_X exactly three. When K∈B, (7) has length at most two.

For an indecomposable ordinary projective P, every nonretraction
into P has image in rad P: an epimorphism onto P would split,
and rad P is its unique maximal submodule. Apply (3) to rad P.
Its right approximation followed by rad P→P has image
rad_B(−,P) on restricted Hom. It gives

```text
0→H_(I_rad P)→H_(B_rad P)→H_P→s_P→0,
```

so pd s_P≤2. This completes the contravariant classification.
For the covariant classification apply the argument to S^op
and D I: D B=(D I)^⊥¹, because B=^⊥¹I. This also proves
that all the displayed simple functors are finitely presented.

## Vanishing in the lower degrees

Let X∈R be indecomposable and nonprojective. Resolve H_K in
(7) using (4), obtaining

```text
0→H_(I_K)→H_(B_K)→H_E→H_X→s_X→0.                           (9)
```

Applying Hom_mod B(−,H_Y) gives the complex

```text
Hom_S(X,Y)→Hom_S(E,Y)→Hom_S(B_K,Y)→Hom_S(I_K,Y).
```

The first map is injective since E→X is epic. The kernel of
the second map consists of maps E→Y killing K, hence of maps
factoring through X. Finally, since B_K→K is epic, the kernel
of the third map is Hom_S(K,Y). Every map K→Y extends to E,
because Ext¹_S(X,Y)=0 for X∈R and Y∈B. These three
observations prove (2).

There is a nonzero Ext³ into a representable, so the grade really
is three. In (4) for K, the sequence is nonsplit as a functor
sequence since H_K is not projective. Hence
Ext¹_mod B(H_K,H_(I_K))≠0; dimension shifting in (7) gives
Ext³_mod B(s_X,H_(I_K))≠0. The dual proof is identical.

## Canonical implications

The perpendicular construction gives a category of functors of
global dimension three whenever the original rigid category has
a nonprojective object. Its simple functors of projective dimension
three count exactly the nonprojective members of R; the dual
functors count the noninjective members of I. This is an exact
homological description of the unresolved families, not a finite
bound on their cardinalities.

In particular, the global dimension bound does not produce a
finite-dimensional endomorphism algebra unless B has a finite
additive generator. Such a generator would be an ordinary
generator-cogenerator for mod S, and its endomorphism algebra
would have global dimension at most three. Thus for the symmetric
algebras of representation dimension four retaining the full
AUS-036 problem, B necessarily has infinitely many indecomposables,
even when R is finite. Finite generation of the whole perpendicular
cannot be used as the intermediate conclusion in that case.

No numerical computation, new source derivative or data file is used.
