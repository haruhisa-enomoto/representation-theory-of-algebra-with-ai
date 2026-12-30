# Finite-colength subrings and a two-degree freeness criterion

Date: 2026-10-27 21:47:01 JST
Agent: /root
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## Statement

Let (S,n,k) be a complete equicharacteristic Noetherian local ring with a
chosen coefficient field k. Suppose depth S>0. Let I be an n-primary ideal
such that I⊂n² and dim_k(S/I)≥3, and put R=k+I⊂S.

Then R is a complete Noetherian local ring, with maximal ideal I,
dimension dim S and depth one. For every finite R-module M,

    Ext_R³(M,R)=0  implies  pd_R M≤1.

Consequently Ext_R¹(M,R)=Ext_R³(M,R)=0 implies that M is free. In
particular R satisfies ARC. If pd_R M is infinite, then Ext_R^j(M,R)
is nonzero for every j≥3.

Every quotient of R by an R-regular sequence also satisfies ARC, by
complete regular-sequence descent. The displayed two-degree criterion is
asserted for R itself; no identical bound for its quotients is inferred.

The proof does not require S to be Cohen–Macaulay, Gorenstein, reduced or
a domain. There is no restriction on the characteristic of k.

## 1. Ring structure

Since I is n-primary, S/I is finite-dimensional over k. A k-basis of S/I,
lifted to S and including 1, generates S over R: any remainder belongs
to I⊂R. Thus S is finite over R.

The elements c+i with c∈k nonzero and i∈I are units of R. Their inverses
in S differ from c⁻¹ by an element of I. The nonunits of R are exactly I.
For every a≥1, the a-th power of I calculated in R equals its power in S:
an S-coefficient in a product can be absorbed into one of its I-factors.

Here is a direct verification of Noetherianness and completeness. The
space I/I² is finite-dimensional over k. Choose lifts a₁,…,aₑ of a
k-basis. The complete ring S is also I-adically complete, so evaluation
gives a continuous map

    k[[T₁,…,Tₑ]] → S,  T_i ↦ a_i.

Its image lies in k+I. Each I^r/I^{r+1} is spanned over k by the degree-r
monomials in the a_i: express each I-factor modulo I² and multiply.
Successive approximation therefore writes every element of k+I as a
convergent series in the a_i. The image is exactly R. It follows that
R is a complete Noetherian local ring. The finite integral inclusion
R⊂S gives dim R=dim S.

Choose an S-nonzerodivisor c∈I. Such an element exists: a nonzerodivisor
in n has a power in I. It is also R-regular. Write

    T=S/I,  C=S/R≅T/k.

The R-module C is nonzero and annihilated by I. Applying Hom_R(k,−)
to 0→R→S→C→0, and using Hom_R(k,S)=0, embeds Hom_R(k,C) into
Ext_R¹(k,R). Hence depth R=1.

## 2. Second syzygies acquire an S-action

Take a minimal free resolution of M over R, and let

    X=Ω_R²M=ker(d₁:R^b→R^a).

Minimality gives X⊂I^b. For s∈S and x∈X, the product sx lies in I^b⊂R^b.
The matrix defining d₁ commutes with s, so d₁(sx)=s d₁(x)=0. Therefore X
is stable under the coordinatewise S-action in S^b. It is a finite
S-module, since any finite set of R-generators is also an S-generating
set. The same argument applies to every syzygy of order at least two.

Any R-linear map f:X→S is S-linear. Indeed, for s∈S and x∈X, both c
and cs belong to R, and

    c f(sx)=f(cs x)=cs f(x).

Cancel the S-nonzerodivisor c in the target. This reasoning applies to
any S-module X on which f is defined, not only to the syzygies above.

## 3. An unliftable map to S/R

Suppose X≠0, and put V=X/IX, regarded as a finite module over T=S/I.
The radical n/I acts nontrivially on V. Otherwise

    nX⊂IX⊂n²X⊂nX,

and Nakayama's lemma applied over S to nX gives nX=0. This contradicts
injectivity of multiplication by c∈n on X⊂S^b.

Choose y∈rad T and v∈V with w=yv≠0. The vectors v,w are k-linearly
independent. If w=av for a∈k, nilpotence of y forces a=0, a contradiction.
Since dim_k(T/k)≥2, choose z∈T/k outside the one-dimensional subspace
k·[y]. Define a k-linear map

    g:V→T/k,  g(v)=0,  g(w)=z,

extending it arbitrarily on a vector-space complement. Composing with
X→V gives an R-linear map X→C because I annihilates both V and C.

This map cannot lift to an R-linear f:X→S. Such an f would be S-linear
by Section 2, and would induce a T-linear map F:V→T. If π:T→T/k is the
quotient map, the lifting condition is πF=g. Then F(v)∈k, whereas

    g(w)=πF(yv)=π(yF(v))∈k·[y],

contrary to the choice of z. Here π is only a k-linear quotient map;
no T-module structure on T/k is used or asserted.

Applying Hom_R(X,−) to 0→R→S→C→0 gives

    Hom_R(X,S) → Hom_R(X,C) → Ext_R¹(X,R).

