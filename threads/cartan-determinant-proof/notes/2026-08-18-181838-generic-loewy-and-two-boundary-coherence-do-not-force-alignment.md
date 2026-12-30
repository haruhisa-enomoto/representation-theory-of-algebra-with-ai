# Generic Loewy and two-boundary coherence do not force the same-cut lift

Date: 2026-08-18T18:18:38+09:00

Agent: codex; Loewy spectral sequence and Nakayama countermodel supplied by
internal agent `dual_resolution`, graded-sign correction and line-overlap
countermodel supplied by internal agent `d4_cellflow`; independently audited
by internal agents `audit_loewy_countermodel`, `audit_two_boundary_sign`, and
lead codex

## Status

The three-step Loewy spectral sequence and its edge-image statement are
proved/agent.  The two ordinary-algebra countermodels are proved/agent from
their monomial chains and verified computationally over `Q` with the
repository QPA engine.  They are obstruction examples, not Cartan
counterexamples.  Claim 49 remains valid.

## 1. The Loewy spectral sequence is an exact decision procedure

In an abelian category with enough projectives and injectives, fix

```text
0 -> A -> Q -> D^r -> 0,               class alpha,
0 -> A^s -> K -> D -> 0,               class beta.     (1)
```

In a minimal uncurved `A_infinity` enhancement, the two-cell twisted Hom
complex `RHom(K,Q)` has four blocks in degree `n`:

```text
A_n=Ext^n(D,A),               B_n=Ext^n(D,D^r),
C_n=Ext^n(A^s,A),             Z_n=Ext^n(A^s,D^r).
```

Up to fixed coordinate signs, its differential is

```text
(a,b,c,z) |->
(alpha b-c beta+m_3(alpha,z,beta), z beta, alpha z, 0). (2)
```

Triangularity permits at most one `alpha` and one `beta`, so no `m_j` with
`j>=4` occurs in this particular complex.  Filter (2) by the root, edge, and
corner blocks.  Minimality gives `d_0=0`; the only nonzero spectral-sequence
differentials are

```text
d_1(z)=(z beta,alpha z),
d_1(b,c)=alpha b-c beta,                                (3)

d_2(z)=[m_3(alpha,z,beta)] in
 Ext^(n+1)(D,A)/
 (alpha Ext^n(D,D^r)+Ext^n(A^s,A) beta).               (4)
```

There are only three filtration columns, hence `E_3=E_infinity`.  If

```text
gamma_n:Ext^n(K,Q)->Ext^n(A^s,D^r)
```

is the corner edge map, then

```text
im gamma_n=ker d_2 inside ker d_1.                     (5)
```

For `n=2`, (5) is Claim 49's two-extension lifting criterion.  It also shows
that the spectral sequence packages the obstruction but supplies no
automatic alignment.

## 2. Full primitives and unique uniserial cuts need not pass `d_1`

Use right modules and left-to-right paths.  Let `N` be the cyclic Nakayama
algebra on seven vertices with right Kupisch series

```text
(5,5,6,6,6,7,6).
```

Equivalently, the irredundant monomial relations begin at vertices
`0,...,4` and have lengths `(5,5,6,6,6)`.  Over any field,

```text
dim N=41,               gldim N=9,
pd(S_0,...,S_6)=(3,5,7,9,8,1,1).                      (6)
```

In Tamaroff's canonical monomial model, the first arrow-only operation is
`m_5`, whose image is spanned by the first two relation duals.  Let

```text
q=(length-six relation beginning at vertex 2)^vee
  in Ext_N^2(S_2,S_1).
```

Then `q` is nonzero modulo the earliest relation image.  The unique displayed
uniserial cut positions give the same length-two module

```text
Q=I_5/rad^2 I_5,              K=rad^4 P_4,
top(Q)=top(K)=S_1,            soc(Q)=soc(K)=S_2.       (7)
```

The two extension classes are nonzero scalar multiples of
`u=a_1^vee in Ext^1(S_1,S_2)` and may be normalized to `alpha=beta=u`.
Nevertheless the two unique AP(3) overlap chains give

```text
alpha q !=0 in Ext^3(S_2,S_2),
q beta  !=0 in Ext^3(S_1,S_1),                         (8)
```

