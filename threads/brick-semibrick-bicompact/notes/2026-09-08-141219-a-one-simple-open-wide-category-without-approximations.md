# A one-simple open wide category without approximations

Date: 2026-09-08T14:12:19+09:00
Agent: codex
Status: proved/agent, using the identified literature theorem below

## Statement

Over C there is a 21-dimensional algebra A with acyclic quiver and
radical cube zero and a brick B such that W=Filt_A(B) has open membership
loci in every fixed-dimension representation variety. Nevertheless W
has neither a finite generator nor a finite cogenerator, and is neither
covariantly nor contravariantly finite in mod A. Its only brick is B,
and dim Ext^1_A(B,B)=3.

This refutes the auxiliary criterion left open in the
[doubled-dimension note](2026-09-08-135845-open-wide-loci-and-the-first-doubled-dimension-obstruction.md):
finitely many simple objects together with open membership in every
dimension do not force functorial finiteness. The compact class T(B)
is not cocompact, so this is not an Asai counterexample.

## Literature input and parameters

Choose k=C and parameters a,b,c for a three-dimensional Sklyanin algebra

    S=k<x,y,z>/(a yz+b zy+c x^2,
                a zx+b xz+c y^2,
                a xy+b yx+c z^2)

whose elliptic automorphism sigma has infinite order. Require
abc!=0 and (3abc)^3!=(a^3+b^3+c^3)^3 and the nondegeneracy condition
in the source definition. Such parameters exist: the infinite-order
case is the generic case identified in the source introduction. No
finite-order computation or choice at a degeneration is being used.

The load-bearing input is Chelsea Walton, *Representation theory of
three-dimensional Sklyanin algebras*, Nuclear Physics B 860 (2012),
167--185, DOI 10.1016/j.nuclphysb.2012.02.015,
[arXiv:1107.2953v2](https://arxiv.org/abs/1107.2953v2). The versioned
source is
`references/items/arxiv/1107.2953v2/source/RepThySkly_NucPhys_revised_arXiv.tex`.
Exact locators are:

- lines 183--195: field assumptions, presentation and nondegeneracy;
- lines 202--212: the infinite-order theorem and genericity statement;
- lines 425--437: the elliptic data and Hilbert series;
- lines 476--486: the infinite-order lemma and its proof.

The theorem says that the only finite-dimensional simple left S-module
is k=S/S_+. Also H_S(t)=(1-t)^(-3), so S_n is nonzero for every n.
Walton's author page lists a computational correction in Section 5;
none of the finite-order calculations in that section is used here.
The separate correction to the paper on degenerate Sklyanin algebras
is also unrelated to the present nondegenerate infinite-order input.

Write J=S_+. Every finite-dimensional S-module has a composition
series, all of whose factors are k, and hence is killed by a power
of J. Conversely every module killed by J^n has such a filtration.
The modules S/J^n are finite-dimensional and have J-nilpotence index
exactly n: S is generated in degree one, J^n=S_{>=n}, and S_(n-1)!=0.

## A finite-dimensional encoding

Use left representations and composition-of-maps products. Take arrows

    e_1,x_1,y_1,z_1:1 -> 2,
    e_2,x_2,y_2,z_2:2 -> 3

with relations

    x_2 e_1=e_2 x_1,   y_2 e_1=e_2 y_1,   z_2 e_1=e_2 z_1,
    a y_2 z_1+b z_2 y_1+c x_2 x_1=0,
    a z_2 x_1+b x_2 z_1+c y_2 y_1=0,
    a x_2 y_1+b y_2 x_1+c z_2 z_1=0.                   (1)

The six relations are linearly independent among the sixteen
length-two paths. The first three have disjoint supports involving an
e-arrow; the last three have disjoint supports containing no e-arrow.
There are no paths of length three. Thus dim A=3+8+(16-6)=21 and
rad(A)^3=0.

Let L be the full subcategory on which e_1,e_2 are invertible. This
condition is preserved by extensions and by kernels and cokernels of
morphisms between its objects, so L is wide. After identifying all
three spaces through the e-arrows, (1) identifies each pair of x-,
y-, and z-arrows and imposes precisely the three relations of S.
It gives an exact equivalence

    L equivalent to mod_fd S.                              (2)

Define B by dimension vector (1,1,1), e_1=e_2=1 and every other
arrow zero. It corresponds to k in (2). The literature theorem and
the composition-series argument give

    L=Filt_A(B)=W.

In dimension vector (n,n,n), the W-locus is exactly
det(e_1)det(e_2)!=0; in all other dimension vectors it is empty.
These are open loci, including after passage to reduced varieties.
There is no extra nilpotence condition cutting out a non-open subset
inside this chart: every finite-dimensional representation of S is
already J-nilpotent.

The sole simple of W is B. Moreover a W-object M of length greater
than one has a nonzero endomorphism M -> B -> M, obtained from a
simple quotient and a simple subobject. Its image has length one,
so it is not invertible. Thus M is not a brick. Fullness of W gives
the same conclusion for End_A(M), and End_A(B)=k.

The exact equivalence identifies Ext^1_A(B,B) with Ext^1_S(k,k):
every extension in mod A lies in L, and L is full. Since S has three
degree-one generators and no linear relations, J/J^2 has dimension
three and Ext^1_S(k,k) is its dual. In particular B has an open orbit
and a three-dimensional self-extension space. Openness does not
remove the nonreduced deformation directions.

## Failure of both approximation properties

Any fixed P in W is killed by J^l for some l, under (2). Every
finite direct sum of copies of P, every subobject of such a sum,
and every quotient of such a sum is also killed by J^l. The object
corresponding to S/J^(l+1) is not. Therefore no P is a finite
generator or a finite cogenerator for W.

For completeness this directly rules out the two approximation
properties in mod A, without needing a correspondence theorem.
If A -> P were a left W-approximation of the left regular A-module,
each component of an epimorphism A^m -> X, X in W, would factor
through it. The resulting P^m -> X would be epic. Since W is wide,
it is an epimorphism in W as well. Hence P would be a generator,
a contradiction. Thus W is not covariantly finite.

Dually, a right W-approximation P -> D(A_A) would factor every
component of an embedding X -> D(A_A)^m, X in W, giving an
embedding X -> P^m. It would make P a cogenerator, again a
contradiction. Thus W is not contravariantly finite.

## Why the direct torsion candidate fails

Quotient A by vertex 3. This leaves the four-arrow Kronecker algebra
K, with the image B' of B given by dimension (1,1) and arrow vector
(1,0,0,0). Its orbit is a punctured line in rep_K(1,1)=A^4, so it
is not open. If T_A(B) were cocompact, Claim 83 would make the
restricted class T_K(B') bicompact. Its canonical lower semibrick
is {B'}, and Claim 100 would force the orbit of B' to be open.
This contradiction proves that T_A(B) is not cocompact.

The same quotient contains the infinite semibrick with arrow vectors
(1,t,0,0), t in k: its objects are bricks and a morphism between
different parameters is zero. Inflation preserves these properties.
Thus A is not a counterexample to Enomoto, either. Its W already
violates the all-wide-ff hypothesis.

## Canonical implications

Open membership in every dimension, even together with a unique
simple and a unique brick, does not supply a finite wide model.
In particular no deformation argument based solely on these two
conditions can fill the remaining approximation step for Asai or
Angeleri Hügel--Sentieri. Additional information from the ambient
canonical torsion pair is necessary. All four campaign targets
remain unresolved. This is a proof construction, with no algebra
computation or data output.
