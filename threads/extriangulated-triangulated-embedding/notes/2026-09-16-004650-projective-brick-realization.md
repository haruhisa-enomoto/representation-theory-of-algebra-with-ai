# Realization of all split two-object projective-brick cases

Date: 2026-09-16T00:46:50+09:00
Agent: Codex

## Outcome

Let k be any field and C a connected, Hom-finite, idempotent-complete
k-linear Frobenius extriangulated category with exactly two
indecomposables X,Q, with projective-injectives add Q. Assume

    End(Q)=k,        End(X)/rad End(X)=k.

Then C, with its specified extriangulated structure, is algebraic.
In the nonsemisimple stable case it is equivalent as a k-linear
extriangulated category to the cusp family C_r constructed in
[the preceding note](2026-09-16-003728-cusp-covers-and-arbitrary-multiplicity.md),
for a unique integer r≥1. In particular it has
dim End(X)=4r² and projective generator middle Q^(2r).

This is `proved/agent`, not owner-checked. The proof normalizes
the actual two extension realizations, not just the additive category.
It works without division by two and includes characteristic two.
No classification of nonsplit residue fields or of arbitrary
nontrivial End(Q) is asserted. The unrestricted question remains open.

For arbitrary split local End(Q), quotienting by its radical-generated
categorical ideal is algebraic, and that ideal is nilpotent. In the
stable-dual-number case this quotient is C_r and forces the original
projective multiplicity m to equal twice the original almost-split
projective multiplicity r. This does not lift algebraicity back across
the ideal.

## 1. Established reduction and the composition tensor

Put R=End(X), I=[Q](X,X), U=C(Q,X), V=C(X,Q). The
[residual reduction](2026-09-16-001933-residual-stable-dual-numbers.md)
gives R/I=k or k[ε]/(ε²). In the first case the universal
self-extension cover already realizes C, including direct summands.
We henceforth assume

    A=R/I=k[ε]/(ε²).

The projective-brick subcase of the same reduction proves

    VU=0,       IU=VI=I²=0,
    U≅A^r as a left module,       V≅A^r as a right module,
    dim R=4r²,

and gives a minimal generator conflation X→Q^(2r)→X and an
almost-split conflation X→X⊕Q^r→X. The two types and split
conflations generate all realizations by matrix normal form over A.

Choose a lift z∈rad R of ε. On W=U⊗_k V let L be left
multiplication by z on U and let T be right multiplication by
z on V. Then L²=T²=0 and LT=TL. Composition gives a
surjective A-bimodule map

    μ:W→I,        u⊗v↦uv.

Its kernel K has dimension two, since dim W=4r² and
dim I=4r²−2. Write the components of a minimal generator
conflation as p_j:Q→X and i_j:X→Q, 1≤j≤2r. Both lists
are k-bases. Thus

    ξ=Σ_j p_j⊗i_j∈K                                            (1)

is nondegenerate as a tensor: it induces an isomorphism V*→U.
In particular Lξ and Tξ are nonzero, each of tensor rank r.

Since L is nilpotent, ξ,Lξ are independent and span K.
Writing Tξ=αξ+λLξ, commutation gives TLξ=αLξ. Nilpotence
of T forces α=0; nonvanishing of Tξ forces λ≠0. Therefore

    Tξ=λLξ,        λ∈k×.                                      (2)

This verifies the freeness of K on both sides instead of assuming
it from the dimensions.

## 2. Normal form for the two-dimensional kernel

Choose A-bases a_1,…,a_r of U and b_1,…,b_r of V. Expand
ξ in the four tensor blocks with bases

    a_i⊗b_j,     za_i⊗b_j,     a_i⊗b_jz,     za_i⊗b_jz.

Equation (2) makes the first coefficient matrix zero and makes
the second a nonzero scalar multiple of the third. Nondegeneracy
of ξ forces the third matrix invertible. Changes of A-bases
put it into identity form. Replacing the b_j by b_j plus linear
combinations of the b_lz then removes the fourth matrix, since
the coefficient of the second block is nonzero.

After also multiplying ξ by a nonzero scalar, it has the form

    ξ=LΘ+cTΘ,       Θ=Σ_i a_i⊗b_i,       c∈k×,
    K=span{LΘ+cTΘ, LTΘ}.                                      (3)

Multiplying ξ by a scalar is harmless: it is implemented by
an endpoint automorphism of the generator conflation, and we
are free to rename its nonzero A-module generator δ.

Let E=Mat_r(k), with a matrix B representing
Θ_B=Σ B_ij a_i⊗b_j. Via μ, the quotient W/K identifies I
as an A-bimodule with the vector-space blocks

    E,
    (LE⊕TE)/k(LΘ+cTΘ),
    LT(E/kΘ).                                                  (4)

