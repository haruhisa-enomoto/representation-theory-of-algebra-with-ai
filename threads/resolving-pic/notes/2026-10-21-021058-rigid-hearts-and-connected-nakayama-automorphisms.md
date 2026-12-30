# Rigid heart objects and connected Nakayama automorphisms

Date: 2026-10-21T02:10:58+09:00
Agent: /root

Status: proved/agent for the arguments below, with the stated classical
rigid-orbit input; not independently audited or owner-checked.
The full Artin-algebra resolving PIC remains open. No novelty claim is made.

## The objectwise obstruction in a heart

Let A be a finite-dimensional self-injective algebra over a field k.
Write S for its stable category of finite left modules, [1]=Omega^(-1),
and nu for the Nakayama equivalence. Its Serre functor is nu[-1].
Let H be the heart of any t-structure on S.

**Lemma.** A heart object X satisfying nu X isomorphic to X in S is zero.

Indeed Serre duality gives

    D Hom_S(X,X) = Hom_S(X,nu X[-1]) = Hom_S(X,X[-1]) = 0.

The last equality is negative-Hom vanishing for heart objects. Hence
the identity of X is zero.

This is an objectwise application of the familiar negative-Serre
argument. It does not require nu to preserve the whole t-structure.
For comparison, Linckelmann's proposition for a nu-stable t-structure
is recorded in the [coaisle note](2026-10-20-232959-selfinjective-coaisles.md).

Call a finite A-module M rigid if Ext_A^1(M,M)=0.

**Theorem.** Suppose nu M is isomorphic to M for every rigid finite
A-module M. Then:

1. no heart in S has a nonzero rigid object;
2. every heart with enough injectives or enough projectives is zero;
3. every contravariantly finite resolving subcategory C of mod A is
   Frobenius, with projective-injectives precisely proj A;
4. every basic good Wakamatsu module is the basic projective generator.

In particular, resolving PIC holds for A.

**Proof.** Choose a projective-free module representative M of a heart
object X. The usual extension correspondence for a heart gives

    Ext_H^1(X,X) = Hom_S(X,X[1]) = Ext_A^1(M,M).

For clarity, the first identification sends a short exact sequence in
the heart to its triangle. Conversely, a map X to X[1] completes to
a triangle whose middle term is in the heart, by the long exact
t-cohomology sequence. This recovers the short exact sequence.

If X is rigid in H, the hypothesis fixes M under nu, so the lemma
forces X=0. In particular every projective or injective object of H
is zero. Enough projectives or injectives therefore forces H=0.

For a contravariantly finite resolving C, the
[finite-heart theorem](2026-10-21-004417-finite-heart-and-counting-defect.md)
gives a finite module category H as the associated heart, with

    s(H)=|T|-s(A),

where add T is the relative injective core of C. This heart has enough
injectives, so it is zero. Thus |T|=s(A).

Because A is self-injective, every ambient projective is also injective
in the inherited exact structure of C. The core already contains all
s(A) ambient projective classes; equality leaves no further classes.
Hence add T=proj A, and C has enough projective-injectives with these
objects. This proves the Frobenius assertion. The good-module conclusion
uses the established complete-pair/core equivalence. QED.

The module used here is an injective object of the heart, represented
inside S. It is not merely the relative injective core T. Fixing T
alone previously gave bounds on its t-cohomology, without vanishing.
The new hypothesis fixes the rigid heart injectives themselves.

## Connected automorphisms fix rigid modules

We first work over an algebraically closed field K. Let B be a
finite-dimensional K-algebra, and let Aut_K(B)^0 be the identity
component of its algebraic automorphism group.

**Lemma.** Twisting by every element of Aut_K(B)^0 fixes the isomorphism
class of every rigid finite B-module.

**Proof.** Represent a d-dimensional rigid module M by a point of
Rep_d(B). The classical rigid-orbit theorem says that its GL_d(K)-orbit
is open. Every twist of M is rigid, so its GL_d-orbit is also open.

The action map

    Aut_K(B)^0 -> Rep_d(B),       g |-> twisted module gM

is a morphism of varieties. The inverse images of the GL_d-orbits
meeting its image form a partition into open subsets. They are also
closed, because the complement of any one is the union of the others.
Connectedness forces this partition to have only one nonempty member.
The identity lies in the member corresponding to M, proving the claim.
QED.

