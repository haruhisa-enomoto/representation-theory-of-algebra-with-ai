# Central differentials force bounded injective dimension

Date: 2026-11-18T10:07:43+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a finite complete hereditary pair over an Artin algebra A.
Suppose some G in C has a free resolution whose term in each degree is
A^(r_n), 0 < r_n < infinity, and whose matrices have entries in
Z(A) ∩ rad A. Then V has uniformly bounded ambient injective dimension.
The inclusion induces K_0(C) ≅ G_0(A) and resolving PIC holds for this pair.

One source of such G is a central local homomorphism from a commutative
Artin local ring R to A (the maximal ideal maps into rad A). Take a finite
R-module H of infinite projective dimension with A tensor_R H in C and
Tor^R_n(A,H)=0 for n>0. Tensoring its minimal free resolution with A
gives exactly the required resolution. In particular there is no Tor test
if A is R-free.

## The dimension argument

We adapt Mifune and Tanigawa's key lemma, including their descending
sequence of Ext quotients. Their theorem concerns commutative local rings.
Centrality of the matrices is the extra input making the following proof
work in left A-modules. See *Contravariantly finite resolving subcategories
over commutative local rings are trivial ones*,
[arXiv:2608.25626v2](https://arxiv.org/abs/2608.25626v2), source
cfin5.tex lines 266–325 (lemma labelled keylem).

Fix an ambient simple S and its special approximation 0 → Y → X → S → 0.
Write F(U) for Hom_A(P,U) using the specified free resolution of G.
The terms are U^(r_n); the differentials are A-linear by centrality.
F(S) has zero differential since the entries belong to the radical.
The maps of these complexes induced by Y → X → S are A-linear and form
a degreewise short exact sequence. Moreover F(Y) has zero positive
cohomology since G is in C and Y is in V.

Put Z_n=ker(d:F(Y)^n → F(Y)^(n+1)). The sequence

    0 → Z_n → Y^(r_n) → Z_(n+1) → 0

is exact for n ≥ 0. Its last map factors through X^(r_n): the differential
on F(X)^n lands in F(Y)^(n+1) by the zero differential on F(S), and
its image consists of cycles since the next differential squares to zero.

Take any B in V. For n ≥ 1, Ext^n_A(X,B) and Ext^(n+1)_A(X,B) vanish.
Applying Ext_A(-,B) to the sequence above and using the factorization in
these two degrees yields short exact sequences

    0 → Ext^n_A(Y,B)^(r_n) → Ext^n_A(Z_n,B)
      → Ext^(n+1)_A(Z_(n+1),B) → 0.

The middle terms form a chain of epimorphisms starting at a finite-length
module. Their lengths eventually stabilize, so the left terms vanish for
all large n. Every r_n is positive. The special approximation of S now
gives Ext^n_A(S,B)=0 for all sufficiently large n. There are finitely many
simples, so B has finite injective dimension (use composition series, or
a minimal injective resolution).

The right class has a finite extension generator up to summands, by the
dual finite-generation theorem for complete pairs. Its injective dimension
bounds those of all B in V. If d is this bound, dimension shifting gives
Ω^d(mod A) ⊆ C. Consequently every finite module has a finite C-resolution.
Explicitly, on G_0(A) take the alternating sum of the first d projectives
of a resolution with its d-th syzygy in C as final term. Adding contractible
projective summands preserves the sum, and the horseshoe construction gives
additivity since the final syzygy sequence lies in C. This gives an inverse
to K_0(C) → G_0(A); take the identity when d=0. Now apply claim 22.

## Azumaya algebras over Artin rings

For an Azumaya A over a commutative Artin local R, every contravariantly
finite resolving C is either proj A or mod A. This includes mixed
characteristic and nonsplit Azumaya algebras. We give the details to make
clear why induction from R applies.

By the Azumaya property, A is finite faithfully projective over R and
A tensor_R A^op ≅ End_R(A), acting naturally on A. Write b=rank_R A;
over local R the latter algebra is M_b(R). As an A-bimodule, A tensor_R A
with its outer actions is the regular left module over this enveloping
algebra (identify x tensor y with x tensor y^op). It is therefore isomorphic
to b copies of the natural column module A. Thus A tensor_R Res M belongs
to add M for every A-module M. Also M is a summand of A tensor_R Res M:
the multiplication A tensor_R A → A splits as a bimodule epimorphism
because A, the column module, is projective over the enveloping algebra.
In particular R-free restriction implies A-projectivity.

If C contains a nonprojective M, its restriction H is nonfree over R and
has infinite projective dimension. Indeed the last differential of a
positive-length finite minimal free resolution could not be injective:
a nonzero socle element kills every matrix entry. Since A is R-free and
A tensor_R H belongs to C, the central resolution theorem applies.

Finally A has only one simple class: the central simple residue algebra
A tensor_R (R/rad R) is the quotient by a nilpotent ideal and is simple
artinian. Over any Artin algebra with one simple, a finite module of finite
injective dimension is injective. To see this, dualize and Morita-reduce
to left modules over a local Artin ring. In a minimal free resolution
of positive finite length a last differential has entries in the radical
and cannot be injective: left coefficients in the right annihilating
socle (elements s with s rad=0) give a nonzero kernel vector. It follows
that V consists of injectives and C=mod A. If C has no nonprojective
object, it is proj A. For a product of Artin local bases, summand closure
splits C across all central factors, so the description and counting hold
blockwise. In the commutative case the same classification is already a
direct consequence of Mifune and Tanigawa's Corollary labelled mainthm,
since every finite module over an Artin local ring is maximal
Cohen–Macaulay.

## Boundary

A general projective resolution does not give the A-module complex used
above: multiplication by a noncentral entry on the target need not be
A-linear. Also, occurrence of an infinite-projective-dimension module in
C alone does not force induction from a central base. Over a self-injective
representation-infinite algebra over a field, for example, the field itself
has no module of infinite projective dimension from which to induce.