These are tensor-degree blocks, not a grading assumed on R.
They nevertheless give exact coefficient comparisons because K
has the two homogeneous generators in (3).

## 3. The almost-split relation forces the cusp sign

The degree-zero component of z²∈I is a nonzero invertible
matrix in E. To see this, write an almost-split pair as

    X --[h',v]^T--> X⊕Q^r --[h,q]--> X.

The loops h,h' are nonzero scalar multiples of z modulo I:
their stable images are the nonzero radical maps of the
one-object dual-number almost-split triangle. The q_i form an
A-basis of U, and the v_i an A-basis of V. Indeed their
images modulo zU and Vz respectively are bases by minimality
of the sink and source; U,V are free of rank r over A.

The relation hh'+Σq_i v_i=0 shows that a nonzero scalar
multiple of the degree-zero component of z² equals the
negative of an invertible matrix. Terms involving h−αz
or h'−βz lie in LI+TI and have positive tensor degree.
This proves the assertion.

Now associativity gives (L−T)z²=0. If B is the degree-zero
component of z², the degree-one part of this equation says

    LB−TB∈k(LΘ+cTΘ).

Comparing its two blocks gives B=aΘ and −B=acΘ. Since
B≠0, we have a≠0 and

    c=-1,       B=aΘ.                                         (5)

Thus the sign is forced intrinsically. It is not an identity-
suspension hypothesis or a restriction on the characteristic.

Write the remaining terms of z² using (4) and (5):

    z²=aΘ+LF+TG+LTH.

Here and below the tensor expressions denote their images in I.
The degree-two part of (L−T)z²=0 gives G−F∈kΘ. Hence

    z²=aΘ+(L+T)F+bTΘ+LTH                                    (6)

for some scalar b. Replace z by z−F−LH, where F,LH are
viewed as elements of I. Since I²=IU=VI=0, this does not
change L,T or any of the cross bases za_i,b_jz. Its square,
using (6), is aΘ+bTΘ.

Finally replace every b_i by b_i(a+bz). The element a+bz
is a unit: z²∈I and I²=0 imply z⁴=0. The new cross
bases satisfy

    Σ_i a_i b_i=z².                                           (7)

These changes preserve the actual generator conflation. To make
this explicit, order its p-components as a_i,za_i, by a middle
automorphism. After (3) and (5), its i-components are -b_i z,b_i.
Replacing z by an element differing in I changes neither list.
The last replacement of b_i is obtained by postcomposing the
entire inflation with the unit a+bz, and transporting the
extension along the corresponding endpoint automorphism.
Thus, renaming that A-module generator δ, we have an actual
conflation in C, not merely a weak-kernel pair,

    X --[-bz,b]^T--> P² --[a,za]--> X --δ⇢,       P=Q^r,        (8)

where a is the row (a_i) and b the column (b_i). The complete
relations needed below are

    ab=z²,       ba=bza=0,       z²a=bz²=0,       z⁴=0.         (9)

Here ba and bza are matrices with entries in VU=0. No
division by two has occurred in these normalizations.

## 4. Matching the socle extension, including its label

Set η=z_*δ. We claim that its specified realization is

    X --f=[z,-b]^T--> X⊕P --g=[z,a]--> X.                     (10)

First g is a minimal right almost-split morphism. At Q its
image is U=zU+span{a_i}; at X it is rad R=zR+Σa_iV.
The latter equality follows from the four tensor blocks of I.
Thus every nonretraction to X factors through g. Minimality
follows by reducing an endomorphism s of X⊕P with gs=g
modulo the categorical radical: comparison on the stable loop
forces its X scalar to be one, and comparison on U/zU
forces its P matrix to be the identity. Such an s is invertible.

The class η is almost split by the residual reduction. Uniqueness
of minimal sink morphisms lets us write its realization as

    X --f_η--> X⊕P --g--> X,

with exactly the g just chosen, by a middle isomorphism only.
Relation (9) gives gf=0. Hom exactness for η therefore
factors f=f_η u for some u∈R. This u is a unit: if u
were radical, its stable image would be a multiple of ε,
so the composite of the stable image of f_η with u would
be zero. The stable image of f has nonzero component ε.

It remains to show that transporting by u does not rescale η.
The definition η=z_*δ and the realization axiom supply a
genuine morphism of extensions with first component z, last
component 1_X, and some middle map B:P²→X⊕P. Write
B in blocks. Since every map P→X has a unique expression
aC+zaD for constant matrices C,D∈Mat_r(k), the equation

    gB=[a,za]

forces B to have the form

    B = [ zaC    a+zaD ]
        [  1        0  ].

The second component of B[-bz,b]^T is -bz. On the other
hand B[-bz,b]^T=f_η z=f u⁻¹ z, whose second component is
-b u⁻¹ z. If λ is the residue of u⁻¹ in k, this is
-λbz, since VI=0 and bz²=0. The nonzero vector bz thus
forces λ=1. The unit u acts trivially on the socle extension
η, because rad R annihilates η. Transporting the first
endpoint by u consequently preserves its extension class,
and proves (10) with the label η=z_*δ.

This argument is why checking only gf=0 would have been
insufficient. A commuting diagram of maps was not presumed
to be a morphism of extensions; the required diagram was
obtained from the already specified equality η=z_*δ.

The right action on δ is also determined. With

    T₀ = [0  0]
         [1  0]       on P²,

we have [a,za]T₀=z[a,za] and
T₀[-bz,b]^T=[-bz,b]^T(-z). Applying (ET3)^op to the
middle and last maps gives a first component u' with
u'_*δ=z^*δ. The displayed equality shows that i(u'+z)=0.
The kernel of R→C(X,P²) induced by i is I, since its
components are a basis of the faithful A-module V. Hence

    z^*δ=(-z)_*δ.                                              (11)

