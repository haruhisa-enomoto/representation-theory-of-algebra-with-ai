# Algebraically closed extension preserves the all-wide hypothesis

Date: 2026-09-22T21:58:41+09:00
Agent: /root
Status: proved/agent; none of the campaign targets is resolved

## Statements

Let k be algebraically closed, K/k an algebraically closed field extension,
A a finite-dimensional k-algebra, and A_K=K tensor_k A. Use finite-dimensional
left modules. Write X_K=K tensor_k X. A is brick-discrete when it has only
finitely many brick isomorphism classes in each total dimension.

**Theorem.** The following assertions hold in arbitrary characteristic.

1. If A is brick-discrete, extension of scalars gives a bijection on brick
   isomorphism classes and on semibricks, and an order isomorphism
   wide(A) -> wide(A_K). The wide-category map sends Filt_A(S) to
   Filt_(A_K)(S_K). It preserves and reflects functorial finiteness.
2. Every wide subcategory of mod A is functorially finite if and only if
   the same holds for mod A_K.
3. A admits an infinite semibrick if and only if A_K does. Brick-finiteness
   and brick continuity are also invariant. Consequently the truth of the
   Enomoto and Angeleri Huegel--Sentieri assertions for this fixed algebra
   is invariant under K/k.

Here the map on wide categories is extension closure of scalar extensions,
not the essential image of the scalar-extension functor on all objects.
Arbitrary extensions over K need not themselves descend as modules.

The projective-generator descent below does not use the inherited
all-wide/left-finite equivalence or the all-tame Asai proof. There is no
specialization in the multiplication constants of A and no assertion about
changing characteristic or about non-algebraically-closed extensions.

## Bricks and finite orbit sets

We may replace A by a basic algebra. For a dimension vector d, let V_d be
its representation variety and U_d its brick locus. The equations for
endomorphisms make U_d open: dimension one is the minimum endomorphism
dimension of a nonzero module. Hom spaces between scalar-extended finite
modules are obtained by tensoring their Hom spaces with K. Thus a k-brick
stays a brick and two k-modules that become isomorphic were already
isomorphic. For the latter assertion, the invertible locus in Hom_A(X,Y)
is defined over k; if it has a K-point it has a k-point.

Suppose U_d(k) consists of finitely many orbits, represented by B_1,...,B_r.
The orbit images are constructible subsets defined over k. Their finite
union covers U_d: a nonempty constructible complement in a finite-type
k-variety would have a k-point. After base extension, that union still
covers (U_d)_K. Every K-brick of dimension d is therefore isomorphic to
some (B_i)_K. One can express the same argument by the finite-type
incidences of an invertible intertwiner with B_i, so it does not assume
that an arbitrary rational-point image commutes with extension.

If A is brick-discrete, apply this to every d. It gives the asserted
brick bijection. Hom base change then gives a bijection on all semibricks,
including infinite sets, since pairwise Hom-orthogonality is preserved and
reflected.

The argument also proves that brick continuity is preserved and reflected.
If infinitely many bricks exist over k in one dimension, they remain
pairwise nonisomorphic over K. If only finitely many exist over k in each
dimension, the orbit argument prevents new K-orbits. Similarly total
brick-finiteness is preserved and reflected.

## Filtrations and the wide-subcategory order

For a semibrick S, its extension closure Filt_A(S) is wide and its simple
objects are precisely S. Every wide subcategory of mod A is of this form:
it is a length category because chains of its subobjects are chains of
ordinary finite-dimensional submodules.

Under brick-discreteness every A_K-semibrick is S_K for a unique S. For a
finite A-module X one has

    X_K in Filt_(A_K)(S_K)  iff  X in Filt_A(S).             (1)

The forward direction uses only the finitely many factors in a chosen
filtration of X_K. Fix their order and dimension vectors. Flags of these
dimensions, together with isomorphisms of the successive factors to the
chosen members of S, are finite-type algebraic data over k. Invariance
of the flag under A and the intertwining equations are polynomial;
invertibility of the factor identifications is open. A K-point implies a
k-point, giving the filtration of X. The reverse implication is exactness
of scalar extension.

Inclusion Filt(S) subset Filt(T) is equivalent to S subset Filt(T).
Equation (1) therefore proves preservation and reflection of inclusion.
The semibrick bijection proves surjectivity on wide categories. This gives
the order isomorphism in part 1.

## Ascent of functorial finiteness

Let W=Filt_A(S) be functorially finite. By the finite ring-epimorphism
description, it is the essential image of restriction along a k-algebra
epimorphism A -> B with B finite-dimensional and Tor_1^A(B,B)=0.
The simple B-modules restrict to S, which is consequently finite.

Tensoring with K preserves the multiplication isomorphism
B tensor_A B -> B and the Tor vanishing. Hence A_K -> B_K is again a
ring epimorphism with Tor_1=0. As k is algebraically closed, B/rad B is
split semisimple; its simple modules remain simple and exhaust the
simples of B_K. The new restriction image is exactly Filt_(A_K)(S_K),
so that category is functorially finite.

