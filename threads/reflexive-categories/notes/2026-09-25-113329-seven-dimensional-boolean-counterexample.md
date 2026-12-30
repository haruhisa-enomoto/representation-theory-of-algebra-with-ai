# A seven-dimensional algebra with an infinite Boolean representative lattice

Date: 2026-09-25T11:33:29+09:00
Agent: /root (Codex)
Status: proved/agent; the unrestricted lattice–finiteness conjecture is refuted

## Result and conventions

Modules are finite-dimensional right modules. Reflexivity uses the regular
dual Hom_A(−,A) and the canonical evaluation. The poset P(ref A) retains
compatible embeddings of full replete additive summand-closed representatives,
including infinite ones. These are the conventions of the
[campaign contract](../CAMPAIGN.md).

Let k be any field of characteristic two. Put

    S=k[x]/(x²),        B=k[x,y]/(x²,y²),        M=B/(x),
    A = [ B  0 ]
        [ M  k ].

Thus dim_k A=7. Equivalently, A has vertices 1,2, loops x,y at 1, an
arrow a:2→1, and relations

    x²=y²=0,       xy=yx,       ax=0.

Paths are multiplied in traversal order. Write
P=(B,0) and Q=(M,k,id) for the two indecomposable right projectives.

For a finite-dimensional k[t]-module V, with t acting by T, define
L(V) to have zero component at vertex 2 and underlying S-module S⊗_k V
at vertex 1, with

    y(1⊗v)=x⊗T(v).

The displayed action uses the commutative B-action; it defines right
modules as well. Let I be the set of pairs (p,n), where p∈k[t] is monic
irreducible and n≥1.

**Theorem.**

1. The indecomposables of E=ref A are exactly

       P, Q, L(k[t]/(p^n))  for (p,n)∈I.

   In particular E has infinitely many indecomposables, already
   L(k[t]/(t^n)), of dimensions 2n.
2. E=Gproj A. Its inherited exact structure is Frobenius with
   projective-injectives add(P⊕Q).
3. Every representative contains P and Q, and every full replete
   additive summand-closed subcategory containing them is a representative.
   Consequently

       P(E) ≅ 2^I.

   Arbitrary meets and joins are intersections and additive unions.
   The least element is proj A and the greatest is E.
4. E has no weak kernel for the morphism (x,y):P²→P. In particular
   this counterexample is not two-sided coherent and is not dualizing.

Over k=F₂ the set I is countably infinite, so this is a seven-dimensional
algebra with P(ref A)≅2^N and infinite reflexive type. This refutes the
campaign's quantified conjecture. No claim of publication priority or
owner verification is made.

The proof below is symbolic. The separately recorded QPA calculation
checks the presentation and a specified finite set of module formulas;
it is not the proof of the infinite classification or of the lattice.

## 1. Reflexivity for a triangular algebra

We first prove a general lemma. In this section B is any finite-dimensional
Frobenius k-algebra and M is any finite-dimensional right B-module. Let
A be the triangular algebra above. Write Hom̲_B for maps modulo those
factoring through projectives.

**Lemma.** The reflexive A-modules are precisely the modules

    Q^r ⊕ (C,0),       r≥0,       Hom̲_B(C,M)=0.

Here C is a finite-dimensional B-module. This includes arbitrary finite
sums and summands.

### Necessity

A right A-module is a triple N=(X,V,φ), where X∈mod B, V is a
finite-dimensional k-vector space, and φ:V⊗_k M→X is B-linear.
If N is torsionless, φ is injective. Indeed, embed N into a finite
sum of P and Q. The map on vertex 2 is injective, its tensor with M
is injective, and the structural map of that sum is injective.
Commutativity of the module-map square then makes φ injective.

Set C=coker φ. There is a short exact sequence of B-modules

    0 → V⊗M → X → C → 0,                       (1)

with extension class ξ. Let C*=Hom_B(C,B). The two components of the
left A-module N*=Hom_A(N,A) are

    C* = Hom_A(N,P),
    W = {(g,h)∈Hom_B(X,M)⊕D_k V : gφ=h⊗id_M}.