All extension actions therefore agree with the cusp actions.

## 5. The cusp functor and free extension at the projective

Use the exact cusp category B on H=k[[t²,t³]] and
M=k[[t]] from the preceding note. Define an additive functor
F₀ from B to the finite additive subcategory C₀ on X,P by

    M↦X,       H↦P,
    End(M): f(t)↦f(z),
    End(H): h(t)↦h(0)1_P,
    Hom(H,M): f(t)↦f(z)a,
    Hom(M,H): t²f(t)↦b f(z).                                  (12)

Evaluation is well-defined since z⁴=0. The Hom formulas for
the cusp and (9) verify every composition. For instance the
composition through H becomes f(z)abg(z)=f(z)z²g(z),
and the reverse composition vanishes as does its augmentation
in H. Coefficients of degree at least two act by zero on
the cross Hom spaces.

The two cusp sequences go exactly to (8) and (10). Equations
(11)–(12) identify the extension bifunctors on these objects,
including both actions. Matrix normal form over A identifies
every realization. In particular C₀ is extension-closed, since
its middle terms are built from X,P by (8), (10), and splits.

Adjoin symbols Z to H which will map to all matrix units of
End(P)=Mat_r(k), and put K_H=H⟨Z⟩, N=M⊗_H K_H. These
are the free-extension algebra and module in the cusp family.
The functor F₀ extends to an additive functor on the full
exact category B_Z of finite sums of N,K_H, by evaluating
the new symbols as those matrix units.

Here is a check of that extension, including the nonprojective
endomorphisms. Let D=Hom_H(M,H)=t²M. In addition to the
three Hom descriptions

    End(K_H)=K_H,
    Hom(K_H,N)=M⊗_H K_H,
    Hom(N,K_H)=K_H⊗_H D,

the free-product decomposition and finite presentation of M give

    End(N)=End_H(M)
      ⊕ ⨁_{n≥1} M⊗_k Z⊗_k H⊗_k ⋯ ⊗_k Z⊗_k D.              (13)

There are n symbol factors in each positive summand. To obtain
(13), compute Hom_H(M,N_H); its degree-zero term is End_H(M),
and every positive-word term of N_H ends in a free H factor.
Hom from the finitely presented M commutes with these direct
sums, and Hom_H(M,W⊗_k H)=W⊗_k D for any k-vector space W.

Evaluate a positive word by composing its named maps under F₀
and the matrix units. Products concatenate words, with each
adjacent D,M pair evaluated by its original composition into H;
zero-symbol products use the original compositions in B. Since
F₀ respects those compositions and the chosen K_H map extends
its H map, evaluation respects all products and balanced tensor
relations. This proves the additive extension F, rather than
assuming a universal property for an arbitrary module category.

The functor F is full. It is onto End(P) by the chosen
symbols. The maps a,za and matrix actions span C(P,X),
while b,bz and matrix actions span C(X,P). Finally
R=k·1+kz+I, and I consists of compositions through P, so
it is onto End(X) as well. Its natural map on E is an
isomorphism: positive-word endomorphisms factor through the
projective-injective and act by zero, while the old cusp
actions agree by (11). The generator and socle sequences
are (8) and (10), so F preserves the entire realization.

## 6. The quotient is an equivalence, not only a cover