The source for the correspondence is Marks--Stovicek,
*Torsion classes, wide subcategories and localisations*,
arXiv:1503.04639v2, `source/arxiv-source.tex`, lines 347--355,
Proposition `bireflective subcat`. Lines 149--151 give the algebraically
closed, finite-dimensional, left-module conventions used here.

## Descent of a finite projective generator

Let S be any k-semibrick and assume W_K=Filt_(A_K)(S_K) is functorially
finite. It has a finite projective generator P_K. Its simple set S_K is
finite, so S={S_1,...,S_r} is finite. Choose a filtration of P_K by this
semibrick and an epimorphism P_K -> (S_i)_K for every i. These choices
exist because P_K is a generator.

Projectivity inside W_K implies

    Ext^1_(A_K)(P_K,(S_i)_K)=0 for every i.                (2)

The Ext group here is ambient: W_K is full and extension closed, so its
Yoneda Ext^1 agrees with the ambient Ext^1.

The existence of a module P with the chosen finite filtration type,
epimorphisms to all S_i, and Ext^1_A(P,S_i)=0 is a finite-type constructible
condition over k. For clarity about the last condition, compute Ext^1 by
the first three terms of the ordinary bar-resolution cochain complex.
Their vector-space dimensions are fixed when dim P and dim S_i are fixed,
and their differentials depend polynomially on the representation matrices.
Since consecutive differentials compose to zero, vanishing of H^1 is a
rank condition (indeed open). No family of minimal projective resolutions
or uniform bound on projective dimensions is required.

The chosen P_K supplies a K-point of this finite-type locus. Algebraic
closure supplies a k-point P. Thus P belongs to W=Filt_A(S), surjects
onto every S_i, and has Ext^1_A(P,S_i)=0 for all i.

Induction on an S-filtration, using the long exact Ext sequence, gives
Ext^1_A(P,X)=0 for all X in W. Hence P is projective in W. It generates
W: for 0 -> X' -> X -> S_i -> 0, lift P -> S_i through X using this
projectivity, and combine the lift with a surjection P^m -> X' obtained
inductively. This gives P^(m+1) ->> X.

Therefore W is equivalent to the module category of the finite-dimensional
algebra End_A(P)^op and is functorially finite in mod A. One can see the
last conclusion directly: the exact full inclusion, written as a tensor
functor from that finite module category, has finite-dimensional left and
right adjoints. Its unit and counit are the required approximations.
This proves descent. The empty semibrick gives the zero category and
requires no generator.

Together with ascent this proves the functorial-finiteness assertion in
part 1, and in fact proves that assertion for any individual scalar-
extended semibrick without assuming global brick-discreteness.

## The global hypothesis and infinite semibricks

Mousavand--Paquette prove that an infinite brick family in one dimension
contains an infinite semibrick. The checked input is
*Hom-orthogonal modules and brick-Brauer-Thrall conjectures*,
arXiv:2407.20877v2, `source/arxiv-source.tex`, lines 580--594,
Proposition `2nd bBT gives an infinite family of orthogonal bricks`.
The theorem works over every algebraically closed field; it does not
require uncountability or either unresolved brick conjecture.

If A is not brick-discrete, both A and A_K admit infinite semibricks by
this theorem and brick-continuity invariance. Their extension closures
have infinitely many simple objects, so cannot be functorially finite.
Thus part 2 holds in this case, with both sides false, and the infinite-
semibrick assertion holds with both sides true.

If A is brick-discrete, part 1 gives a bijection on all semibricks and an
order isomorphism on wide categories preserving and reflecting functorial
finiteness. This proves part 2 and the remaining case of part 3. Combining
with brick-finiteness invariance proves the assertions about the two
conjectures for a fixed algebra.

## Audit and remaining boundary

The argument uses only finite-type descent, elementary Hom and Ext base
change, the finite-wide-category characterization, and the published
fixed-dimension semibrick theorem. In particular it does not infer that
all modules over K descend, does not specialize an infinite semibrick one
member at a time, and does not assume that an individual functorially
finite wide category has rank at most the ambient rank. Infinite semibricks
are transported only after establishing a bijection on the entire brick
set, or supplied by the fixed-dimension theorem.

If A is defined over an algebraically closed subfield k_0 of k, its
all-wide hypothesis and the truth of the AHS assertion can thus be tested
over k_0. In particular one may use the algebraic closure of the field
generated by the finitely many structure constants, or extend to an
uncountable algebraically closed field. This does not remove the possible
infinitely many incomparable proper wide subcategories in a minimal
counterexample. The full campaign goal remains open.

## Canonical implications

Record the scalar-extension theorem as Claim 128 in the owning four-target
thread and link it from the September 22 campaign. Existing claims about
Asai scalar extension are unchanged; they concern bicompact torsion pairs,
whereas this result concerns semibricks and arbitrary wide subcategories.
No algebra computation, data output, manuscript edit, or full resolution
is part of this checkpoint.
