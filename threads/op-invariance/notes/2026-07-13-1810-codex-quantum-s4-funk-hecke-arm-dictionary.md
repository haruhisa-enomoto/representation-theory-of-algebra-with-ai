Date: 2026-07-13 18:10 JST
Agent: codex
Type: proof

# The four-arm factor is an exact quantum-`S^4` Funk--Hecke multiplier

## 0. Outcome

The arm factor in the corrected equioriented four-arm conjecture,

```text
F_x(k)=[x+1]![x+4]!/([x+1-k]![x+4+k]!)
      =Gauss(x+1,k)_q/Gauss(x+4+k,k)_q,                 (0.1)
```

is not merely reminiscent of a spherical multiplier.  It is exactly the
normalized multiplier of an explicit zonal kernel in the quantum
Funk--Hecke theorem for the quantum four-sphere.

More precisely, put `M=x+1`.  On Coulembier's quantum sphere of vector
dimension `5`, let `<X|Y>^(l)` denote his generalized inner-product power
and set

```text
z_M=(q^2-q+1)q^(-M-2),

K_M(X,Y)=sum_(l=0)^M Gauss(M,l)_q q^(binom(l,2)) z_M^l
                         <X|Y>^(l).                    (0.2)
```

If `lambda_(M,k)` is the scalar by which this kernel acts on the
degree-`k` quantum harmonics, then

```text
lambda_(M,k)/lambda_(M,0)
 =Gauss(M,k)_q/Gauss(M+k+3,k)_q
 =F_(M-1)(k).                                           (0.3)
```

I prove `(0.3)` below.  This settles the **spectral arm side** of the
proposed `C_2`/sphere dictionary.  It does not yet identify the normalized
ORT four-cycle with the corresponding spherical trace.  That remaining
identification is essentially as strong as the unproved four-arm formula
and is stated precisely in Section 5.

## 1. Source and conventions

Kevin Coulembier, *The Fourier Transform on Quantum Euclidean Space*,
arXiv:1105.0585v2, is locally available as

```text
references/items/arxiv/1105.0585v2/source/sigma11-047.tex.             (1.1)
```

The needed source locations are:

```text
lines 151--193    one-sided q-number, q-factorial, and q-Gamma conventions;
lines 340--378    quantum norm, Laplacian, and mu=1+q^(2-m);
lines 711--737    invariant quantum-sphere integral;
lines 1110--1132  harmonic inner product and generalized powers;
lines 1133--1148  quantum Funk--Hecke theorem and its multiplier.       (1.2)
```

Coulembier assumes `0<q<1` for the analytic theory and uses

```text
[u]_q=(q^u-1)/(q-1).                                    (1.3)
```

All formulas below are rational identities and hence continue formally
away from their poles.  This `q` is a quantum-space deformation parameter.
The OP variable is initially a kept-set grading.  Formula `(0.3)` proves
that the two formal variables have the same arm multiplier after
identification; it does **not** by itself construct a weight-preserving map
between the two models.

For background on the harmonic modules themselves, N. Z. Iorgov and
A. U. Klimyk, *Harmonics on the Quantum Euclidean Space Related to the
Quantum Orthogonal Group*, arXiv:math/0302119v1, is locally available as

```text
references/items/arxiv/math-0302119v1/source/0302119.tex.               (1.4)
```

Its PBW basis is at lines 190--200, the squared quantum radius at lines
371--388, and the Fischer decomposition and harmonic dimension at lines
473--514.

## 2. Coulembier's multiplier in dimension five

Let `Omega_q=2 Gamma_(q^2)(1/2)^5`, a factor independent of `k,l`.
Specializing Coulembier's Theorem 9 to vector dimension `m=5` gives

```text
alpha_(k,l)
 =Omega_q [l]_q!/
   (mu^l [j]_(q^2)! Gamma_(q^2)(k+j+5/2)),              (2.1)

l=k+2j,  j>=0,
mu=1+q^(-3),                                             (2.2)
```

and `alpha_(k,l)=0` if `l<k` or `l-k` is odd.  Therefore `(0.2)` acts on
degree `k` by

```text
lambda_(M,k)=sum_(l=0)^M A_(M,l) alpha_(k,l),            (2.3)

A_(M,l)=Gauss(M,l)_q q^(binom(l,2)) z_M^l.              (2.4)
```

The normalization in `(0.2)` is forced by the simple cancellation

```text
z_M/mu=q^(1-M)/(1+q),                                   (2.5)
```

because

