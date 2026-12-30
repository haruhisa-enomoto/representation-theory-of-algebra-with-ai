# Iterated syzygy approximations and the remaining tensor question

Date: 2026-09-10T12:17:18+09:00
Agent: /root
Status: proved/agent for the obstruction theorem; tensor question unresolved

## Target and source

The active union goal allows selection and theory-development pivots.
Allocation 45 selects the remaining ordinary-equality alternative in
Ruoyu Guo, *Symmetry of Derived Delooping Level*, Algebras and
Representation Theory 28 (2025), 1125–1137,
DOI 10.1007/s10468-025-10355-4. The exact assertion under investigation is

    q-dell A=Findim A^op=m<infinity for every q>=1,
    dell B=Findim B^op=n<infinity
       ⇒ ddell(A tensor B)=Findim((A tensor B)^op)=m+n.

The scope is nonzero finite-dimensional algebras over algebraically
closed fields, with finite right modules for delooping and arbitrary
left modules for opposite big finitistic dimension. There is no
restriction to serial, self-injective, or finite-global-dimension
second factors. A finite-field computation alone would not refute
this scope. The entire parallel classical pool and all other recorded
exclusions persist.

Guo's final Question, part (2), explicitly proposes ordinary and derived
delooping equality as two alternative relaxations. The source is
arXiv:2406.00253v2, `Submission_v3.tex`, lines 590–596; the original
tensor corollaries are at lines 561–582. The official arXiv record was
checked again during this continuation and still identifies v2 as
current. The owning ledger and union record leave this ordinary
alternative unresolved. Allocation 33 settled the derived-equality
alternative, not this one. FDA23-064 remains unresolved; its numerical
and one-point-extension results retain their scopes.

The source was already cataloged locally. The same-day forward-citation
record `data/homological-implications/nakayama-delooping-entry/guo-citations.json`
found the previously checked serial-algebra follow-up through OpenAlex;
Semantic Scholar returned HTTP 429. It is reused for this second
alternative of the same source question. This is incomplete discovery
coverage and does not certify publication priority.

## A general obstruction theorem

Let Γ be an Artin algebra. Write Z_d for the finite modules that are
stable direct summands of d-th syzygies, including projectives. Write
E_r for the modules with a filtration of length r whose factors lie in
Z_d. Zero factors are allowed, so E_(r-1) is contained in E_r. These
classes are closed under finite direct sums; summand closure is not
assumed.

**Theorem.** Fix m>=0 and d=m+1. Put M_0=Ω^m Y for a finite Γ-module
Y. Suppose there are monic left Z_d approximations

    f_i : M_i → D_i,    M_(i+1)=Ω(coker f_i),    0<=i<=m.

Let F be an exact additive functor from finite Γ-modules to a module
category. If every F(D_i) is projective and F(M_0) is not projective,
then ddell_Γ Y>m.

No bound on the sizes of terms in a putative derived certificate is
imposed. The statement does not assume that Z_d is extension-closed.

### Syzygies of a derived certificate

If ddell Y<=m, a certificate of length at most m has terms C_i with
Ω^(m-i) C_i in Z_(m+1). Taking syzygies of its short exact pieces,
using projective covers and the horseshoe construction, shows that
Ω^m Y is a direct summand of a member of E_(m+1).

Here is the summand point explicitly. For an epimorphism C_0→Y with
kernel K, pulling back a projective cover of C_0 gives an extension
of K by ΩC_0 whose middle term is ΩY plus a projective. After m−1
syzygies the same assertion has factors Ω^(m−1)K and Ω^m C_0,
with additional projective summands allowed. Apply induction to the
remaining certificate for K. If its syzygy is only a summand of a
filtered module, add its complement to the middle and quotient of
this extension. This retains Ω^m Y as a summand and supplies the
required filtration. All extra projectives belong to Z_d. The
length-zero case says directly that Ω^m Y belongs to Z_d.

### Universal maps to successive extension classes

For every i,r with i+r−1<=m, construct a left E_r approximation
u_(i,r):M_i→V_(i,r) such that F(V_(i,r)) is projective. For r=1 use
f_i. Suppose the maps at r−1 have been constructed. Set
K_i=coker f_i and let P_i→K_i be a projective cover. Push out

    0→M_(i+1)→P_i→K_i→0

along u_(i+1,r−1), and pull the resulting extension back along
D_i→K_i. This produces a module V with

    0→V_(i+1,r−1)→V→D_i→0

and a monomorphism v:M_i→V. Thus V belongs to E_r and F(V) is
projective: after applying F, this is an extension of projectives.
Set

    u_(i,r)=(v,u_(i,r−1)) : M_i→V direct_sum V_(i,r−1).

Its target belongs to E_r and has projective F-image.

To verify its universal property, take a map h:M_i→W and a last
filtration step 0→W'→W→B→0 with W' in E_(r−1) and B in Z_d.
The composite M_i→B factors through f_i. Pull the extension back
to D_i. Its class becomes zero on M_i, since h lifts that composite.
By the long exact Ext sequence for 0→M_i→D_i→K_i→0, the class
comes from Ext¹(K_i,W'). Represent it by a map M_(i+1)→W'. This
map factors through u_(i+1,r−1), so the pushout and pullback above
give a map V→W whose restriction differs from h by a map M_i→W'.
That difference factors through u_(i,r−1). The extra direct summand
therefore corrects it and proves the asserted universal property.

The correction summand is necessary at r>2: a map to W' in E_(r−1)
need not factor through the initial Z_d approximation f_i.

If ddell Y<=m, choose a split inclusion of M_0 into E_(m+1) by the
first part of the proof. It factors through u_(0,m+1), so that map
is split monic. Applying F would make F(M_0) a summand of the
projective F(V_(0,m+1)), a contradiction. This proves the theorem.

## Finite verification boundary

The adjunction (Σ^d,Ω^d), with Σ^d=Tr Ω^d Tr, gives the canonical
candidate Q_d(Z)=Ω^d Tr Ω^d Tr Z. A monic map Z→D, with D in Z_d,
is a left Z_d approximation if every map from Z to Q_d(Z) and to
the indecomposable projectives factors through it. Over a field this
is a finite Hom-basis test. It covers all Z_d modules through the
stable adjunction, including ordinary maps that factor through
projectives. The adjunction's source locators and the depth-two
version are recorded in the
[previous proof](2026-09-10-111437-a-counterexample-to-derived-delooping-tensor-additivity.md).

The implementation in `lib/delooping_qpa.py` now composes the QPA
projective-preapproximation units to arbitrary positive depth, retaining
the depth-two interface. The factorization verifier uses the separate
transpose construction. Focused tests check periodic modules,
projectives, zero approximations at hereditary sources, and rejection
of an inadequate projective embedding, at depths one, two and three.

The current forty-dimensional tensor candidate is being tested at
m=2. No complete three-approximation certificate is established in
this note. A failed ordinary delooping test alone would not settle
the derived question. The goal remains active and unresolved.