The first map is not surjective, so Ext_R¹(X,R)≠0. Equivalently, the
pullback along g of S→C is a nonsplit extension of X by R.

## 4. Dimension shifting and ARC

If Ω_R²M≠0, Section 3 and dimension shifting give

    Ext_R³(M,R)≅Ext_R¹(Ω_R²M,R)≠0.

Thus Ext_R³(M,R)=0 forces Ω_R²M=0 and pd_R M≤1. If M is nonfree of
projective dimension one, its minimal resolution 0→F₁→F₀→M→0 has
F₁≠0. The dual differential has image in I F₁*, so its cokernel
Ext_R¹(M,R) is nonzero by Nakayama. This proves the freeness criterion.

If pd_R M is infinite, Ω_R^{j−1}M is a nonzero S-stable syzygy for
every j≥3. The same argument gives Ext_R^j(M,R)≠0 in every such degree.

ARC for all regular-sequence quotients follows from claim 4, since R
and successive quotients are complete. Because depth R=1, a nonempty
R-regular sequence has length at most one. For dim S≥2, a quotient
by an R-regular element has positive dimension and depth zero. These
are further non-Cohen–Macaulay rings covered by ARC, rather than an
Artinian reduction of the original problem.

The length restriction has a concrete purpose. For S=k[[t]] and
I=(t²), the ring R=k[[t²,t³]] is a nonregular hypersurface and has
nonfree totally reflexive modules. The asserted regular-target freeness
criterion cannot hold there. In the proof, dim_k(T/k)=1 leaves no
choice for z outside k·[y].

## 5. What happens to small Cohen–Macaulay modules

For any such inclusion R=k+I⊂S with finite-length C=S/R, every finite
R-module M of depth at least two acquires a compatible S-module
structure. Indeed, Hom_R(C,M)=Ext_R¹(C,M)=0, and the exact sequence
0→R→S→C→0 gives an isomorphism

    Hom_R(S,M) → Hom_R(R,M)=M

by evaluation at 1. The left-hand side has an S-action by precomposition
with multiplication. Transporting this action gives the asserted
structure on M. It extends its original R-action.

The module remains finite over S. Its depths over R and S agree:
generators of I have the same Koszul complex acting on M in either
description, and IS=I is n-primary. Conversely, restricting a finite
S-module to R preserves finiteness and depth for the same reason.
Consequently, when dim S≥2,

    R has a nonzero finite maximal Cohen–Macaulay module
      if and only if S has one.

The source statement in OpenAI's September 23, 2026 preprint supplies
a three-dimensional complete normal local domain S over C, with
residue field C, having no nonzero finite maximal Cohen–Macaulay
module. Assuming that source theorem, depth S=2: normality gives S₂
and depth≥2, while depth three would make S itself such a module.
For every q≥2 the construction

    R=C+n^q⊂S

therefore gives a complete three-dimensional local domain of depth
one, again with no small Cohen–Macaulay module, but satisfying ARC by
Sections 1–4. The length hypothesis holds because dim_C(S/n²)≥4.
The extension is birational: for nonzero c∈I, every s∈S equals (cs)/c
with numerator and denominator in R. It is proper and integral, so R
is not normal. This is a family of ARC-positive nonnormal no-small-CM
rings, conditional only in its no-small-CM input on the cited source
theorem. Our freeness argument does not depend on that theorem.

Source provenance: [OpenAI mathematics repository](https://github.com/openai/math),
commit 7ef5c0cc5ca4b0e072b7a050fca09ab24bc6fa3a,
`preprints/A-Complete-Local-Domain-Without-a-Small-Cohen-Macaulay-Module-September-23-2026/build/paper.tex`,
lines 47–58 for the definition and main theorem. Local checkout:
`references/repos/openai-math/`. The source statement and construction
were inspected; its full proof was not independently audited here.

## 6. Self-Ext of a finite-colength overring

A separate general observation explains the initially tempting module S.
Let R⊂S be any finite injective local ring extension with nonzero
finite-length quotient C=S/R and t=depth_R S>0. Then

    Ext_R^i(S,S)≅Ext_R^i(C,S)  for every i≥1.

For i≥2 this follows directly by applying Hom_R(−,S) to the extension.
For i=1, evaluation End_R(S)→Hom_R(R,S)=S is surjective because every
element of S acts by multiplication; the same long exact sequence
therefore gives the isomorphism. There is no degree shift in this
formula. The finite-length grade identity gives

    Ext_R^i(S,S)=0 for 0<i<t,  and  Ext_R^t(S,S)≠0.

For the OpenAI input and the subrings in Section 5, t=2. Thus S is a
rigid R-module but has nonzero second self-Ext. Sections 1–4 exclude
every module over these subrings, not merely this initial candidate.

## Canonical implications

Claim 66 records the all-module freeness theorem and regular-quotient
ARC consequence. Finite-colength subrings k+I with I⊂n² and the stated
length condition cannot turn the small-CM construction into an ARC
counterexample. More general finite extensions, conductor quotients
of positive dimension, and ideals with linear generators are outside
this theorem. No claim of a general non-Cohen–Macaulay ARC result or
of mathematical novelty is made.
