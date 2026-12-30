# Audit of interval hearts, ICE covers and Grothendieck monoids

Date: 2026-09-12T21:39:00.827536+09:00
Agent: /root

Status: proved/agent for the imported arguments; proved/literature where stated
Provenance: received AI-assisted collection; the original TeX is preserved

The reader is assumed familiar with module categories, torsion pairs, wide
subcategories and Grothendieck monoids. Torsion and wide subcategories are
full, additive and closed under isomorphisms. Orthogonals in this note are
Hom-orthogonals unless an Ext degree is displayed. Hasse arrows point down.
All literature locators below refer to versioned local TeX under
`references/items/arxiv/<id>/source/`; see [SOURCES](../SOURCES.md).

<a id="eno-020"></a>
## Q20: regular congruence-uniform does not suffice

Attachment lines 1217–1304 give a twelve-element lattice. The supplied
cover table was independently checked by
[the finite-order verifier](../../../experiments/enomoto-questions/verify_regular_lattice.py).
It reconstructs meet and join, checks both semidistributive identities,
generates the congruences of all covers, and checks bijectivity of the
canonical maps from join- and meet-irreducibles to join-irreducible
congruences. This is the finite-lattice definition of congruence uniformity.
It then computes canonical edge labels from least join-irreducibles and
reconstructs the core-label sets rather than assuming the supplied labels.

The resulting graph has 12 vertices, 18 edges and degree three at every
vertex. The core-label sets of elements 7 and 10 have intersection {3,4};
only the sets at 0,3,4 lie below both, and those at 3 and 4 are incomparable.
Thus the core-label order has no meet for that pair. The
[computation manifest](../../../results/enomoto-questions/regular-lattice.md)
records exact software, output and replay command.

Enomoto 2201.00595v1, `arxiv-source.tex`, lines 1433–1456, identifies the
core-label order of a finite torsion lattice with its wide lattice for an
abelian length category. The latter is a lattice (intersections give meets,
wide closure gives joins). Hence the certificate is not a torsion lattice.
The webpage already recorded a negative answer; no identity with its linked
image is asserted. The concrete certificate has `verified-computationally`
status and the resulting impossibility deduction is `proved/agent`.

<a id="eno-027"></a>
## Q27: canonical saturation of an interval heart

Attachment lines 1476–1582 pass. For an essentially small abelian length
category A and a full isomorphism-closed C, let L={X:Hom(X,C)=0} and let
rX be the largest L-subobject. Such a subobject exists by finite length and
closure of L under quotients, extensions and finite sums. Let V_C be the
least torsion class containing C and closed under X↦rX. Explicitly iterate
finite sums, summands, quotients, extensions and r, starting at add C, and
take the union over all finite stages. Put U_C=V_C∩L.

Then C is a heart of a torsion interval iff X/rX∈C for every X∈V_C,
equivalently V_C∩L^⊥=C. In that event C=V_C∩U_C^⊥, and V_C is the least
upper endpoint among all its interval presentations.

The essential necessity check is that if C=V∩U^⊥ and X∈V, then U⊆L
and rX/t_U X is an L-subobject of the object X/t_U X∈C. It must vanish.
Thus rX=t_U X∈V, proving closure under r and containment V_C⊆V. Conversely,
for X∈V_C the subobject rX lies in U_C and is its torsion radical, so the
intersection criterion provides the required heart. Zero and empty-class
cases are handled by the same criterion. This is not a claim of finite
stabilization or an efficient algorithm.

<a id="eno-028"></a>
## Q28: regularity is prior literature

Sentieri 2607.15991v1, `wide_subcategories_finite_bricks.tex`, lines 125–129,
391–393 and 708–735, gives the essentially small abelian length convention,
torsion-finiteness iff brick-finiteness, and Hasse degree equal to the number
of simples. The attachment matches exactly, including the zero category.
This is `proved/literature`, already recorded by the brick thread’s
[existing-answer audit](../../brick-conjectures/notes/2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md).

