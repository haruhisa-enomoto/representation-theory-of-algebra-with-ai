# Relative injectives and all definable subcategories through a torsion pair

Date: 2026-12-22T06:51:08+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra. In mod A fix a torsion
pair (t,f) and a wide interval J=[a,b] through t with category
W=b∩a^⊥. Consider the following **ordinary modules**, with all
tests finite:

    ℰ(J) = {Y∈Mod A : Hom_A(b,Y)=0=Ext¹_A(a^⊥,Y)},
    ℰ(t) = ℰ([t,t]).

Thus ℰ(t) consists of the modules in the large torsion-free class
which are injective against the finite objects of f for first
extensions. The tests define a definable category, and
ℰ(J)=ℰ(a)∩ℰ(b). Let C=A/tA, where tA is the t-radical of the
regular module. Use subscripts C for restriction to mod C,
including J_C=[a_C,b_C]. We have f_C=f since tA is exactly
its annihilator. Write h_t=f[1]∗t for the small tilted heart,
and S_J for its Serre subcategory with both cohomologies in W.
Use the analogous notation over C.

[Angeleri Hügel–Laking–Sentieri, Theorem A](https://arxiv.org/abs/2602.15798v1)
(source ALS2_arXiv.tex lines 213–226 and §5 on closed rigid
sets) classify wide intervals by closed rigid sets in the
derived Ziegler spectrum. Their passage to the module spectrum
also uses the faithful quotient, see the argument at line 1080.
Here we compute the ordinary coherent functor category, including
for modules which are not pure-injective. We use the standard
Serre correspondence for definable categories, as in
[Schlegel](https://arxiv.org/abs/2507.22192v1), source lines
144–175, citing Krause. In particular the category of coherent
tests on a definable subcategory is the Serre quotient by tests
vanishing there.

## The results

Let pp(𝒳) denote that category of tests, in the covariant
convention.

1. There are equivalences and a full exact embedding

       pp(ℰ(J))ᵒᵖ ≃ h_{t_C}(C)/S_{J_C}  ↪  h_t/S_J.              (1)

   The embedding is induced by restriction of scalars, is closed
   under all subobjects and quotients and has image the subobjects
   of the images of F[1], F∈f. Each representable H_X=Hom_A(X,−)
   maps to (X/tX)[1] modulo the Serre subcategory. In particular
   the embedding is an equivalence if A∈f. Under (1) the modules
   of ℰ(J) are the exact contravariant k-linear functors on the
   smaller quotient to vector spaces. The value on C[1] recovers
   the module, including its C-action.
2. **Every definable subcategory of ℰ(t)** is ℰ(J) for some wide
   interval J through t. Two give the same category iff their
   restrictions J_C agree. More precisely the lattice of definable
   subcategories of ℰ(t) is anti-isomorphic to the lattice of wide
   intervals through t_C in tors C. Every such interval over C
   occurs by restriction. All these subcategories are extension
   closed in Mod A. Every extension with both ends in ℰ(t) is
   pure. In fact

       Ext¹_A(X,Y) = PExt¹_A(X,Y)
               for X∈a^⊥ in Mod A, Y∈ℰ(J).                      (2)

3. A is E-finite iff for **every** t the lattice of definable
   subcategories of ℰ(t) is finite. Equivalently one can require
   ACC, DCC, or that every definable subcategory of each ℰ(t)
   be given by a single coherent vanishing relative to ℰ(t).
   In the finite case there are at most 2^rank(C) subcategories,
   and each is given inside ℰ(t) by **one Hom and one Ext¹
   vanishing** on finite A-modules. Otherwise for some t the
   lattice contains a copy of the power set of an infinite
   semibrick.
4. A is brick-finite iff for every t every nonzero member of
   ℰ(t) has a nonzero finite-dimensional direct summand.

No E-finiteness is used for 1 and 2. Applied to a maximal interval
I avoiding functorially finite points in E-finite type, these
formulas identify ℰ(I) with the
[minimal definable category of ordinary coherent tests](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md).

## Restriction of hearts

The t-decomposition of any C-module takes place in mod C, as do
the a- and b-decompositions. In particular W_C=b_C∩a_C^⊥
with perpendicular in mod C, and J_C is wide since W_C is
closed under kernels, cokernels and extensions there. The proof
of [the embedding by restriction](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md#passing-to-an-algebra-with-faithful-torsion-free-class)
works without the coatom assumption and before passing to
quotients. Indeed every object in h_{t_C}(C) embeds in an F[1],
F∈f, using a projective C-presentation of its degree-zero
cohomology and dimension shifting for the two-extension.
A subobject of F[1] in h_t is the kernel of a map F[1]→F′[1]
with F′∈f, hence lifts over C. Thus restriction is exact,
faithful and closed under taking subobjects, with inclusions
lifting. The graph construction gives fullness and closure
under quotients. Its inverse image of S_J is exactly S_{J_C}.
Subobjects still lift in Serre quotients, giving the embedding
in (1) by the same argument.

This also proves surjectivity on the indicated wide intervals.
Indeed any Serre subcategory on the smaller side lifts to a
Serre subcategory of h_t by taking filtration closure of its
image. This is Serre by intersecting and projecting filtrations.
The inverse image is the original subcategory because all
subquotients lift. Now apply the
[Serre correspondence for wide intervals](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md).

## Precisely the two tests

Write ℙ for coherent covariant tests on mod A. The exact
contravariant functor

    E:ℙ→h_t,        H_X↦(X/tX)[1]

is constructed by the [projective presentation argument](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md#subobjects-in-the-tilted-heart).
It lands in the image of the smaller heart. After quotienting
out by the inverse image of S_J it identifies the opposite
quotient with h_{t_C}(C)/S_{J_C} by the same subobject lifting
and graph proof. We show that this kernel consists of exactly
the tests vanishing on ℰ(J).

First H_X belongs to the kernel for X∈b, by the Serre
correspondence. So does Ext¹_A(U,−) for U∈a^⊥. Indeed take
a projective presentation step K→P→U short exact. Under E
the Ext¹ test becomes the kernel of (K/tK)[1]→(P/tP)[1],
a quotient of tU in the tilted heart by the six-term exact
sequence. Here tU∈W. These tests therefore vanish under every
evaluation killing the kernel.

Conversely take Y∈ℰ(J). Then tA annihilates Y by testing
all maps A→Y, and

    Hom_C(b_C,Y)=0=Ext¹_C(a_C^⊥,Y).

Indeed the degree-one map on extension classes to A is
injective since splitting is reflected, and a_C^⊥=a^⊥∩mod C.
The contravariant functor on the smaller heart

    Z ↦ Hom_{D(Mod C)}(Z,Y[1])

is exact. Left exactness holds since Y[1] lies in the large
heart. For right exactness the obstruction Hom(Z,Y[2])
vanishes on F[1] by the Ext¹ tests, and on T∈t_C by dimension
shifting since a first C-syzygy lies in f. This functor kills
S_{J_C}, using the two tests on the corresponding cohomologies.
On (X/tX)[1] it gives Hom_A(X,Y), so via presentations it
recovers evaluation at Y on all of ℙ. Thus the evaluations
killing the kernel are exactly ℰ(J). The standard Serre
correspondence now proves equality of kernels and (1).

For the functor interpretation one can also argue directly.
An exact k-linear functor on ℙ is determined on H_X, and there
it gives a left exact contravariant functor on finite modules.
A finite free presentation computes this functor as Hom(−,Y)
for its value Y on H_A with the action given by right
multiplications on A. Presentations of coherent tests then
give evaluation everywhere, naturally also on maps. Finally
A/tA=C, so H_A goes to C[1].

## Definable subcategories and purity

At J=[t,t] formula (1) identifies the opposite category of
tests with h_{t_C}(C). Its Serre subcategories correspond to
all wide intervals over C through t_C, by the Serre theorem.
The preceding arguments identify their corresponding definable
subcategories with the asserted ℰ(J). They are extension closed
by their defining tests. In (2) any map from a finite module
to X has finite image in a^⊥, so every extension splits on
pullback along this map. This is the purity criterion.

## Finiteness tests

If A is E-finite so is C by the semibrick criterion. The bound
on the Serre lattice over C follows from the wide interval
theorem. Also ℰ(J) is defined inside ℰ(t) by a family of Hom
and Ext¹ vanishings. In a finite lattice one finite subfamily
suffices, hence one sum of tests of each kind. A single coherent
test suffices by addition.

If A is E-infinite take an infinite semibrick Σ and set
t={}^⊥Σ. Each B[1] with B∈Σ is simple in h_t by the dual
simple test for a semibrick generating a torsion class. It is
still simple on the smaller side since B∈f and restriction to
h_t is exact and faithful. Arbitrary subsets give distinct
Serre subcategories by filtration, hence the power set in 3
using complements. The Serre subcategory of objects filtered
by all these simples cannot be generated as a Serre subcategory
by any one object, since each such object uses only finitely
many of the types. Its corresponding relative definable class
therefore cannot be given by one coherent vanishing.

For 4, if A is brick-finite then t_C is functorially finite,
so the smaller tilted heart is a finite module category up to
equivalence. For clarity, any exact contravariant functor on
such a category to vector spaces is represented by an injective
module, by the finite presentation formula above and the
injectivity criterion on ideals. Every nonzero injective over
a finite-dimensional algebra has a finite-dimensional nonzero
direct summand by taking the envelope of a simple submodule.
It gives the desired summand under (1).

Conversely if every nonzero member of ℰ(t) has a finite nonzero
summand, all its indecomposable pure-injectives are finite.
Finite indecomposables are isolated by the simple coherent
functor test. The Ziegler spectrum of the definable class is
quasi-compact, so has only finitely many points. Definable
subcategories are determined by their points, giving E-finiteness
if this holds at all t. Here one can also see quasi-compactness
from the Serre correspondence: the underlying space functor is
a Serre generator, so the top of the Serre lattice is compact.
If A is now brick-infinite there is a non-functorially finite
t and an I containing it by interpolation. The nonzero
subcategory ℰ(I)⊆ℰ(t) has no nonzero finite member by (1)
and [the absence of integral sizes](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md#subobjects-in-the-tilted-heart).
It is closed under summands. This is a contradiction.