Its structural map ψ:M⊗_B C*→W sends m⊗f to (m f π,0), where
π:X→C is the quotient. Its image is precisely the maps C→M
factoring through projective B-modules, embedded in W with h=0.
The projection (g,h)↦h gives an exact sequence

    0 → Hom̲_B(C,M) → coker ψ → ker ∂ → 0,       (2)
    ∂:D_k V→Ext¹_B(C,M),       h↦h_*ξ.

This follows by applying Hom_B(−,M) to (1): h lies in the image
exactly when the pushout of (1) along h⊗id_M splits.

The vertex-2 component of N** is D_k(coker ψ). At that vertex,
evaluation is the map

    V → D_k(coker ψ),       v↦[(g,h)↦h(v)].       (3)

If N is reflexive, (3) is an isomorphism. Its image annihilates the
leftmost space in (2), so surjectivity forces Hom̲_B(C,M)=0.
Then (3) is dual to the inclusion ker ∂⊆D_k V. Its invertibility
forces ∂=0. Each coordinate pushout of ξ is therefore zero; since V
is finite-dimensional, ξ=0 in Ext¹_B(C,V⊗M). Thus (1) splits and
N≅Q^dim V⊕(C,0).

### Sufficiency

Q is projective and hence reflexive. Suppose Hom̲_B(C,M)=0.
For N=(C,0), its dual has components C* and H=Hom_B(C,M), with
surjective structural map

    ψ:M⊗_B C*→H,       m⊗f↦m f.

The vertex-2 component of N** is zero. Its vertex-1 component
consists of pairs

    a:C*→B  left B-linear,       b:H→M  k-linear,
    b(m f)=m a(f).

Every finite-dimensional B-module is B-reflexive, since B is
Frobenius. Hence a is evaluation at a unique c∈C. Surjectivity of ψ
then forces b to be evaluation at the same c, and that evaluation
does satisfy the compatibility relation. Thus the canonical map
N→N** is an isomorphism at both vertices. This proves the lemma.

The argument identifies canonical evaluation, rather than merely an
abstract isomorphism with a double dual.

## 2. The perpendicular condition is freeness over S

Return to B=k[x,y]/(x²,y²), S=k[x]/(x²), and M=B/(x).
B is symmetric: the coefficient of xy is a Frobenius functional.
The coefficient of y makes B a Frobenius extension of S. In particular
the quotient B→M corresponds, under coinduction, to S→k.
For every C∈mod B this identifies

    Hom_B(C,B) → Hom_B(C,M)

with

    Hom_S(C,S) → Hom_S(C,k).                     (4)

All maps C→M factoring through B-projectives are in the image of
the first map: every map from B^r to M lifts through B→M.
Consequently Hom̲_B(C,M) is the cokernel in (4).

Every finite S-module is S^r⊕k^s. On a free summand the map in (4)
is onto; on a k-summand its image is zero, since maps k→S land in
(x). Its cokernel has dimension s. Therefore

    Hom̲_B(C,M)=0  ⇔  C is free over S.           (5)

Combining the lemma and (5), E consists precisely of Q-summands
and old-vertex B-modules free over S.

## 3. Classify the S-free B-modules

Such a module is a finite free S-module C equipped with an S-linear
operator Y satisfying Y²=0. If its reduction modulo x is nonzero,
choose c for which c and Yc have independent reductions. They form
part of an S-basis. The B-linear map B→C taking 1 to c is therefore
injective. Since B is self-injective, it splits.

Remove this B-summand and repeat. The process terminates and leaves
a free S-module on which Y reduces to zero. On that remainder

    Y=xT

for a k-linear operator T, with no further condition on T because
x²=0. It is exactly L(V), for the k[t]-module V defined by T.

An S-linear map L(V)→L(W) has a unique expression F₀+xF₁ in
chosen k-bases, and it is B-linear precisely when

    T_W F₀=F₀ T_V.                               (6)

