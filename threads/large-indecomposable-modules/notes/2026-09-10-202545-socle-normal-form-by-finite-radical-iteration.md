# Socle normal form by finite radical iteration

Date: 2026-09-10T20:25:45+09:00
Agent: GPT-6
Status: proved/agent

## Statement

Let B be a split basic finite-dimensional algebra over any field k, with
J=rad B. Fix primitive idempotents e_x,e_y in a complete orthogonal set.
Suppose the (e_xBe_x,e_yBe_y)-bimodule e_xBe_y is not uniserial, meaning
that its subbimodules do not form a chain. Then there is a quotient C of B
and independent s,t in e_x(rad C)e_y annihilated on both sides by rad C.
The quotient remains split basic and the primitive idempotents survive.

The proof uses only a finite radical iteration. It avoids passage to a
tensor product algebra and an application of Nakayama's lemma. The corner
layer surviving in the quotient is identified exactly, rather than merely
bounded below in dimension.

## 1. A nonuniserial corner has a layer of dimension at least two

Write Delta=e_xBe_x, Delta'=e_yBe_y, and define

    D_0=e_xBe_y,
    D_(i+1)=(e_xJe_x)D_i+D_i(e_yJe_y).

These are subbimodules of D_0. Also D_i is contained in J^i, by induction,
so D_i=0 for sufficiently large i. The corner radicals are e_xJe_x and
e_yJe_y: each is nilpotent with corresponding corner quotient k.

Suppose every D_i/D_(i+1) has dimension at most one. Given a nonzero
subbimodule U of D_0, choose the largest i for which U is contained in D_i.
Then U is not contained in D_(i+1), so the dimension assumption gives

    D_i=U+D_(i+1).

Multiplying on the left by e_xJe_x and on the right by e_yJe_y gives

    D_(i+1) contained in U+D_(i+2),

because U is a subbimodule. Substitution yields D_i=U+D_(i+2).
Repeating the same step gives D_i=U+D_j for every j>i. Eventually
D_j=0, so U=D_i. Hence every subbimodule is one of the D_i, including
zero, and all subbimodules form a chain. This contradicts the hypothesis.

Therefore dim_k D_i/D_(i+1)>=2 for some i. Fix such an i and set L=D_i.
Then L is contained in J. If x!=y, this already holds for D_0 since
B/J is a product of copies of k. If x=y, the layer D_0/D_1 is k, so
i>=1 and L is contained in J as well.

## 2. Make the layer annihilated on both sides

Set

    T=BLB,    K=JT+TJ,    C=B/K.

Here T and K are two-sided ideals, T is contained in J, and K is contained
in J^2. Thus C is split basic, rad C=J/K, and the complete set of primitive
idempotents survives. The ideal T/K is annihilated by rad C on both sides.

Since L=e_xLe_y is stable under its two corner algebras, taking corners
gives the exact equalities

    e_xTe_y=L,
    e_xKe_y=(e_xJe_x)L+L(e_yJe_y)=D_(i+1).

For example, J B=J reduces e_x J B L B e_y to
(e_xJe_x)L(e_yBe_y)=(e_xJe_x)L; the right-hand term is the same argument
on the other side. Consequently

    e_x(T/K)e_y = L/D_(i+1).

This space has dimension at least two. Choose s,t as the images of two
independent classes in it. They lie in e_x(rad C)e_y because T is
contained in J, and (rad C)s=s(rad C)=(rad C)t=t(rad C)=0 because
T/K is annihilated on both sides. This proves the statement.

## Canonical implications

This is an agent proof, not owner-checked. It supplies the same normal form
needed by Claim 1, under the split-basic hypothesis. The existing structural
input supplies a nonuniserial corner in the non-distributive case over an
algebraically closed field; that input is unchanged. No conclusion about
arbitrary-field non-distributive algebras beyond the stated split-basic
hypotheses is asserted.

The finite-iteration argument replaces the tensor-algebra and Nakayama
portion of the existing normal-form proof, while the two corner equalities
shorten the quotient check. Together with
[intrinsic recovery of the Kronecker relation](2026-09-10-202439-recover-kronecker-relations-without-lifting.md),
this gives a non-distributive route using a radical layer, a quotient
module, and naturality of a kernel. No projective-cover verification or
endomorphism lifting is required.

The normal form is an internal proof ingredient, so no new catalog claim is
created. No new literature input, computation, manuscript edit or writing-state
change is made.
