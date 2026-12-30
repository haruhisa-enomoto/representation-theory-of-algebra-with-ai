# Finite generation on both sides does not imply finite presentation

Date: 2026-09-26T17:48:54+09:00
Agent: /root
Status: proved/agent

## Scope

The owner asks whether Hom-finiteness permits replacing the two finite-
presentation conditions in the reflexive enlargement criterion by finite
generation, equivalently by functorial finiteness of the intermediate
subcategory. Two assertions must be distinguished. The example below
disproves the implication from reflexivity and finite generation on both
sides to finite presentation over a Hom-finite category. It does not settle
the stronger simultaneous approximation question for an intermediate
subcategory containing a known representative.

All assertions are symbolic and hold over every field k. There is no
finite computation or claim of literature novelty.

## A reflexive functor with infinitely many relations

Let A be the additive idempotent completion of the k-linear category with
objects a,b,d,c_1,c_2,... and arrows

    u_i:c_i→a,       f:a→b,       g:b→d,

subject to f∘u_i=0 and g∘f=0. All length-two paths are therefore zero.
Other than identities and the displayed arrows, all morphism spaces on
these objects are zero. In particular A is essentially small, Hom-finite,
additive, idempotent complete and Krull–Schmidt.

Write P_x=A(−,x) and P^x=A(x,−). Let F be the contravariant simple
functor supported at a: F(a)=k and F is zero on all other displayed
objects. Extend to finite sums and summands. There is an exact sequence

    0 → ⊕_{i≥1} P_{c_i} → P_a → F → 0.                (1)

Indeed the kernel has value k at each c_i, zero at a,b,d, and zero
transition maps. Each P_{c_i} is supported only at c_i. Thus F is
finitely generated, but the kernel in (1) is not finitely generated:
any finite family of generators covers only finitely many c_i.
A finitely presented quotient of a finitely generated projective has
finitely generated kernel, so F is not finitely presented.

Conjugacy uses F*(x)=Hom_Mod A(F,P_x). A natural transformation is
determined by v∈P_x(a)=A(a,x), subject to v∘u_i=0 for every i.
For x=a this excludes every nonzero scalar identity, and for x=b it
allows every multiple of f. At the remaining displayed objects the
value is zero. Consequently F* is the covariant simple S^b supported
at b. It has the finite projective presentation

    0 → P^d → P^b → F* → 0,                           (2)

where the first map is precomposition with g. In particular F* is
finitely presented and finitely generated.

Similarly, a transformation F*→P^x is specified by v∈A(x,b) with
g∘v=0. The only nonzero possibilities occur at x=a and are multiples
of f. Hence F** is the contravariant simple supported at a. Evaluation
at a sends 1∈F(a) to the functional which evaluates the transformation
represented by f to f∈A(a,b). It is nonzero and thus invertible between
one-dimensional spaces. At every other displayed object both sides
vanish. Therefore the canonical evaluation F→F** is an isomorphism.

We have proved:

    F≅F**,      F and F* finitely generated,
    F* finitely presented,      F not finitely presented.

The same computations also show that F* is reflexive. This may either
be read off directly from evaluation at b or deduced from reflexivity
of F and the triangular identity for conjugacy.

## What this says about approximations

For E=ref_fp C and a full additive summand-closed intermediate
C⊆U⊆E, functorial finiteness of U says precisely that

    H_Y=E(−,Y)|U and K_Y=E(Y,−)|U

are finitely generated for every Y∈E. The restriction theorem instead
requires both to be finitely presented. These functors are mutually
conjugate and reflexive, but the example above shows that those
properties and finite generation alone do not imply finite presentation
over a Hom-finite category.

The example is not asserted to realize A as such an intermediate U
with a known representative C⊆A and simultaneous approximations for
every Y in the ambient completion. Thus it is not a counterexample to

    C⊆U⊆ref_fp C and U functorially finite
        ⇒ ref_fp U≃ref_fp C by restriction.            (3)

Without additional hypotheses, (3) remains unresolved in this record,
including on the Hom-finite k-linear domain. When E has weak kernels
and weak cokernels it is proved in the
[approximation criterion](2026-09-24-203925-criteria-for-joins-and-meets.md#coherent-completions-reduce-the-test-to-approximations).
Finite additive type of U also suffices on the Hom-finite domain, since
its functor category is a module category over a finite-dimensional
endomorphism algebra and finite generation then implies finite presentation.

## Canonical implications

Strengthen the finiteness boundary in claim 28: even reflexivity and
finite generation of both functor and conjugate do not ensure finite
presentation. Retain claim 5's coherent-completion hypothesis for its
equivalence with functorial finiteness. Record (3) as an unresolved
refinement, without claiming that the example refutes it.
