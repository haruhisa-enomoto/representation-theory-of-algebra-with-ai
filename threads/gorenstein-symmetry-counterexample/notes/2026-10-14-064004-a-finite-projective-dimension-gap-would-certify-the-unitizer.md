# A finite projective-dimension gap would certify the unitizer

Date: 2026-10-14T06:40:04+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: finite-dimensional algebras over a field; right modules unless
another side is displayed. No input with the required gap is constructed.

## 1. A sufficient test involving only two finite projective dimensions

Use the actual unitized annihilator from the
[trace-kernel note](2026-10-14-063036-unitized-annihilators-and-a-specified-proper-flag-candidate.md):

    R symmetric,     0≠X⊂R a right ideal,
    A=k·1_R+Ann_left,R(X),     ε:A→k.

If

    p=pd((k_ε)_A)<∞,
    q=pd(X_A)<∞,
    q>p,                                             (1)

then A is an ordinary GSC counterexample:

    id(_A A)≤q+1,       id(A_A)=∞.                    (2)

All data in this criterion are finite ordinary data. It does not require
an independent infinite projective-dimension calculation for a left module.
It does require the STRICT gap in (1), not merely that both right modules
are perfect. Neither finiteness nor the gap is currently certified for the
specified F₂(q) candidate.

## 2. Proof and a finite opposite Ext witness

The trace-kernel sequences give the first bound in (2), because
max{p,q+1}=q+1. They also give

    pd(R_A)≤p.

Take the first two short exact sequences of an injective coresolution
of X as a RIGHT R-module:

    X_0=X,
    0→X_i→J_i→X_(i+1)→0,        i=0,1.

Since R is symmetric, J_i∈add(R_R). Restriction through A⊂R preserves
these actual exact sequences, and pd((J_i)_A)≤p.

For a nonzero finite module of finite projective dimension q, minimality
of a length-q projective resolution gives

    Ext_A^q(X,A)≠0.

One can choose a map from the last projective term onto a projective
summand of A which hits its top; it cannot lie in the image of the
preceding radical differential after applying Hom_A(−,A).

Because q>p, the long exact Ext sequences in the FIRST variable give
actual dimension-shifting isomorphisms

    Ext_A^q(X,A)
      ≅Ext_A^(q+1)(X_1,A)
      ≅Ext_A^(q+2)(X_2,A).                           (3)

These are connecting maps for the restricted coresolution, not comparisons
of dimensions alone. In particular

    Ext_A^(q+2)(X_2,A)≠0.                            (4)

The module X_2 is finite and its construction uses only two finite
injective-envelope/cokernel steps over R. Thus (4) is an opposite-side
certificate one degree beyond the proved finite-side bound d=q+1.

For completeness, continuing the same coresolution gives

    pd((X_i)_A)=q+i,       i≥0.

The short exact sequences give the upper bounds, while the iterates of
(3) give the matching nonzero top Ext. Thus right regular injective
dimension is structurally infinite, and the right little finitistic
dimension is infinite as well. This is a written argument, not an inference
from nonterminating resolution prefixes.

## 3. What the criterion changes in the active construction

The specified candidate A_* over F₂(q) remains

    G=S⊕N,  J=I_S(G),  e=1-p_*,
    P=eS⊕J,  R=End_S(P),  X=Hom_S(P,G)⊂R,
    A_*=k·1_R+Ann_left,R(X),

where p_* is the distinguished upper f⊗f vertex of the recorded symmetric
source. The preceding note proves finite dimensionality and idempotency
of the augmentation ideal, not either finite projective dimension.

A useful next calculation can now seek a finite projective resolution of
k_ε, a finite projective resolution of X, and a strict inequality between
their lengths. Such a result would already supply BOTH regular assertions,
with the opposite witness (4). If both dimensions are finite but q≤p,
this criterion has not succeeded; it does not prove that this candidate
has symmetric regular dimensions. The earlier left-module detector also
remains only a sufficient alternative.

This reformulation is not recorded as a GSC resolution or as a completed
goal task. Its purpose is to replace an unspecified opposite obstruction
by a particular finite, checkable dimension gap while keeping the actual
ordinary algebra and all module actions fixed.

## Canonical implications

Strengthen the unitized-annihilator catalog entry with (1)--(4). Keep the
F₂(q) candidate open. Do not report that a finite-side bound has been
established for it; the two finite resolutions themselves remain missing.
No computation or data/ file was produced by this argument.