```text
1+q^(-3)=(q+1)(q^2-q+1)/q^3.                           (2.6)
```

## 3. Proof of the multiplier identity

Write `Q=q^2`, `n=M-k`, and use

```text
[r]_q!=(q;q)_r/(1-q)^r,
Gamma_Q(5/2+s)=Gamma_Q(5/2)(q^5;Q)_s/(1-Q)^s.           (3.1)
```

Substituting `l=k+2j` in `(2.3)`, using
`Gauss(M,l)[l]!=[M]!/[M-l]!`, and applying `(2.5)`, all powers of
`1+q` cancel.  One obtains

```text
lambda_(M,k)
 =C_q (q;q)_M q^(binom(k,2)+(1-M)k)
    /((q^5;Q)_k (q;q)_n)
   * _2phi_1(q^(-n),q^(1-n); q^(5+2k); Q,Q),            (3.2)

C_q=Omega_q/Gamma_Q(5/2).                               (3.3)
```

For completeness, the elementary conversion behind `(3.2)` is

```text
1/(q;q)_(n-2j)
 =(q^(-n);Q)_j(q^(1-n);Q)_j
   q^(2jn-j(2j-1))/(q;q)_n.                             (3.4)
```

The remaining series terminates.  The terminating `q`-Chu--Vandermonde
identity, in base `Q`, is

```text
_2phi_1(Q^(-s),b;c;Q,Q)
 =b^s (c/b;Q)_s/(c;Q)_s.                               (3.5)
```

If `n=2s`, `(3.5)` gives

```text
_2phi_1(q^(-n),q^(1-n);q^(5+2k);Q,Q)
 =q^(s(1-2s))
   (Q^(k+s+2);Q)_s/(q^(5+2k);Q)_s.                     (3.6)
```

If `n=2s+1`, it gives

```text
_2phi_1(q^(-n),q^(1-n);q^(5+2k);Q,Q)
 =q^(-s(2s+1))
   (Q^(k+s+3);Q)_s/(q^(5+2k);Q)_s.                     (3.7)
```

Insert `(3.6)` or `(3.7)` into `(3.2)`, do the same for `k=0`, and
cancel the even and odd Pochhammer factors.  In both parity cases the
quotient is

```text
lambda_(M,k)/lambda_(M,0)
 =(q;q)_M(q;q)_(M+3)/
   ((q;q)_(M-k)(q;q)_(M+k+3))
 =Gauss(M,k)_q/Gauss(M+k+3,k)_q.                        (3.8)
```

This proves `(0.3)`.

There is also an exact rational regression check:

```text
experiments/op-invariance/quantum_s4_funk_hecke_arm_probe.py
data/op-invariance/quantum_s4_funk_hecke_arm_probe.json
results/op-invariance/quantum_s4_funk_hecke_arm_probe.md.               (3.9)
```

It checks every `0<=k<=M<=9` at
`q in {1/2,2/3,3/2,2}`.  The first two values lie in Coulembier's analytic
range; the latter two test the formal rational continuation.

## 4. Classical limit and the central `C_2` weight

As `q->1`, `z_M->1`, the generalized inner-product powers become ordinary
powers, and `(0.2)` becomes

```text
K_M(u,v)=(1+<u,v>)^M on S^4.                            (4.1)
```

Formula `(3.8)` becomes the usual Funk--Hecke eigenvalue

```text
M(M-1)...(M-k+1)/((M+4)(M+5)...(M+k+3)).                (4.2)
```

The multiplicity in the four-arm conjecture is

```text
d_k(q)=[2k+3]/[3] Gauss(k+2,2)_q
      =Gauss(k+4,4)_q-q^4 Gauss(k+2,4)_q.               (4.3)
```

There is a precise harmonic meaning for `(4.3)`.  In the Iorgov--Klimyk
PBW algebra for vector dimension five, give the ordered coordinates the
auxiliary degrees `0,1,2,3,4`.  The degree-`k` polynomial piece then has
Hilbert series `Gauss(k+4,4)_q`.  Every summand of the squared radius has
auxiliary degree `4`, so their Fischer decomposition

```text
A_k=H_k direct-sum Q A_(k-2)                            (4.4)
```

gives exactly `(4.3)`.  This uses `q` as an auxiliary character variable;
it is not a claim made verbatim in that paper.

Equivalently, put `t=q^(1/2)` and let

```text
<r>_t=(t^r-t^(-r))/(t-t^(-1)).                          (4.5)
```

