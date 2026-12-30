# Least counterexamples to Asai have a faithful brick label

Date: 2026-11-11T10:17:31+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

A is a finite-dimensional algebra over a field k, modules are
finite-dimensional right modules. (T,F) = (T(M),F(N)) is a bicompact
torsion pair, H = F[1]*T its HRS heart, D and U its lower and upper
canonical label semibricks, so the simple objects of H are the members of
D and the shifts W[1], W in U. "Length" means length in H and may be
infinite; an object is *infinite* if its length is.

This note does not settle Asai's conjecture. It proves two reductions.

## Inputs

1. Heart facts (Claim 74; rederived in the
   [finite-field audit](2026-11-11-003616-independent-audit-of-finite-field-asai.md),
   Sections 1 and 3). Every nonzero object of H has a simple subobject
   and a simple quotient. A *relative T-simple* is a nonzero X in T with
   no proper nonzero submodule in T; it is V/K with V in D and K in F, and
   0 -> V -> X -> K[1] -> 0 is exact in H. Call V a *parent* of X. Dually
   a relative F-simple Y embeds in some W in U with W/Y in T; W is a
   parent, and 0 -> W/Y -> Y[1] -> W[1] -> 0 is exact in H. Every module
   in T has a finite filtration, exact in H, by relative T-simples, and
   dually for F. So if H is not a length category, some relative simple
   (shifted on the F side) is infinite.
2. Claim 168: no object of H is isomorphic to a proper subquotient of
   itself. (Proved for all objects: a monic and an epic A -> X give A
   isomorphic to X, and a monic or epic endomorphism in a Hom-finite
   abelian category is invertible.) So "proper subquotient" is a strict
   partial order on isomorphism classes.
3. Claim 89: for a two-sided ideal I, (T ∩ mod A/I, F ∩ mod A/I) is a
   bicompact torsion pair of mod A/I.
4. Claim 74: T is functorially finite if and only if H is a length
   category.

## 1. Hearts of quotient algebras

Let I be an ideal, (T_I,F_I) the restricted pair and H_I its heart.
Restriction mod A/I -> mod A is exact and sends T_I into T and F_I into F,
so it induces an exact faithful functor H_I -> H. In particular:

- strict chains of subobjects stay strict, and lengths add along the
  image of a composition series;
- an object of H_I whose image is simple in H is simple in H_I. So every
  canonical label killed by I is simple in H_I (shifted if it is in U).

**Lemma 1.** Let s be a simple object of H_I lying in T_I. Then s is a
relative T-simple of the original pair. If one of its parents V is killed
by I, then s is isomorphic to V. Dually for simple objects Y[1] of H_I
with Y in F_I.

Proof. Let s' be a proper nonzero submodule of s lying in T. It is an
A/I-module, so it lies in T_I, and s/s' lies in T_I. So
0 -> s' -> s -> s/s' -> 0 is exact in H_I, against simplicity. If a parent
V is killed by I, the surjection V -> s is a nonzero morphism of H_I
between simple objects, hence an isomorphism. ∎

## 2. The faithful-label reduction

**Theorem 2.** Assume that over every proper quotient algebra of A every
bicompact torsion class is functorially finite. If T is not functorially
finite, there is an infinite relative simple (a relative T-simple, or a
relative F-simple taken with the shift) all of whose parents are faithful
A-modules. In particular some canonical label is a faithful brick.

Proof. Let Λ be the set of canonical labels g with ann(g) != 0. For g in
Λ the restricted pair over A/ann(g) is bicompact (input 3), functorially
finite by assumption, so its heart H_g is a length category (input 4).
Let C be the set of images in H of the simple objects of all H_g, g in Λ.
It is finite up to isomorphism.

Let s be an infinite relative T-simple with a parent V in Λ. Then s is a
quotient of V, so it is killed by ann(V) and lies in H_V. The surjection
V -> s is a nonzero morphism of H_V from the simple object V. If s were
simple in H_V, it would be isomorphic to V, which has length one in H. So
s has a composition series in H_V with at least two factors. Its image is
a strict filtration of s in H whose factors lie in C. Lengths add, so some
factor is infinite. It is a proper subquotient of s, and by Lemma 1 it is
again an infinite relative simple (shifted if it comes from F).

The same holds for an infinite relative F-simple Y with a parent W in Λ:
Y is a submodule of W, the inclusion gives a nonzero morphism Y[1] -> W[1]
of H_W onto a simple object, and Y[1] is not isomorphic to W[1].

Suppose T is not functorially finite and take an infinite relative simple
s_0 (input 1). As long as s_i has a parent in Λ, choose s_(i+1) in C as
above, a proper infinite subquotient of s_i. If this never stopped,
s_1,s_2,... would be a strictly decreasing sequence in the finite set C,
giving an object isomorphic to a proper subquotient of itself, against
input 2. So some s_i has no parent in Λ. It has at least one parent, and
all its parents are faithful. ∎

