# A cover above a functorially finite binuclear interval

Date: 2026-09-27T17:12:05+09:00
Agent: /root

Status: proved/agent; constructing-author proof, not independently audited
or owner-checked.

## Statement and source

Let A be a finite-dimensional algebra over any field k, and let C=mod A
denote finite-dimensional left modules. Write tors C for the complete
lattice of torsion classes, ordered by inclusion. A full subcategory is
wide if it is closed under extensions, kernels and cokernels of its
morphisms. An interval [T,U] in tors C is binuclear precisely when
T^⊥∩U is wide, where T^⊥={X : Hom(T,X)=0}. Order binuclear intervals
coordinatewise:

    [T,U] ≤ [V,W]  iff  T⊆V and U⊆W.

Theorem. Suppose J=[T,U] is binuclear and T,U are functorially finite.
For every binuclear interval I with J<I, there is a binuclear interval
K such that J is covered by K and K≤I. Both endpoints of K are
functorially finite. Moreover, K can be chosen to have either the same
lower endpoint or the same upper endpoint as J.

This proves the substantive strict-comparison form of Eric J. Hanson's
Conjecture 5.9 in *A Facial Order for Torsion Classes*, IMRN 2024(12),
9849–9874, DOI [10.1093/imrn/rnae078](https://doi.org/10.1093/imrn/rnae078),
[arXiv:2305.06031v2](https://arxiv.org/abs/2305.06031v2), source
`arxiv_v2.tex`, lines 689–693, label `conj:cover`.
The identification with the stated g-TF formulation is supplied by
Hanson's Proposition `prop:ff`, lines 523–527: binuclear intervals with
functorially finite endpoints are exactly the intervals int[θ] for
[θ] in g-TF(A).

The printed hypothesis uses J≤I, although its conclusion asks for a
strict cover above J below I. Equality is impossible. We therefore
state and prove the intended assertion for J<I, as in the preceding
cover theorem that the conjecture extends. This is a correction of that
degenerate equality typo, not a counterexample obtained from it. The
arXiv statement also has the ambient typo `I in nuc(I)`; the published
version correctly uses binuc(tors A).

No τ-tilting finiteness is assumed. Morita invariance removes the
source's harmless basic-algebra convention.

## Inputs and conventions

We use the cohomological shift [1] in Db(C), so a module shifted by [1]
has standard cohomology in degree −1. For subcategories X,Y of a
triangulated category, X*Y consists of middle objects of triangles
X→Z→Y→X[1]. Orthogonals without shifts are Hom orthogonals in the
indicated abelian category.

The external inputs are the following standard results.

1. The Happel–Reiten–Smalø correspondence identifies torsion classes
   R in a heart C with aisles between D^{≤−1} and D^{≤0}, by
   X_R=D^{≤−1}*R. The corresponding heart is R^⊥[1]*R.
   A precise statement with this orientation is also recorded in
   Pauksztello–Zvonareva, *Co-t-structures, cotilting and cotorsion
   pairs*, Math. Proc. Cambridge Philos. Soc. 175 (2023), 89–106,
   DOI [10.1017/S030500412300004X](https://doi.org/10.1017/S030500412300004X),
   introduction, formula (0.1). It applies inside Db(C) and does not
   require identifying Db of a tilted heart with Db(C).
2. A functorially finite torsion class T is Fac H^0(P) for a two-term
   silting complex P. See Hanson's Definition-Theorem `defthm:ff`,
   lines 497–504, citing Adachi–Iyama–Reiten. The silting t-structure
   has aisle X_T and heart equivalent to modules over a
   finite-dimensional algebra. For the latter assertion use
   Koenig–Yang, *Silting objects, simple-minded collections,
   t-structures and co-t-structures for finite-dimensional algebras*,
   [arXiv:1203.5657v4](https://arxiv.org/abs/1203.5657v4),
   `arxiv-source.tex`, lines 1074–1120, Lemma `l:from-silting`.
   The algebra is End(P), with the opposite taken if necessary for
   our left-module convention. The two-term aisle is intermediate
   between D^{≤−1} and D^{≤0}, and its intersection with C is
   Fac H^0(P), so the HRS correspondence identifies it with X_T.
3. The wide-heart characterization of binuclear intervals is the
   Asai–Pfeifer theorem, recorded as Hanson's Theorem `thm:AP`,
   lines 347–354. Its source is *Wide subcategories and lattices of
   torsion classes*, [arXiv:1905.01148v2](https://arxiv.org/abs/1905.01148v2),
   Theorem 1.6. We use it in finite-dimensional module categories.
4. For a binuclear interval in tors(mod A), one endpoint is
   functorially finite if and only if the other is. If so it is
   int[ρ] for a two-term presilting g-vector class. This is Hanson's
   Proposition `prop:ff`, lines 523–527, citing Asai–Pfeifer,
   Corollary 6.8 and the associated τ-tilting results.

## Changing the heart

Put F=T^⊥ and let H=F[1]*T be the HRS heart. Since T is functorially
finite, input 2 identifies H with mod Γ for a finite-dimensional
k-algebra Γ. In particular H is a length category with finitely many
simple objects and enough projectives.

There is an order isomorphism of complete intervals

    Φ : [T,C] in tors C  →  [0,F[1]] in tors H,
    Φ(R) = (R∩F)[1].                                      (1)

Here F[1] is a torsion class in H. To prove (1), use HRS twice.
For T⊆R⊆C, the aisle X_R[1] satisfies

    X_T[1] ⊆ X_R[1] ⊆ D^{≤−1} ⊆ X_T.

The HRS correspondence relative to the heart H sends this aisle to
H∩X_R[1]. An object of H has standard cohomology only in degrees −1
and 0, with H^{−1} in F and H^0 in T. Membership in X_R[1] forces
H^0=0 and H^{−1}∈R. Consequently the intersection is exactly
(R∩F)[1]. The endpoints R=T,C give 0,F[1], respectively.
Conversely, an aisle between X_T[1] and D^{≤−1}, shifted by [−1],
lies between X_T and D^{≤0}, hence between D^{≤−1} and D^{≤0}; the
original HRS correspondence supplies its unique R⊇T. This proves
surjectivity and that both directions preserve order.

Binuclearity is intrinsic to an interval as an ordered lattice.
Indeed its defining join of lower-endpoint upper covers and meet of
upper-endpoint lower covers use only elements between its endpoints.
Passing from a complete lattice to a closed interval containing both
endpoints changes none of those covers or joins and meets. Thus (1)
transports binuclear intervals with endpoints in [T,C] to binuclear
intervals with endpoints in [0,F[1]], and conversely.

The image of J is [0,D], where D=Φ(U). Its binuclearity says that D
is wide in H. Being also a torsion class, D is Serre: if N⊆X with
X∈D, then X/N∈D by quotient closure, and N∈D by closure under
kernels. Thus D consists of the objects supported on a subset of the
finitely many simple objects of H. It is itself the module category
of a finite-dimensional quotient algebra of Γ.

We next construct the cover in H without using the original algebra.

## An elementary cover from a Serre subcategory

Lemma. Let B be the module category of a finite-dimensional algebra,
let D be a Serre subcategory, and let [V,W] be binuclear with
[0,D]<[V,W]. There is a binuclear cover of [0,D] below [V,W] which
keeps one endpoint of [0,D].

Proof. Write E=V^⊥∩W; this is wide. There are two cases.

First suppose V∩D≠0. The restriction V_D=V∩D is a torsion class
in D. Its right orthogonal within D is

    F_0 = V^⊥∩D = E∩D.

For the first equality with V_D's orthogonal, the image of every map
from an object of V to an object of D is both a quotient of an object
of V and a subobject of an object of D. Hence it lies in V∩D.
Since D⊆W, the second equality follows. Thus F_0 is both wide and
torsionfree in D. It is Serre in D: for a quotient of one of its
objects, the kernel is in F_0 by subobject closure, and the quotient
is in F_0 by the wide cokernel condition. It is proper, because
V_D≠0 in the torsion pair (V_D,F_0).

Choose a simple object S of D which is not in F_0. Let F_S be the
Serre subcategory of D generated by all its simple objects other
than S. Then F_0⊆F_S, and F_S is a maximal proper Serre
subcategory of D. Put

    C_S = {X∈D : Hom_D(X,F_S)=0}.

There is a torsion pair (C_S,F_S) in D. One direct verification uses
the projective cover P_S of S in D: C_S=Fac_D P_S, and
Hom_D(P_S,X)=0 holds precisely when X has no S composition factor.
The trace of P_S gives the torsion decomposition. Since
F_0⊆F_S, we have C_S⊆V_D⊆V. Also C_S is a torsion class in B:
quotients and extensions stay in D, where C_S is a torsion class.
Its interval heart C_S^⊥∩D=F_S is wide in B because D and F_S
are Serre. Therefore

    K=[C_S,D]

is binuclear and [0,D]<K≤[V,W].

To see that this is a cover, any intervening binuclear interval must
be [R,D] with 0⊆R⊆C_S. Its heart R^⊥∩D is wide and
torsionfree in D, hence Serre, and contains F_S. By maximality it
equals F_S or D. Uniqueness of the torsion class paired with a
given torsionfree class gives R=C_S or R=0. There is no strict
intermediate interval.

Now suppose V∩D=0. If V≠0, choose a simple quotient S of a
nonzero object in V. Then S∈V⊆W and S∉D. If V=0, the
binuclearity of [0,W] says W is wide; as a torsion class it is
therefore Serre. Strictness gives D⊊W, so again a simple object S
of B belongs to W but not to D. In either situation let D^+ be
the Serre subcategory generated by D and S. Because W contains
their simple objects and is extension closed, D^+⊆W. Consequently

    K=[0,D^+]

is binuclear and [0,D]<K≤[V,W]. Any intervening binuclear
interval is [0,R], where R is both wide and torsion, hence Serre.
The simple supports of D and D^+ differ by exactly S, so R can
only be D or D^+. This too is a cover. This proves the lemma.

## Proof of the theorem

Every endpoint of I lies above T. Apply (1) to the endpoints of J
and I. Their images are binuclear intervals [0,D] and [V',W']
in tors H, with [0,D]<[V',W']. The lemma gives a binuclear cover
K' of [0,D] below [V',W'].

Its endpoints belong to [0,F[1]], since K'≤[V',W'] and
W'⊆F[1]. Pull them back by Φ to obtain a binuclear interval K
in tors C. It satisfies J<K≤I. If an interval lay strictly
between J and K in the full binuclear order, both its endpoints
would be in [T,C]. Applying Φ would contradict that K' is a
cover. Therefore J is covered by K in the full order.

In the first case of the lemma the upper endpoint stays Φ(U), so
K has upper endpoint U. In the second case the lower endpoint
stays 0=Φ(T), so K has lower endpoint T. One endpoint is therefore
functorially finite in C. Input 4 makes both endpoints functorially
finite and identifies K with int[ρ] for [ρ]∈g-TF(A). This is
exactly the desired conclusion. ∎

The proof does not assert that arbitrary functorially finite torsion
classes are preserved by (1). Keeping one of the original endpoints
is sufficient. Nor does it require the incorrect, subsequently
corrected facet assertion in Hanson's Remark 5.12.

## Source eligibility and literature limits

The original source and the published Conjecture 5.9 were checked on
2026-09-27. The official arXiv history still ends at v2 (2023-06-27).
The correction, DOI10.1093/imrn/rnae195, concerns Remark 5.12 and the
Bongartz/co-Bongartz formulation; it does not resolve Conjecture 5.9.
The corrected published HTML was used for that distinction.

The same-day forward-citation query begun in the thirteenth campaign
was reused here. Semantic Scholar resolved the correct Hanson paper
and returned all 7 reported citations; OpenAlex resolved the correct
published DOI and returned all 4 reported citations. Both pagination
reports are complete; merging gave 8 records, including a duplicate
preprint/publication record. The unchanged raw result is preserved at
`data/homological-implications/hanson-facial-cover/forward-citations.json`.

The relevant follow-ups were screened: Asai arXiv:2604.04505v1 concerns
bicompact torsion classes; Kaipel arXiv:2408.03818v2 concerns factor
algebras; Hanson arXiv:2410.01963v1 develops ICE sequences and mentions
binuclear intervals at source lines 434–456 without settling this
cover assertion. Barnard–Defant–Hanson arXiv:2312.03959v1 assumes
τ-tilting finiteness for its algebra application. The remaining
geometric s-weak-order citation does not provide the unrestricted
module-category assertion. Focused searches and the internal settled
target index found no exact prior resolution.

This is a bounded ordinary-discovery conclusion, not a guarantee of
publication priority or exhaustive coverage of uncited work. The
separately owned bicompact campaign was not resumed. No independent
proof audit was requested or performed. The argument is categorical;
there is no finite computational claim or algebra certificate.

## Canonical implications

Record the theorem as homological-implications Claim 201 with status
proved/agent. Mark the intended strict-comparison Hanson conjecture
resolved at that evidence level and exclude it from future target
selection. This resolves the fourteenth campaign's requested objective.