The rigid-orbit input is classical, rather than a new assertion here.
A checked source is Claire Amiot and Steffen Oppermann,
*The image of the derived category in the cluster category*,
[arXiv:1010.1129v1](https://arxiv.org/abs/1010.1129v1):
the local source `references/items/arxiv/1010.1129v1/source/` at lines
478–497 states the open-orbit implication and attributes it to
Voigt, section 3.5. The argument above uses the open-orbit implication,
not that paper's cluster-category results.

Now let k be arbitrary, let A be a finite-dimensional Frobenius
k-algebra, and let alpha be a Nakayama automorphism. Put

    A_bar = algebraic closure of k tensor_k A.

**Theorem.** If the base extension alpha_bar belongs to
Aut(A_bar)^0, resolving PIC holds for A. More precisely, every
contravariantly finite resolving C in mod A is Frobenius with
projective-injectives proj A.

**Proof.** Let M be rigid over A. Flat base change of a finite
projective resolution gives

    Ext_A_bar^1(M_bar,M_bar)
      = algebraic closure of k tensor_k Ext_A^1(M,M) = 0.

The preceding lemma fixes M_bar under alpha_bar and its inverse.
The Nakayama equivalence on left modules is given by twisting by
one of these inverse conventions, so nu(M)_bar is isomorphic to
M_bar.

This isomorphism descends to a finite field extension L/k: its
matrix entries lie in a finite extension, since the algebraic
closure is algebraic over k. Its invertibility and module equations
then hold over L. On restriction to A, the resulting isomorphism is

    M^[L:k] isomorphic to (nu M)^[L:k].

Krull–Schmidt cancellation gives M isomorphic to nu M. Thus the
rigidity hypothesis of the first theorem holds over k itself.
Applying that theorem completes the proof. QED.

No ascent of the category C to the algebraic closure is required.
Only the individual rigid modules are extended and descended.

The condition is independent of the chosen Nakayama automorphism.
Two choices differ by an inner automorphism. Over the algebraic
closure, the unit group is an open subset of the affine space A_bar,
hence is connected; its conjugation image lies in Aut(A_bar)^0.
Multiplication by an inner automorphism therefore does not change
the identity-component condition.

Equivalently, it suffices to exhibit a connected algebraic group of
automorphisms whose image contains a Nakayama automorphism after
base extension.

## Diagonal Nakayama automorphisms and quantum complete intersections

Suppose a Frobenius algebra has a connected torus of automorphisms
containing a Nakayama automorphism. The preceding theorem applies
over any field after passing to its algebraic closure.

For example, let

    A=k<x_1,...,x_c> /
      (x_i^{a_i}, x_i x_j-q_ij x_j x_i for i<j),

where a_i>=2 and all q_ij are nonzero. Independent rescaling
x_i to lambda_i x_i preserves the displayed relations, giving
an action of the connected torus (G_m)^c over the algebraic closure.

These quantum complete intersections are Frobenius, and a Nakayama
automorphism rescales each x_i. Both facts, including the scalar
formula, are proved in Petter Andreas Bergh, *Ext-symmetry over
quantum complete intersections*,
[arXiv:0811.4309v1](https://arxiv.org/abs/0811.4309v1), local source
`references/items/arxiv/0811.4309v1/source/arxiv-source.tex`,
lines 341–369, lemma labelled `nakayama`. Its conventions may
replace the automorphism by its inverse; both lie in the same torus.

Thus the connected-automorphism argument gives resolving PIC for
these algebras over every field, with arbitrary nonzero commutation
parameters.

This example is not claimed as a new class of positive answers.
Weiheng Xia, *The Auslander–Reiten conjecture for quantum complete
intersections*, [arXiv:2609.24007v1](https://arxiv.org/abs/2609.24007v1),
already states the stronger criterion
Ext_A^1(M,M)=Ext_A^2(M,M)=0 implies projectivity, over every field.
The exact statement and scope were checked in local source
`references/items/arxiv/2609.24007v1/source/ARCforqci.tex`,
lines 103–121, Theorem A. Applied to a self-orthogonal good core,
that criterion also gives counting. The present proof does not
use it; the example illustrates the more general connected-
automorphism mechanism.

## What remains for the general self-injective case

Finite Nakayama orbits of rigid modules are insufficient for this
argument. The objectwise lemma uses nu X isomorphic to X, not
nu^m X isomorphic to X for an arbitrary positive m. Nor is
weak symmetry alone asserted to put the Nakayama automorphism in
the geometric identity component.

For a hypothetical counterexample with a nonzero finite heart,
every nonzero heart injective is rigid and must move to a
nonisomorphic object under nu. Such objects cannot occur under
the connectedness hypothesis above. The general action on rigid
heart injectives is still uncontrolled.

These theorems concern finite-dimensional self-injective algebras
over fields. They neither reduce general Artin algebras to that
case nor settle the full campaign target.

## Canonical implications

Claim 17 gains an objectwise rigidity criterion for vanishing of the
finite heart, with the geometric identity-component condition as
a sufficient hypothesis on Frobenius algebras over arbitrary fields.
It does not assume preservation of C by the Nakayama equivalence.
The established finite-orbit result is not upgraded to this stronger
fixed-point assertion.