<a id="eno-039"></a>
<a id="eno-040"></a>
## Q39–40: the two kinds of ICE covers

Attachment lines 2190–2467 pass. Fix an ICE-closed C and its least wide
hull W. Enomoto–Sakai 2010.05433v2, `arxiv-source.tex`, lines 875–925,
shows that C is a sincere torsion class of W=Filt(ker C). Let T_W denote
torsion closure in W and put

```text
Q_C = {C∩V : V is a proper wide subcategory of W},
B_C = {D maximal in Q_C : T_W(D)=C}.
```

Distinct intersections are counted once. Then the lower ICE covers of C
are the disjoint union of its lower covers in tors W and B_C. For finite
wide W, proper wide subcategories may be replaced by wide coatoms before
taking maximal intersections. No maximal-element existence is assumed in
the infinite case; only actual maximal intersections contribute.

Two points make this more than a restatement of the desired covers:

1. Every torsion cover U<T in W is an ICE cover. The brick-label theorem
   gives T∩U^⊥=Filt(B). For U<E⊆T with E ICE, remove the U-torsion part
   of some X∈E\U by cokernel closure. For the resulting nonzero
   Y∈Filt(B), composing a quotient Y→B with an inclusion B→Y produces
   an endomorphism with image B. Thus B and all Filt(B) are in E, and
   extension closure gives E=T.
2. For an ICE predecessor D of C, the torsion class T_W(D) is either D
   or C. In the second case wide(D) is proper in W and
   D=C∩wide(D), maximally among all such intersections. Conversely, an
   intermediate ICE E above a maximal intersection with torsion closure C
   either has wide hull W (then torsion closure forces E=C), or lies in
   a larger proper-wide intersection (contradicting maximality).

The left-wide subcategory L_C consists of X∈C such that ker(Y→X)∈C for
all Y∈C. Asai–Pfeifer 1905.01148v2, `arxiv-source.tex`, lines 1123–1138,
identifies its simples with lower torsion-cover labels; the cover labelled
B is C∩^⊥B. Hence the outgoing count is

```text
d⁺_ICE(C) = |sim L_C| + |B_C|,
```

as a cardinal sum. The source’s A₂ example has the two targets add S₁ and
add P₁ and illustrates why the second set and the torsion-closure test are
both necessary. The reported finite experiment was not supplied and is not
used in this proof. Q41’s Ext-projective-count classification remains open.

<a id="eno-042"></a>
<a id="eno-043"></a>
## Q42–43: Weyl-group parameters and exact counts

Attachment lines 2488–2640 pass, for ordinary Dynkin preprojective algebras
over algebraically closed fields, types A,D,E. More generally suppose
Λ is a τ-tilting finite Artin algebra with a chosen isomorphism
θ:tors Λ→(W,≤_R) for a finite Coxeter system (W,S).

For u∈W set J=Asc_R(u). Since u has no right descents in J, multiplication
by u identifies W_J with [u,u w₀(J)]. The upper endpoint is the join of u
and its upper covers. Enomoto–Sakai, lines 1308–1322 and 1333–1363,
identifies the corresponding wide hearts and their sincere torsion classes.
A torsion class in the heart is sincere iff its support includes every
simple, equivalently it is not below any proper Serre subcategory generated
by a subset of simples. In the parabolic weak order these Serre endpoints
are w₀(K), K⊆J, with lower interval W_K. Thus sincere torsion classes
correspond to full-support x∈W_J.

The bijection sends

```text
(u,x) ↦ θ⁻¹(ux) ∩ θ⁻¹(u)^⊥,
```

and is inverted by U=^⊥C, T=U∨Tors(C), u=θ(U), x=u⁻¹θ(T).
Indeed W=Filt(ker C) has the same torsion-free closure as C: its kernels
are subobjects of C-objects, and torsion-free classes are extension-closed.
Thus ^⊥W=^⊥C, supplying the correct lower endpoint.

Write a(J)=Σ_{K⊆J}(−1)^{|J|−|K|}|W_K|. Inclusion–exclusion counts
full-support parabolic elements, so