**Corollary 3.** A counterexample to Asai's conjecture of least dimension
over a given field has a canonical label that is a faithful brick. If it
is a lower label V, then DA lies in Fac V^m ⊆ T; if it is an upper label
W, then A lies in Sub W^m ⊆ F.

**Remark 4 (cover form).** The same proof with two ideals gives: if the
canonical labels are the union of two subsets G_1, G_2 with
ann(G_1) != 0 != ann(G_2) and ann(G_1) ∩ ann(G_2) = 0, and the restricted
pairs over A/ann(G_i) are functorially finite, then T is functorially
finite. Here every module is an extension of an A/ann(G_1)-module by an
A/ann(G_2)-module, the simples of each quotient heart that are not labels
are quotients or submodules of labels in the other subset, and they are
not simple in the other heart. Theorem 2 implies the conclusion for a
least counterexample; the cover form needs only the two quotients.

## 3. The induction kernel of a ring epimorphism

Let A -> E be a ring epimorphism of finite-dimensional algebras, so that
restriction mod E -> mod A is fully faithful. Assume all canonical labels
of (T,F) are (restrictions of) E-modules. Put

    K = { X in mod A : X tensor_A E = 0 }.

By adjunction Hom_A(X,Z) = Hom_E(X tensor_A E, Z) for an E-module Z. So
T = {X : Hom_E(X tensor_A E, U) = 0}, dually
F = {X : Hom_E(D, Hom_A(E,X)) = 0}, the class K lies in T, and
Hom_A(X,Z) = 0 for X in K and every E-module Z.

**Lemma 5.** Every nonzero X in K is infinite.

Proof. Put Θ = Tor_1^A(X,E), a finite-dimensional E-module. The derived
adjunction RHom_A(X,Z) = RHom_E(X tensor^L_A E, Z), with
X tensor_A E = 0, gives a natural isomorphism

    Ext^1_A(X,Z) = Hom_E(Θ,Z)        for E-modules Z.

Let 0 -> Θ -> X_u -> X -> 0 be the extension corresponding to the identity
of Θ. By naturality the connecting map Hom_A(Θ,Z) -> Ext^1_A(X,Z) is this
isomorphism, so Hom_A(X_u,Z) = 0 for every E-module Z, that is, X_u lies
in K ⊆ T.

X is a nonzero object of H, so it has a simple quotient. It is not a lower
label V, since Hom_A(X,V) = 0. So Ext^1_A(X,W) = Hom_H(X,W[1]) != 0 for
some W in U, hence Hom_E(Θ,W) != 0, and the torsion-free part fΘ of the
A-module Θ is nonzero. The triangle Θ -> X_u -> X gives the exact sequence
of H

    0 -> tΘ -> X_u -> X -> (fΘ)[1] -> 0.

So X' = X_u/tΘ is a proper subobject of X in H. As a module it is a
quotient of X_u, so it lies in K, and it is nonzero because
dim X' = dim X + dim fΘ. Repeating gives a strictly decreasing infinite
chain of subobjects of X. A finite-length object has none. ∎

**Corollary 6.** In the situation of Claim 180 (A -> E injective, all
finite E-modules of finite heart length, C = E/A), the pair (T,F) is
functorially finite if and only if A = E.

Proof. C tensor_A E = 0, so by Lemma 5 a nonzero C is infinite; Claim 180
says functorial finiteness is equivalent to C having finite length. If
A = E every module has finite length. ∎

**Corollary 7.** Every relative T-simple V/K is either an E-module (K is
an E-submodule of V) or lies in K (K generates V over E). In the situation
of Claim 180 the first kind is finite and the second infinite. Dually for
relative F-simples and the coinduction kernel.

Proof. Let K^ be the E-submodule of V generated by K. The module K^/K is
killed by - tensor_A E, so it lies in T. It is a submodule of the relative
simple V/K, so it is 0 or V/K. ∎

**Corollary 8.** If the canonical labels of a bicompact pair form a
semibrick (that is, also Hom(U,D) = 0) whose sum is faithful, and A is not
semisimple, then T is not functorially finite. Here E is the product of
the algebras End_(End_A(g))(g) over the labels g, a semisimple algebra
whose modules are the sums of labels; A -> E is an injective ring
epimorphism because restriction is fully faithful, it is not surjective
because A is not semisimple, and C = E/A is a nonzero member of K. So
such a pair, if it exists, is a counterexample; none is constructed here.

## 4. What remains

By Theorem 2 the open case of the induction is a canonical label that is
a faithful brick V: A is a subalgebra of End_k(V) with scalar commutant,
and no proper quotient algebra contains V. The argument above gives no
second length heart in which the proper quotients of V (or the proper
submodules of V, if V is an upper label) are visible as non-simple
objects.

## Canonical implications

- New claim: the faithful-label reduction (Theorem 2, Corollary 3) and the
  induction-kernel lemma with its corollaries (Lemma 5, Corollaries 6–8).
- Asai's conjecture stays open.