with both target spaces one-dimensional.  Thus `q` dies at (3), despite
finite global dimension, complete one-sided primitives, finite simple and
bimodule resolutions, repeated endpoints, and the unique displayed
uniserial cut positions.  Passing to `N^op` gives the campaign's left-module
convention.

This does not refute a rank-two global-dimension-four alignment theorem.  It
proves that the rank, top degree, or determinant-negative identities must be
used before the Toda differential is even relevant.

## 3. The characteristic-zero `2=0` boundary obstruction was a sign artifact

For unsuspended operations `m_s` of degree `2-s`, evaluating the usual
Stasheff tensor identity on homogeneous elements contributes the Koszul
factor from the graded tensor map.  Written as ordinary value substitution,
the sign is

```text
(-1)^(r+st+(2-s)(|x_1|+...+|x_r|)).                   (9)
```

The earlier economical sparse calculation used only `(-1)^(r+st)` and
therefore produced spurious coefficients `-2`.

An actual characteristic-zero algebra detects the error.  Let `A=kQ/I` for
the line quiver

```text
0 -a0-> 1 -a1-> ... -a8-> 9
```

and the monomial antichain

```text
I=(a0a1a2, a1a2a3a4a5a6a7, a6a7a8).                 (10)
```

Its non-arrow Anick chains are exactly the three relations, the two pairwise
overlaps `a0...a7`, `a1...a8`, and the triple overlap `a0...a8`.  Hence, over
any field,

```text
dim A=41,                  gldim A=4,                  (11)
```

and the unitriangular Cartan matrix has determinant one.  QPA over `Q`
independently gives the right-simple projective dimensions

```text
(4,3,1,1,1,1,2,1,1,0);
```

in the thread's left convention they are
`(0,1,1,2,1,1,1,1,3,4)`.

Tamaroff's canonical operations include the cubic outer relations, the
delayed length-seven relation, two `m_6` edge decompositions, the binary top
diamond, and one `m_5` corner decomposition.  Thus (10) realizes the
earliest/delayed top-sandwich pattern with a genuinely minimal delayed
relation.  Substitution with (9) satisfies every Stasheff identity over `Q`.
Suppressing the graded-tensor factor yields exactly three residual
coefficients `-2`.

Consequently no generic characteristic-zero contradiction can use only the
two boundary signs, first radical bidegree, minimal-relation independence,
`d^2=0`, and complete resolution exactness.  Any surviving argument must use
additional rank-two same-cut incidence data.

## 4. Verification and consequence

Run

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  tools/research_preflight.py --profile qpa

UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-proof/verify-loewy-primary-countermodel.py

UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-proof/verify-two-boundary-line-overlap-algebra.py

UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-proof/verify-two-boundary-line-overlap-stasheff.py
```

The QPA binding used the source-faithful Rust port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The first verifier checks the
Nakayama chains and QPA dimension/global dimension.  Its cut-module
calculation is the direct uniserial proof (7), and its Yoneda products use
the exact chain transitions plus Tamaroff's theorem.  The line-algebra
verifier checks all right simple resolutions; the separate Stasheff verifier
exhausts the identities after the audited canonical operation list is
supplied.

The exact remaining proof target is therefore narrower than generic
bimodule coherence: in the rank-two determinant-negative `D=4` branch, prove
that one nonzero delayed class lies in the edge image (5) for the same maximal
adapted right/left cuts.  Neither unfiltered Loewy exactness nor a universal
characteristic-zero sign supplies it.

## Sources

- Pedro Tamaroff, *Minimal models for monomial algebras*,
  arXiv:1804.01435v3, source lines 1959--1968 and 2039--2065.
- Lu--Palmieri--Wu--Zhang, *A-infinity structure on Ext-algebras*,
  arXiv:math/0606144v1, source lines 646--700.

## Canonical implications

- Claim 49's Toda criterion is the complete three-step Loewy edge test, but
  the filtration supplies none of its three vanishings automatically.
- Full one-sided primitives, unique displayed uniserial cut positions, and
  generic complete bimodule exactness do not force same-cut alignment.
- The economical characteristic-zero `2=0` mechanism is refuted and must not
  be used.