```text
# ICE Λ = Σ_{w∈W} a(Des_R(w)).
```

The equivalent double sum in the attachment follows because
|W|/|W_{S\K}| counts elements with descent set contained in K.
Left multiplication by w₀ swaps right ascents and descents. As a small
arithmetic sanity check the formula gives 2 for A₁ and 8 for A₂.
Mizuno 1304.0667v3, `arxiv-source.tex`, lines 1089–1096, supplies the
weak-order theorem; inversion and w₀ convert its left/opposite convention
to θ. The Enomoto 2201.00595v1 source, lines 1661–1665, states the right
weak-order version directly. This is a proved formula, not an extrapolated
finite census or a classification of generalized nonsimply-laced algebras.

<a id="eno-052"></a>
<a id="eno-053"></a>
## Q52–53: the actual Dynkin Grothendieck monoid

Attachment lines 3234–3372 pass. Let k be any field, Q Dynkin and E a full
additive extension- and summand-closed subcategory of rep_k Q with inherited
exact structure. Then dimension vectors identify M(E) with the additive
submonoid of N^{Q₀} generated by dimension vectors of its indecomposables.
In particular the monoid is cancellative; this is stronger than merely
computing K₀(E).

Here is the checked argument. Every indecomposable Dynkin representation is
rigid. For a nonrigid X, choose indecomposable summands U,V with a nonsplit
extension 0→U→Y→V→0, and replace U⊕V by Y. The object remains in E and
has unchanged dimension vector and monoid class. Applying Hom to the
sequence gives h(Y,Y)<h(U⊕V,U⊕V): the strict inequality comes from the
identity on V failing to lift. The two cross-Hom dimensions with every
remaining summand W can only decrease. Hence End dimension strictly drops
at each replacement and the process terminates at a rigid object.

Over an algebraically closed field, a rigid representation has an open
orbit in the irreducible affine space of representations of Q of its
specified dimension vector, by the Euler formula. There is at most one
such orbit. Over arbitrary k, scalar extension preserves Hom and Ext¹.
An isomorphism over the algebraic closure and its inverse descend to a
finite extension L/k of degree m; restriction of scalars gives R^m≅S^m,
and Krull–Schmidt gives R≅S. This includes inseparable extensions and
finite fields. Thus any two objects of E of equal dimension vector have
equal monoid class, without assuming cancellation.

The arbitrary-field Dynkin input is explicit in Fang–Fourier–Reineke,
*Cones from quantum groups to tropical flag varieties*,
[arXiv:1911.11828v2](https://arxiv.org/abs/1911.11828v2),
`arxiv-source.tex`, lines 415–441: indecomposables are indexed by positive
roots and the directed ordering has Ext¹(U_i,U_i)=0.

If β₁,…,β_t are the allowed positive roots, elimination from
(z_i−y^{β_i}) in Q[z,y] computes the kernel of z_i↦y^{β_i}; its binomials
give defining additive monoid relations. Equality of the binomial ideal
means equality in the presented monoid, not just in its group completion.
This is a finite algorithm given the root list. The source’s evaluation
and coevaluation tests obtain that list for Fac T and Sub U.

<a id="eno-054"></a>
<a id="eno-056"></a>
## Q54 and Q56: existing monoid theorems

Enomoto–Saito 2208.02928v2, `arxiv-source.tex`, lines 2692–2736, proves
that the smallest Serre subcategory of a skeletally small extriangulated
category corresponds to the group of units of its Grothendieck monoid,
and that exact-category monoids are reduced. Both source matches are
`proved/literature`. The unit group is the smallest face: a sum which is a
unit has unit summands, and every face contains both terms of u+(−u)=0.
For an inherited exact subcategory of Artin modules, the attachment’s
length homomorphism gives an additional immediate reducedness proof.
The broader localization question Q57 is not settled by identifying units.

## Canonical implications

These results supply the precise positive criteria and negative certificate
recorded in the new claim catalog. Existing Q28 ownership and evidence are
retained. No finite computation is used in place of the unrestricted proofs.