Let J be the kernel of K_H→End(P)=Mat_r(k), and let b
be the categorical ideal generated by J on the projective-
injective K_H. Then F factors through B_Z/b. The preceding
cusp-family proof computes its four Hom dimensions on N,K_H:

    4r²,       2r²,       2r²,       r²,

for the N,N, K_H,N, N,K_H, and K_H,K_H positions.
The same dimensions hold for X,P in C: dim R=4r²,
dim U=dim V=2r, and P=Q^r. The induced functor is full,
so equality of these finite dimensions makes it fully
faithful. It is essentially onto C₀ by construction. We
therefore have an equivalence with the specified structure,

    B_Z/b ≅ C₀.                                                (14)

After taking direct summands, the left side is the algebraic
category C_r of the cusp construction, while the right side
is all of C. This proves the claimed extriangulated equivalence
C≅C_r. The integer r is unique, for example from dim R=4r².

In the stable-field alternative, use the earlier scalar cover;
that alternative does not assert projective multiplicity one.
Combining the two alternatives proves algebraicity for every
category in the outcome's scope.

## 7. The general split-local projective corner has an algebraic quotient

Retain all hypotheses except End(Q)=k, replacing it by
S=End(Q) with S/rad S=k. Let J=rad S, and let a be the
categorical ideal of C generated by J on Q. Its four components
and the components of every positive power are

    a^n(Q,Q)=J^n,           a^n(Q,X)=U J^n,
    a^n(X,Q)=J^n V,         a^n(X,X)=U J^n V,       n≥1.        (15)

The first-power formulas are the definition of a generated
ideal. Multiplication through Q gives the displayed terms for
the next power, and multiplication through X adds only factors
VU⊆S between the J factors, hence no larger subspace. This
proves (15) inductively. In particular J^N=0 implies a^N=0.

The general injective-to-projective quotient theorem, which does
not require algebraicity of C, makes C'=C/a Frobenius
extriangulated with unchanged E and images of realizations.
The checked source is Fang–Gorsky–Palu–Plamondon–Pressland,
arXiv:2308.05524v2, local `source/v2.tex` lines 636–664,
theorem `t:extriangulatedQuotient`. Its scope was rechecked for
this use; Chen's algebraic closure theorem alone would not
justify starting with arbitrary C.

The quotient remains Hom-finite and idempotent-complete:
idempotents lift through the nilpotent ideal, and their lifts
split in C. The local diagonal endomorphism rings remain local
and nonzero, and the two indecomposables remain distinct.
For example an isomorphism modulo a would lift to one since
a is contained in the categorical radical. The cross Hom
spaces U/UJ and V/JV are nonzero by Nakayama's lemma,
so C' remains connected. It has End_{C'}(Q)=k and split
residue at X. Thus the theorem proved above makes C' algebraic.

Since a⊆[Q], the stable triangulated category is unchanged.
In the stable-dual-number case, C' is consequently C_s for
some s≥1. The images in C' of the original generator and
socle conflations still realize their respective nonzero classes.
Their middle terms are Q^m and X⊕Q^r. The classification
of C_s gives middle terms Q^(2s) and X⊕Q^s for those
same two extension types. Uniqueness of realizations and
Krull–Schmidt therefore give

    m=2s,        r=s,        m=2r,
    R/(UJV)≅End_{C_r}(X),        dim R≥4r²=m².                 (16)

Thus this quotient is precisely C_r for the original r.
It is an algebraic nilpotent quotient, not a realization of C.
The unresolved lift must retain all four layers in (15).

## Audit and canonical implications

The load-bearing new steps are the nondegenerate tensor in
the two-dimensional composition kernel, the degree comparison
forcing (5), the endpoint-compatible changes giving (8), and
the extension-label calculation for (10). These were checked
symbolically, including the sign and characteristic-two case.
The word decomposition (13) and the equality of all four Hom
dimensions verify the full functor and its exact quotient scope.
No computational census or unchecked algebra presentation is used.

The literature ingredients are unchanged: almost-split existence
and the Frobenius stable category have the checked locators in
the residual note; Chen's algebraicity theorem for selected
injective-to-projective ideals and the direct-summand argument
are checked in the cusp-cover and universal-cover notes. The
new comparison is an agent proof, not a sourced classification.

Strengthen the cusp-family catalog entry by its exhaustive
realization and classification conclusion for End(Q)=k and
split residue at X. Its existence for every r remains part
of the statement. A residual split two-object counterexample
must now also have rad End(Q)≠0. Nontrivial projective radical
compositions, rather than large multiplicity alone, are the
next finite-type issue; their quotient is the classified cusp
model and their ideal layers are (15). The unrestricted question is still
open. No data files were produced.