Thus reduction modulo x gives a split surjection

    Hom_B(L(V),L(W)) → Hom_{k[t]}(V,W).

Its kernel consists of the xF₁ and has square zero under
composition. In particular it reflects isomorphisms, and its
endomorphism version shows that L preserves indecomposability:
an endomorphism ring here is local exactly when its quotient is local.
It also respects decompositions; idempotents lift modulo the
nilpotent kernel. The finite-dimensional indecomposable k[t]-modules
are exactly k[t]/(p^n), by the elementary divisor theorem.

No nonzero L(V) has a B-projective summand, because xy annihilates
it whereas xy does not annihilate B. Q has nonzero vertex-2 component.
This proves the complete, nonredundant indecomposable list in the theorem.

## 4. Frobenius structure and stable morphisms

### Totally reflexive periodic modules

For L(V), with dim_k V=d, the matrix yI+xT gives a periodic complex
of old-vertex projectives

    ⋯ → P^d → P^d → P^d → ⋯ .                   (7)

In characteristic two its square is zero. Its image equals its
kernel, and its cokernel is L(V). Explicitly it gives

    0 → L(V) → P^d → L(V) → 0,                  (8)

where the inclusion sends v to yv+xT(v) and xv to xyv.
These formulas also prove injectivity and exactness over S.

Applying Hom_A(−,P) to (7) remains exact, because B is self-injective.
Applying Hom_A(−,Q) gives the repeated operator y on M^d, which is
exact since M=k[y]/(y²). Thus (7) is totally acyclic over A.
All L(V) are Gorenstein-projective, and the classified reflexive
modules are precisely Gproj A.

For completeness, the inherited exact structure is Frobenius directly:
extensions between old-vertex S-free modules remain S-free; extensions
involving Q split since Q is projective and Ext¹_A(L(V),Q)=0 by
(7). The modules P and Q are injective relative to this category.
Sequences (8), together with split sequences for P and Q, provide
enough projectives and injectives. They also show that no other
indecomposable is projective or injective in this exact structure.

### Stable Hom formula

Maps through Q between two old-vertex modules are zero, since
Hom_A(Q,(C,0))=0. Maps L(V)→L(W) factoring through P are exactly

    x(T_W H+H T_V),       H∈Hom_k(V,W).           (9)

Indeed a map L(V)→B has the form y h+x h T_V with an arbitrary
S-linear row h; composing with B→L(W) gives the displayed form.
Terms in xh contribute xy and then vanish in L(W). Conversely
rank-one H are realized this way, and sums realize every H.

In characteristic two, the linear map in (9) is the usual commutator
map. The free k[t]-resolution

    0 → k[t]⊗_k V → k[t]⊗_k V → V → 0,
    differential t⊗1−1⊗T_V,

therefore identifies the stable Hom space naturally as

    Hom̲_A(L(V),L(W))
       ≅ Hom_{k[t]}(V,W) ⊕ Ext¹_{k[t]}(V,W).     (10)

Composition is

    (g,η)(f,ξ)=(gf, g_*ξ+f^*η);

the product of two Ext components is zero. This follows equally
by multiplying F₀+xF₁. In particular an ordinary k[t]-map acts on
the second summand by the usual maps on Ext. This compatibility,
not only the dimension of (10), is needed next.

## 5. Every stable additive subcategory has both approximations

Let R=k[t]. Consider the additive category with objects the
finite-dimensional R-modules and Hom spaces Hom_R⊕Ext¹_R, with
the composition above. We prove that every full additive
summand-closed subcategory X is functorially finite.

Fix an indecomposable target W=R/(p^m). Objects belonging to other
primary components have both Hom and Ext¹ to or from W equal to zero.
Write S_p={n≥1 : R/(p^n)∈X}.

If all n∈S_p satisfy n<m, only finitely many indecomposable labels
of X are relevant to W. Bases of their Hom spaces in (10) give
left and right approximations.

