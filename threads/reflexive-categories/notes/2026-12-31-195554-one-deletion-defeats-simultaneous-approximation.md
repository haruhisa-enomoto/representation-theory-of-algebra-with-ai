Date: 2026-12-31T19:55:54+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check. This is a
symbolic counterexample over every field. No computational or novelty claim.

# Functorial finiteness of an intermediate category does not suffice

For every field k there is a finite-dimensional algebra A and a full
additive summand-closed subcategory

    C=proj A ⊆ U ⊆ E=ref A ≃ ref_fp C

such that U is functorially finite in E but fails to represent E by
restricted Yoneda. In fact U omits just one indecomposable of E. This
answers the simultaneous approximation question of the
[finite-generation note](2026-09-26-174854-finitely-generated-reflexive-functors-with-infinite-relations.md#what-this-says-about-approximations).
It concerns approximations in the completion E.

## 1. The algebra

Use finite right modules. Let H be the Kronecker path algebra

    a ⇉ s,       arrows u,v from a to s,

with a source and s a sink. Let S_a,S_s be its two simples and
I_s=D(H e_s) the right injective at s, where D denotes k-duality.
Write R for the module with k at both vertices, u=0 and v=1. For a
finite-dimensional k[t]-module V put

    Z(V)=(V,V, u=1, v=t).

The modules Z(V) are exactly those on which u is invertible, and their
morphisms are exactly the k[t]-module maps under this identification.

Take the Frobenius algebra B with two diagonal copies of H, two
off-diagonal copies of DH and all products of off-diagonal blocks zero.
Write i_j for inflation to block j, for j=0,1. Each indecomposable right
projective of B at (j,b) has component e_b H in block j and e_b DH in
the other block, with the structural multiplication map. Its essential
simple socle lies in the other block at b. Indeed multiplication by DH
detects every nonzero element of e_b H by duality, and e_b DH is the
indecomposable H-injective at b. The sum of evaluations at 1 on the two
off-diagonal blocks gives a Frobenius functional.

Underline Hom to mean maps modulo B-projectives. Use the
[stable dual construction](2026-12-30-225424-stable-reflexives-and-undecidable-recognition.md#1-imposing-two-hom-vanishings-by-one-stable-hom-vanishing)
L(N) with

    Hom̲_B(X,L(N)) ≅ D Hom̲_B(N,X).

Explicitly let P₀→N be a projective cover, N→P₋₁ an injective envelope
and ν=D Hom_B(−,B). One can use L(N)=ker(νP₀→νP₋₁). The cited proof
uses the middle homology of a projective presentation continued by
this embedding. Define

    M=i₁S_a ⊕ i₀H ⊕ i₀R ⊕ L(i₀S_a) ⊕ L(i₀R),
    A=[ B  0 ]
      [ M  k ].

This specifies a finite algebra over k up to isomorphism. Write Q for
the extra indecomposable projective of A and regard old B-modules as
A-modules with zero new component. The
[triangular evaluation theorem](2026-09-25-113329-seven-dimensional-boolean-counterexample.md#1-reflexivity-for-a-triangular-algebra)
gives the following complete description. Every reflexive is a sum
of copies of Q and old modules X satisfying Hom̲_B(X,M)=0. All old
projectives remain projective, and Hom_A(Q,X)=0 for old X.

## 2. Which projective-free old modules are allowed

We claim that for X with no B-projective summand the vanishing is
equivalent to

    X ≅ i₀ Z(V) ⊕ (i₁ S_s)^r                           (1)

for arbitrary finite-dimensional V over k with a t-action and r≥0.
Write X₀,X₁ for its diagonal H-modules, with structure maps given by
multiplication by DH in each direction.

For projective-free X any map to a simple through a projective is zero.
Indeed the image of a map to any indecomposable projective lies in
its radical, since a surjection would split. Likewise any map from a
simple through a projective is zero. A map out of an indecomposable
projective nonzero on its simple essential socle would be an injection,
and would split by self-injectivity. The two summands i₁S_a and
L(i₀S_a) in M therefore imply

    Hom_B(X,i₁S_a)=0,       Hom_B(i₀S_a,X)=0.               (2)

First we prove X₁ DH=0. Put J=X₀ DH inside X₁. The first vanishing
in (2) says that X₁/J has only S_s in its H-top. Since S_s=e_s H
is simple projective, the quotient is a sum of S_s and the quotient
map splits over H. The summand J is already killed by the returning
DH. Each chosen generator of one of the S_s summands gives a map
from the B-projective at (1,s) into X. On the old block 0 this is a
map from I_s. Its kernel contains the socle S_s of I_s since the whole
projective cannot embed into X. Hence its image there is a quotient of

    I_s / S_s ≅ S_a².

The image is killed by the next DH, and a nonzero such image would
contradict the second vanishing in (2). Thus X₁ DH=0.

Next X₀ has no nonzero H-projective summand. Otherwise its projection
onto an indecomposable such summand yields a B-surjection X→i₀(e_b H)
by X₁ DH=0. The summand i₀H in M forces this map to factor through
B-projectives. Such a factorization lifts to the B-projective cover at
(0,b). Any lift is onto by surjectivity on the simple top, a
contradiction to projective-freeness. Since H is hereditary, the image
of any H-map X₀→H is projective and hence splits off X₀. We conclude

    D(X₀⊗_H DH) ≅ Hom_H(X₀,H)=0.

It follows that X₀ DH=0 as well. So X is a sum of two inflations,
with X₁ a sum of S_s by (2).

Between two modules inflated at the same block no nonzero map factors
through a B-projective. For a projective generated at that block any
map from the first module to the projective is zero by the essential
socle in the other block. For a projective generated at the other block
every map from the projective to the second module is zero. Thus the
remaining R tests in M say

    Hom_H(R,X₀)=0=Hom_H(X₀,R).

The first group identifies with ker u_{X₀} by choosing the image at a,
and the second with D coker u_{X₀} by choosing the functional at s.
This proves the necessity of (1).

Conversely all the modules (1) are projective-free by the block
description of B-projectives. The two tests (2) hold, the R tests
hold by invertibility of u, and Hom_H(Z(V),H)=0. For the last assertion,
a map to e_s H vanishes by surjectivity of u. For a map to e_a H the
u equation puts the image at s in the first arrow line, while the v
equation puts its composite with t in the second arrow line and forces
the map at a to vanish. This proves sufficiency.

## 3. Removing one indecomposable

Write Y=i₁S_s. Let U be the additive summand closure of proj A and the
i₀ Z(V). Thus by (1) E has exactly one indecomposable outside U, namely
Y. All maps between Y and i₀ Z(V) in either direction are zero by
support. Maps between Y and projectives admit finite approximations in
both directions since there are only finitely many indecomposable
projectives and all Hom spaces are finite-dimensional. Hence U is
functorially finite in E, including simultaneous approximations for
all objects of the completion.

Let P be the old projective at (1,s). Its quotient to Y gives

    0 → i₀ I_s → P → Y → 0.

The last arrow is a right U-approximation, using projectivity and the
vanishing just proved. In the functor category on U we thus have

    0 → Hom_A(−,i₀ I_s)|U → U(−,P) → E(−,Y)|U → 0.         (3)

The first functor is not finitely generated. Otherwise there are finitely
many objects of U mapping to i₀ I_s through which all maps from objects
of U to i₀ I_s factor, allowing sums. On inputs i₀ Z(V) the contributions
through projectives vanish, by the same-block observation and
Hom_A(Q,i₀ I_s)=0. The remaining finitely many objects are i₀ Z(V_j).
Choose an irreducible monic polynomial p in k[t] dividing none of the
annihilating polynomials chosen for the V_j. This is possible over every
field, by taking a factor of one plus a nonconstant common multiple.
For V=k[t]/(p) all Hom_{k[t]}(V,V_j) vanish, yet

    Hom_A(i₀ Z(V),i₀ I_s) = Hom_H(Z(V),I_s) ≅ D V ≠ 0.

This contradicts the factorization. In (3) the middle term is finitely
generated projective. Its quotient cannot be finitely presented, since
for a finitely presented quotient of such a projective the kernel is
finitely generated, by comparison with a finite presentation.

The [restriction criterion](2026-09-24-203925-criteria-for-joins-and-meets.md#binary-operations-and-finite-presentation-tests)
now proves that U is not a representative. The two restricted Hom
functors are finitely generated for every object but the contravariant
one for Y lacks finite presentation. Equation (3) also shows directly
that P→Y has no weak kernel in E. Indeed a weak kernel would give a
finite factorization test on U after taking a right U-approximation
of its domain. Thus the example is compatible with the positive
coherent-completion result.

## Canonical implications

Functorial finiteness alone fails to replace the two finite-presentation
requirements for intermediate categories on the Hom-finite domain.
The failure already occurs with a finite-dimensional algebra as the
initial representative, over every field, on deleting a single
indecomposable from its completion.
