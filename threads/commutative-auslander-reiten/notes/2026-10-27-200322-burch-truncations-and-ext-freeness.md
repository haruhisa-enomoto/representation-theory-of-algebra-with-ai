# Burch eligibility of the truncated curvature family

Date: 2026-10-27T20:03:22+09:00
Agent: /root/canonical_engineering.
Status: the source theorems below are `proved/literature`. The ring
identification and their application are `proved/agent`, not independently
audited or owner-checked. The proposed Burch witness is due to /root;
the minimality argument below was constructed by this agent. The ring
basis and socle description are from /root/dg_realization's construction.

## Conclusion

For integers `m≥2` and `m<n<2m`, set

    R=Q[x,y,z,t]/(x²,y²,2xy−z^m,z^n,t²,tx,ty).           (1)

This is a non-Gorenstein Artinian Burch ring. For every finite R-module
M and every integer `i≥3`,

    Ext_R^i(M,R)=Ext_R^(i+1)(M,R)=0  implies M is free.   (2)

In particular eventual regular-target Ext vanishing already forces
freeness, without a self-Ext assumption. Thus no module over any ring
in the range (1) can be an ARC counterexample. This exclusion does not
invalidate the separate Tor-correction construction; it identifies the
final rings as a class with a literature freeness theorem.

## 1. Primary-source statements and their exact scope

### Dao–Kobayashi–Takahashi

