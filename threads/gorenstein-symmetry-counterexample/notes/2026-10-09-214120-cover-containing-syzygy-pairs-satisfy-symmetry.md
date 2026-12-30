# Cover-containing nonadjacent syzygy pairs satisfy Gorenstein symmetry

Date: 2026-10-09T21:41:20+09:00
Agent: /root/cotilting_construction

Constructing agent: /root/cotilting_construction, 2026-10-09.
Status: proved/agent; not independently audited or owner-checked.

Let S be a finite-dimensional symmetric algebra and M an indecomposable
nonprojective projective-free module satisfying Ext_S^n(M,M)=0 for every
n>0. Let P_i be its minimal projective-resolution terms. Fix d≥2 and a
finite projective module P satisfying

    P_0,...,P_(d−1)∈add(P).

Set L=Omega^d M, G=P⊕M⊕L, R=End_S(G)^op, and H=Hom_S(G,−).
Then R satisfies Gorenstein symmetry. The theorem does not claim that
either regular injective dimension is finite.

## A finite projective resolution of an actual injective

The actual injective module at the M vertex is I_M=D Hom_S(M,G). By applying symmetry on projectives to a two-term projective
presentation of M, one obtains

    0→H(Omega²M)→H(P_1)→H(P_0)→I_M→0.              (1)

For 2≤j<d, applying H to
0→Omega^(j+1)M→P_j→Omega^j M→0 is exact also on the right. Its obstruction
is

    Ext_S^1(G,Omega^(j+1)M)
      = stableHom(M,Omega^jM)
        ⊕ stableHom(Omega^dM,Omega^jM).

The first summand vanishes for j≥2 by symmetric stable Serre duality and
positive selforthogonality. The second is Ext_S^(d−j)(M,M)=0, since j<d.
Thus (1) extends to the exact sequence

    0→H(L)→H(P_(d−1))→...→H(P_0)→I_M→0.          (2)

All displayed H-terms are projective. Hence pd_R I_M≤d. The original
maps are radical maps between summands of G, so this is minimal and the
projective dimension is exactly d; the upper bound alone is enough below.

## A tilting module with almost all new projectives injective

Write Q=H(P), E=H(M), and J=I_M. Applying Hom_R(−,H(X)) to (2), where
X∈add(P⊕M), identifies the resulting complex with the beginning of
Hom_S(P_bullet,X), ending in Hom_S(Omega^dM,X). Total regular-Ext
vanishing against projective X, and selforthogonality for X=M, give

    Ext_R^n(J,Q⊕E)=0  for every n>0.

The modules Q⊕E are projective and J is injective, so all remaining
positive self-Ext groups of

    T=Q⊕E⊕J

also vanish. The module T has finite projective dimension. After basic
reduction it contains all but one indecomposable R-projective, and one
indecomposable nonprojective summand J. The almost-complete partial-tilting
lemma of Chen--Koenig, arXiv:1506.03337v1, source/arxiv-source.tex
lines524--565, makes T a classical tilting module. Put B=End_R(T)^op.
Thus B and R are derived equivalent.

Each indecomposable summand Q_i of Q is projective-injective over R,
with Nakayama image itself, by symmetry of S. Therefore

    Hom_R(T,Q_i) ≅ D Hom_R(Q_i,T)

is a projective-injective B-module. Moreover J=nu_R(E), since E is the
indecomposable projective at M and J its associated injective. Consequently

    Hom_R(T,J) ≅ D Hom_R(E,T)

is also projective-injective over B. The summands Q_i and J account for
all but one indecomposable projective of B. They also account for all but
one injective type. The remaining projective, at E, need not be injective;
no selfinjectivity of End_S(M) has been assumed.

## The one-complement argument finishes the symmetry claim

For any basic finite-dimensional algebra B with all but at most one
indecomposable projective-injective type, assume its right regular module
has finite injective dimension. Then the left module DB has finite
projective dimension and is selforthogonal. It consists of all but one
projective type together with at most one nonprojective indecomposable
injective. The same almost-complete partial-tilting lemma makes DB tilting.
Its finite coresolution of the left regular module has injective terms,
so the left regular injective dimension is finite as well. Apply the
argument to B^op for the converse. Hence B satisfies Gorenstein symmetry.

Derived equivalence preserves finiteness of each regular injective
dimension, so R satisfies it too. This completes the argument for every
d≥2 in the stated cover-containing range.

## Exact scope for the current rational source

The exploratory E Betti prefix in the renewed session scratch shows
the following source-specific scope; these counts are not needed for
the general theorem above:

- d=2 requires upper ef,fe,ff and lower ff; sixteen of the256 projective
  subsets contain these four vertices.
- d=3 additionally requires upper ee and lower ef,fe; only the resulting
  seven-vertex subset and the full subset contain all required terms.
- d≥4 requires all eight vertices already in the first four source terms.

The remaining proper subsets, which omit at least one required cover
summand, are not covered by this theorem. There is no claim that their
omitted H(P_i) are projective or have finite projective dimension. In
particular the d=2 lower-p-only algebra of dimension4168 and the algebra
of dimension2704 with no projective source summand remain outside it.

This is a structural exclusion as a GSC target, not a finite-side
certificate or a claim of two infinite regular dimensions for every ring
in the theorem.