The symmetric quantum dimension of the type-`C_2`/`B_2` harmonic module
of highest weight `k omega_1` is

```text
qdim_t(H_k)=<k+1>_t<k+2>_t<2k+3>_t/(<2>_t<3>_t),        (4.6)
```

and one-sided versus symmetric `q`-numbers give

```text
d_k(q)=q^(2k) qdim_t(H_k).                              (4.7)
```

Hence the full central magnitude in the corrected candidate satisfies

```text
q^((5k^2+11k)/2)d_k(q)
 =q^((5/2)k(k+3)) qdim_t(H_k).                          (4.8)
```

Here `k(k+3)` is the spherical Laplace/Casimir eigenvalue on `S^4`.
Thus the conjectural normalized profile can be written spectrally as an
antipodal sign `(-1)^k`, a Casimir twist `q^(5k(k+3)/2)`, the `C_2`
quantum dimension, and four proven arm multipliers `(0.3)`.

This is an exact algebraic rewriting of the conjectural series, not yet a
construction of its trace inside the ORT model.  Notice also the parameter
convention: Coulembier's arm kernel uses deformation parameter `q`, while
the symmetric dimension in `(4.6)` is written at `t=sqrt(q)`.  A genuine
braided trace must account for this square-root convention rather than
silently conflate the two.

## 5. Relation to Grassmann/Radon methods and the exact missing bridge

Marco--Parcet, *Laplacian operators and Radon transforms on Grassmann
graphs*, arXiv:math/0404019v2, supplies the correct proof pattern:

```text
references/items/arxiv/math-0404019v2/source/Grassmann.tex
  lines 1503--1519  normalization by a leading coefficient,
  lines 1521--1546  orthogonal channels and composition law,
  lines 1680--1713  trace/Plancherel normalization,
  lines 1720--1750  Radon transforms and channel decomposition,
  lines 1805--1818  weighted adjoint and reversal.                      (5.1)
```

Their literal Grassmann kernel is not yet the ORT kernel.  In particular:

1. their `q` counts points over a finite field, Coulembier's `q` deforms a
   quantum space, and the OP `q` grades kept indecomposables;
2. Marco--Parcet's multiplicity is a fixed-ambient Grassmann difference
   `Gauss(n,k)-Gauss(n,k-1)`, whereas `(4.3)` is the unbounded rank-one
   `C_2` harmonic character;
3. the ORT boundary states have no presently constructed transitive group
   action or distance statistic making their restriction kernel a
   Marco--Parcet intertwiner.

The failed pre-`k=3` coefficient was dangerously close to a fixed
Grassmann multiplicity.  The exact `(2,2,2,2)` test refuted it.  Thus the
Grassmann paper should be used for its normalization, orthogonality,
composition, and weighted-adjoint techniques, not by forcing the false
six-channel dictionary back into the problem.

The smallest remaining theorem that would complete the four-arm proof is
now concrete:

> Construct a graded transform from the ORT boundary tensor network to
> `direct-sum_(k>=0) H_k` which sends an equioriented tail of length `x`
> to the quantum Funk--Hecke operator `K_(x+1)`, and sends the ORT closure
> pairing to the antipodal Casimir-twisted `q`-trace with channel weight
> `(-1)^k q^(5k(k+3)/2) qdim_(sqrt(q))(H_k)`.

The arm eigenvalue part of this statement is proved in Sections 2--3.
The trace/pairing identification is open.  Without an independent
construction it is equivalent to the candidate four-arm formula, so it
must not be recorded as a reduction that proves OP.

Two plausible ways to attack the bridge are:

- identify type-`A` ORT restriction with a weighted `0`-Hecke/Iwahori
  conditional expectation and then take its spherical `C_2` corner;
- prove directly that tail extension satisfies the same intertwining and
  weighted-adjoint recurrence as `(0.2)`, with the minimal ORT square
  fixing the Casimir-twisted trace normalization.

The first route is more faithful to Marco--Parcet's method; the second may
be computationally easier.

## Proposed ledger changes

- None without owner instruction.
- Preserve as a proved auxiliary lemma that the candidate one-arm factor
  `F_x(k)` is exactly the normalized multiplier of the explicit
  quantum-`S^4` Funk--Hecke kernel `(0.2)`.
- Preserve the `C_2` quantum-dimension/Casimir rewriting `(4.8)` as an
  exact algebraic identity.
- Keep the ORT-to-twisted-trace identification open; it is the remaining
  substantive bridge, not a proved reduction of OP.