Hailong Dao, Toshinori Kobayashi, and Ryo Takahashi,
*Burch ideals and Burch rings*, Algebra & Number Theory 14 (2020),
2121–2150; checked version
[arXiv:1905.02310v3](https://arxiv.org/abs/1905.02310v3).
Local source:

    references/items/arxiv/1905.02310v3/source/arxiv-source.tex

Checkable locators:

* Lines 100–110 give the title and authors.
* Lines 235–239 fix commutative Noetherian rings and finite modules.
* Lines 246–249 define a Burch ideal I in a local ring (S,q) by
  `qI ≠ q(I:q)`.
* Lines 365–368 define Burch rings using a regular local presentation
  after completion and a maximal regular sequence. In depth zero no
  regular sequence is removed.
* Lines 1660–1663, Proposition with source label `l59` (Proposition
  7.12 in the article), state: over a depth-zero Burch ring, vanishing
  of `Tor_i(M,N)` in two consecutive degrees beginning at an integer
  at least three forces one of M,N to be free. The proof follows at
  lines 1665–1674.
* Lines 1679–1683 give its positive-depth finite-projective-dimension
  extension, source label `1` (Corollary 7.13).

The depth-zero statement is precisely the version used here. It does
not require either input module to be totally reflexive. In particular
the weaker assertion that non-Gorenstein Burch rings have no nonfree
totally reflexive modules would not, by itself, justify the one-sided
eventual regular-Ext conclusion needed in this task.

For a finite-dimensional Q-algebra R, put `D=Hom_Q(-,Q)`. Applying D
to a finite-free resolution gives

    D Ext_R^i(M,R) ≅ Tor_i^R(M,DR).                      (3)

The cited depth-zero Tor theorem therefore says that two consecutive
regular-target Ext vanishings beginning in degree at least three
force M or DR to be free. If DR is free, equality of its Q-dimension
with dim R makes it free of rank one. This is exactly the Artinian
Gorenstein condition. Hence (2) holds for every non-Gorenstein
Artinian Burch ring. This conversion is an elementary application of
the cited theorem, not a claim that its printed statement uses Ext.

### Holanda–Miranda-Neto

Rafael Holanda and Cleto B. Miranda-Neto,
*Vanishing of (co)homology, freeness criteria, and the Auslander–Reiten
conjecture for Cohen–Macaulay Burch rings*, checked version
[arXiv:2212.05521v1](https://arxiv.org/abs/2212.05521v1).
Local source:

    references/items/arxiv/2212.05521v1/source/arxiv-source.tex

The relevant exact statements are:

* Lines 747–752, Proposition with source label `burchfreeness`:
  for a Cohen–Macaulay Burch ring admitting a canonical module, if N
  is maximal Cohen–Macaulay and all positive `Ext_R(M,N)` vanish,
  then M is free or N is a finite sum of copies of the canonical
  module.
* Lines 758–762, Corollary with source label `arburchcondition`
  (Corollary 4.4), directly state that over a non-Gorenstein
  Cohen–Macaulay Burch ring, vanishing of all positive
  `Ext_R(M,R)` forces a finite module M to be free. Completion
  removes the canonical-module existence issue in its proof.
* Lines 764–768, Theorem with source label `arburch` (Theorem 4.5),
  state ARC for all Cohen–Macaulay Burch rings. The proof uses the
  preceding corollary in the non-Gorenstein case and the fact that
  Gorenstein Burch rings are hypersurfaces in the other case.

Thus the general Cohen–Macaulay Burch ARC result, with exactly that
scope, is available for the literature catalog. Formula (2) retains
the stronger finite two-degree conclusion supplied by the first source
in the Artinian non-Gorenstein case.

The lookup began with the local catalog query `reference_lookup.py
Burch -v`. This found the existing papers arXiv:2603.10810v1 and
arXiv:2510.24220v1, which pointed to Dao–Kobayashi–Takahashi. Targeted
primary web discovery identified the original paper and the direct
Ext application. Both exact versions above were fetched with
`tools/fetch_arxiv.py --source-only`; no PDF extraction was needed.

## 2. The Burch witness and the minimal defining relation

Work in the regular complete local ring

    S=Q[[x,y,z,t]],       q=(x,y,z,t),
    J=(x²,y²,2xy−z^m,t²,tx,ty),
    I=J+(z^n).

The polynomial quotient (1) is Artinian local, so it agrees with this
complete-local quotient S/I. We show

    z^(n−1) ∈ (I:q),       z^n ∉ qI.                    (4)

Since `n−1≥m`, the identities

    xz^m=2x²y,      yz^m=2xy²,      tz^m=2txy

show that x,y,t annihilate z^(n−1) modulo I. Multiplication by z
gives z^n, which belongs to I. This proves the first assertion in (4).

For the second, first prove `z^n∉J`. Set

    E=Q[x,y]/(x²,y²),
    A=E[z]/(z^m−2xy).

There is a homomorphism S/J→A obtained by setting t=0. It is defined
on formal power series because x,y,z are nilpotent in A. The polynomial
`z^m−2xy` is monic, so A is free over E on

    1,z,...,z^(m−1).

As `0<n−m<m`, the element

    z^n=2xy z^(n−m)

is nonzero in this free E-module. It follows that z^n is not in J.
Now if z^n belonged to qI, there would be a coefficient a∈q such
that `(1−a)z^n∈qJ⊂J`. The coefficient 1−a is a unit in S, forcing
z^n∈J, a contradiction. Thus z^n is a minimal defining relation of I.

Finally, (4) supplies

    z^n ∈ q(I:q) \ qI,

so I is Burch by the exact source definition. Therefore S/I is a
depth-zero Burch ring.

The upper bound n<2m is used essentially: at n=2m the displayed
nonzero element in A vanishes because `(2xy)²=0`. This proof makes
no claim of Burchness at or beyond that boundary.

## 3. Non-Gorensteinness and eligibility

The [Clifford construction](2026-10-27-200322-clifford-curvature-and-tor-correction.md)
by /root/dg_realization, Sections 3 and 6, gives the vector-space
normal form, with `K_j=Q[z]/z^j`,

    R=K_n ⊕ xK_m ⊕ yK_m ⊕ tK_m,

and the four-element socle basis

    z^(n−1),  xz^(m−1),  yz^(m−1),  tz^(m−1).

We use this supplied construction with its original `proved/agent`
status, without an independent audit. It gives dim R=n+3m and
Artinian type four. Hence R is not Gorenstein. Together with Section
2 and the depth-zero primary theorem, this proves (2).

This is an all-module exclusion of the stated final rings. It does
not merely reject the particular periodic module or the particular
Tor-corrected complex that led to them. No finite Ext calculation or
parameter sampling is substituted for the source theorem.

## Canonical implications

The entire nonflat truncated curvature family satisfies ARC, with the
stronger two-degree regular-Ext freeness criterion (2). Together with
the relative complete-intersection argument for the untruncated family,
this closes every final ring in the specified Clifford construction.
The Tor-cancellation mechanism remains reusable over a changed target.

The general Cohen--Macaulay Burch ARC theorem is a literature result;
the explicit identification of this family as Burch is an agent proof.
Neither statement resolves ARC for arbitrary commutative Artinian rings.
No native algebra calculation or data output was used. The two fetched
versioned source items and their catalog entries remain in the ignored
reference workspace, with the exact locators recorded above.
