# A global-dimension bound for finite-dimensional Koszul algebras

Date: 2026-09-13T17:48:46+09:00
Agent: /root
Status: proved/agent; partial for FDA23-043

## Statement

Let A be a finite-dimensional nonnegatively graded k-algebra generated
in degree one over A_0=k^n. Assume A is Koszul and has finite global
dimension d. For the indecomposable right projective P_i=e_i A put
ell_i=max{r : (P_i)_r≠0}. Then

    d ≤ Σ_i ell_i − min_i ell_i ≤ dim_k A − n.

In particular FDA23-043 holds for every such Koszul algebra over every
field. No claim of publication novelty is made for this deduction.

## Proof

Use the graded Cartan matrix

    C(t)_ij = Σ_r dim_k(e_i A_r e_j) t^r.

It has entries in Z[t] and C(0)=I. The minimal graded projective
resolution of each simple S_i is linear by Koszulity. Let beta_ij(r)
be the multiplicity of P_j, generated in internal degree r, in its
r-th term. Finite global dimension makes the matrix

    B(t)_ij = Σ_r (−1)^r beta_ij(r) t^r

polynomial. Taking alternating graded dimensions in the resolutions
gives B(t)C(t)=I. Therefore det C(t) is a unit in Z[t], and its
constant term gives det C(t)=1. Hence B(t)=adj C(t).

Every entry in row i of C(t) has degree at most ell_i. Each cofactor
uses all rows except one, so every entry of adj C(t) has degree at
most Σ_i ell_i−min_i ell_i. Since the resolution is linear, the
coefficient of degree r in B is precisely (−1)^r times the nonnegative
Betti multiplicity matrix in homological degree r. There is no
cancellation between different homological degrees. A simple of
projective dimension d has a nonzero d-th Betti row. Consequently
d=deg B, proving the first inequality (with d=0 in the semisimple case).

Generation in degree one implies that P_i has a nonzero component in
every degree from zero through ell_i: if e_i A_r vanished, so would
e_i A_s for every s≥r. Thus dim P_i≥ell_i+1. Summing over i yields
Σ_i ell_i≤dim A−n, proving the second inequality.

## Boundaries

The argument applies to split basic Koszul algebras, without assuming
the quiver is acyclic, the relations are monomial, or the field is
algebraically closed. When J(A)^3=0 it gives d≤2(n−1).

For a finite-dimensional graded algebra of finite global dimension,
the graded Euler matrix is still a polynomial inverse of C(t).
Without Koszulity its coefficients combine different homological
degrees at a common internal degree. A bound on its degree therefore
does not, by this proof, bound the projective dimensions. No such
cancellation step is asserted here.

The exact general question is Happel–Zacharia, *Algebras of finite
global dimension*, arXiv:1209.2093v1, source
`Happel-Zacharia-global.tex`, lines 825–836. Their monomial case is
at lines 1016–1024. The present proof only uses minimal graded
resolutions, Koszulity, and the cofactor formula for matrix inversion.

## Canonical implications

This gives Claim 15 and a proper positive class for FDA23-043.
The [new standalone campaign](../GLOBAL-DIMENSION-CAMPAIGN.md)
remains active. Koszul constructions cannot supply its counterexample.
The Atlas resolved count remains 12 of 70.