Otherwise choose n₀∈S_p with n₀≥m. Use the ordinary maps

    π:R/(p^n₀) → R/(p^m),                       (11)
    ι:R/(p^m) → R/(p^n₀),       ι(1)=p^(n₀−m). (12)

For every s≥n₀, π induces surjections

    Hom_R(R/(p^s),R/(p^n₀)) → Hom_R(R/(p^s),W),
    Ext¹_R(R/(p^s),R/(p^n₀)) → Ext¹_R(R/(p^s),W).

The first uses s≥n₀; the second follows from
Ext¹_R(R/(p^s),N)=N/p^s N. Thus every stable map from such a
source to W factors through (11).

Dually, for every s≥n₀, precomposition with ι induces surjections

    Hom_R(R/(p^n₀),R/(p^s)) → Hom_R(W,R/(p^s)),
    Ext¹_R(R/(p^n₀),R/(p^s)) → Ext¹_R(W,R/(p^s)).

For Hom these are the maps between the ideals p^(s−n₀) and
p^(s−m). For Ext, lift ι to the two-term free resolutions:
the degree-zero map is multiplication by p^(n₀−m) and the
degree-one map is the identity. The induced map is the natural
surjection modulo p^n₀ to modulo p^m. Thus (12) supplies all
maps from W to those long targets.

There are only finitely many remaining labels n∈S_p with n<n₀.
Adjoin bases of their Hom spaces to (11) and (12). This gives
both approximations of W. Finite direct sums handle arbitrary W.
The proof works for arbitrary irreducible p; k need not be
algebraically closed.

By (10), every additive summand-closed subcategory of E/[proj A]
is therefore functorially finite.

## 6. Every intermediate category is a representative

Let proj A⊆U⊆E be full, replete, additive and summand-closed.
The preceding approximations lift from the stable category to E:
add a projective deflation P_X→X to a lifted right approximation,
and add an inflation X→I_X with I_X projective-injective to a
lifted left approximation. These additional maps absorb all
factorizations through projectives.

The right approximation U₀→X may in this way be chosen to be a
deflation. Its kernel K belongs to E. Approximate K on the right
by U₁∈U; this gives a presentation

    U(−,U₁) → U(−,U₀) → E(−,X)|U → 0.

Using an inflation and its cokernel gives the corresponding finite
presentation of E(X,−)|U. Both restricted Hom functors are finitely
presented for every X∈E. Since U contains the known representative
proj A, the restriction criterion makes U a representative.

This is the Frobenius argument of
[claim 101](2026-09-25-105343-stable-morphisms-and-frobenius-representatives.md#2-frobenius-completions-need-only-stable-approximations),
with the actual stable approximations now supplied by Section 5.
It uses kernels of deflations and cokernels of inflations; it does
not presume weak kernels for arbitrary morphisms in E.

One can also check the essential-surjectivity part of the restriction
criterion directly here. Let F∈ref_fp U and put N=F(A). A finite
presentation of F identifies F*(A) with Hom_A(N,A), and a finite
presentation of F* identifies F**(A) with the regular double dual
N**. Under these identifications evaluation at A is the canonical
evaluation of N. Thus N is reflexive. Dualizing a presentation of
F* gives

    0 → F → U(−,U₀) → U(−,U₁).

Evaluating at A identifies N with the module kernel of U₀→U₁.
Evaluating at any T∈U then identifies F(T) with Hom_A(T,N).
Consequently F is restricted Yoneda of N. Full faithfulness follows
by evaluating natural transformations on A∈U. This confirms that
the finite-presentation argument gives the entire reflexive
completion, rather than only an embedding into it.

## 7. No representative can omit either projective

Both contravariant and covariant restricted Yoneda must be fully
faithful for a compatible representative, by regular conjugate
duality.

If U omits Q, then E(Q,−)|U=0, because every other indecomposable
is supported at the old vertex and Hom_A(Q,(C,0))=0. Since
End_A(Q)=k, covariant restricted Yoneda is not faithful. Thus Q
is compulsory.

Suppose U contains Q but omits P. All its other indecomposables
are L(V). Any map L(V)→Q has image at vertex 1 in ky=rad M:
it kills xL(V), and B-linearity for y then makes its image
annihilated by y. Choose a nonzero linear functional

    ℓ:M→k,       ℓ(ky)=0.

There is a natural transformation

    E(P,−)|U → E(Q,−)|U

whose component at Q is ℓ:Hom_A(P,Q)=M→k=End_A(Q), and whose
components at all L(V) are zero. Naturality for L(V)→Q follows
because every composite P→L(V)→Q lies in ky. Maps Q→L(V) are
zero, and endomorphisms of Q are scalars, so all other naturality
conditions hold as well. Extend by direct sums.

This transformation is nonzero, whereas Hom_A(Q,P)=0. Covariant
restricted Yoneda is not full, a contradiction. Hence P is also
compulsory.

Sections 6 and 7 classify all representatives, including infinite
ones, and prove P(E)≅2^I. No inference from a Boolean interval
to the whole poset is left implicit.

## 8. The completion has no weak kernels

Let K=ker((x,y):P²→P). As a B-module at vertex 1 it is Ω²_B k.
There are infinitely many monic irreducible polynomials over any field.
For each such p, put C_p=L(k[t]/(p)).

Different p give mutually orthogonal stable objects by (10).
Also

    Hom̲_B(C_p,K) ≅ Hom̲_B(C_p,k) ≠ 0.            (13)

Indeed syzygy is an autoequivalence of the stable category of the
self-injective algebra B, and C_p is one-periodic by (8).
Finally Hom_B(C_p,k) has dimension deg p, and its maps through
projectives vanish: maps C_p→B have radical image, killed by
B→k.

If a weak kernel W→P² existed in E, factoring through K would
give a right E-approximation W→K. Choose p outside the finitely
many primary labels of the L(V)-summands of W. The P-summands
give only projective factorizations; maps through Q contribute
zero to K; and maps C_p to the other summands factor through
B-projectives by (10). Thus every map C_p→K factoring through
W is stably zero. This contradicts (13).

This proves noncoherence directly. The positive theorems for
module-category completions, submodule-closed reflexive categories,
and the remaining dualizing finiteness question are not contradicted.
Local finiteness of stable Hom support was only a sufficient mechanism
in claim 101; the present stable category has infinite Hom support
within each primary component.

## Evidence and audit

The counterexample was constructed in this campaign without reading
the independent Claude thread or its new findings. The symbolic proof
uses elementary Frobenius duality, finite-dimensional k[t]-modules,
and the previously recorded restriction/Frobenius criterion. The
triangular evaluation calculation and the two projective-compulsion
arguments were checked directly, so neither ordinary reflexivity nor
the quantification over all representatives is replaced by a weaker
condition.

The characteristic-two hypothesis is load-bearing: it changes the
stable factorization operator T_W H+H T_V into the commutator and
makes the periodic sequence (8) have the same module at both ends.
No assertion for other characteristics follows from this proof.

The [finite computational record](../../../results/reflexive-categories/triangular-tube-lattice.md)
uses QPA over F₂ on eight specified modules, all 64 ordered Hom
pairs, and three excluded modules. It checks dimension seven,
the two projective dimension vectors, regular double-dual dimensions
and isomorphisms, period one, Ext¹ to the projectives, and the
ordinary/stable Hom formulas. These calculations audit signs and
handedness; Sections 1–7 prove the unrestricted conclusion.

## Canonical implications

Claim 103 records the triangular reflexivity lemma as a reusable
construction. Claim 104 records the seven-dimensional counterexample
and the complete classification of its representatives. The
lattice–finiteness campaign is completed by refutation at
proved/agent status; the goal may be marked complete after the
record checkpoint. The unrestricted necessity direction must no
longer appear as open or conjecturally established in canonical
state. The narrower dualizing and coherent questions remain open
here and are not automatically activated as new campaigns.
