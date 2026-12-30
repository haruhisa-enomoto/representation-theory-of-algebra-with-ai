# An ordinary Cherednik fusion bimodule

Date: 2026-10-19T19:10:51+09:00
Agent: /root

Status: `verified-computationally` over Q for the finite algebra, bimodule,
projective-dimension bounds and four Tor calculations below. The formulas
give a complete finite construction; the formal consequences of the checked
identities have `proved/agent` evidence. No independent audit or owner check
has been performed. The resulting extension has dimension 352, so it does
not meet the below-336 goal. An all-m lowering identity is not asserted.

## The base and the dual action

Use the 32-dimensional graded algebra E from the
[Cherednik base note](2026-10-19-152252-cherednik-base-and-lowering-obstruction.md).
Write its generators as X,Y,C,H,sigma. In particular

```text
X²=Y²=C²=0,
XY+YX=XC+CX=YC+CY=XH+HX=YH+HY=0,
CH+HC=-2 sigma YX,     H²=YX.
```

The involution sigma anticommutes with X,Y and commutes with C,H. The
normal form is Lambda(X,Y,C) crossed with <sigma>, together with a copy
of that space times H. All products below use the stored QPA traversal
convention.

Take four levels 0,1,2,3, each with positive and negative parity vertices.
For this construction degree-one arrows go **up** one level, and the
relations are those of E in every available degree-two window. Call the
result Gamma. It has dimension 64 and global dimension three. The level
orientation is specified here separately from the earlier downward-window
experiments. All modules below are right modules unless a left action is
explicitly indicated.

Let S=diag(1,-1,1). The following assignments define a unital graded
homomorphism Phi:E -> Mat_3(E):

```text
Phi(sigma) = diag(sigma,-sigma,sigma),

Phi(X) = [ X          0       0 ]
         [ -2 sigma C -X      0 ]
         [ 0         -2 sigma C  X ],

Phi(Y) = [ Y     sigma C       0 ]
         [ 0       -Y    -sigma C ]
         [ 0        0          Y ],

Phi(C) = diag(C,-C,C),

Phi(H) = [ H+sigma C     X           0 ]
         [ -2Y       H-2 sigma C     X ]
         [ 0             2Y    H+sigma C ].
```

Define a degree-minus-one Phi-derivation delta by delta(sigma)=0 and

```text
delta(X) = [ 0          0          0 ]
           [ -2 sigma  0          0 ]
           [ 0        -2 sigma    0 ],

delta(Y) = [ 0    sigma      0 ]
           [ 0      0    -sigma ]
           [ 0      0        0 ],

delta(C) = diag(0,-2,0),
delta(H) = diag(1+sigma, 1-2 sigma, 1+sigma),

delta(ab)=delta(a)Phi(b)+(-1)^deg(a) Phi(a)delta(b).
```

The verifier checks all twenty parity-resolved quadratic relations for
both Phi and delta, as well as their idempotent support. The projections
of these global matrices to an individual arrow a are Phi(e_source)Phi(a)
and Phi(e_source)delta(a). This matters: ignoring the change of parity on
the middle matrix coordinate gives incorrect matrices.

These maps were obtained from the
[strict three-copy coefficient action](2026-10-19-164006-strict-cherednik-fusion-lowering.md).
The finite construction below uses their checked identities directly.
It does not assert that the noninjective universal matrix in that note
is a projective presentation.

## A finite projective presentation

For a parity alpha, put alpha_j=(-1)^j alpha, j=0,1,2. Let P_(i,alpha)
be the right projective at that vertex of Gamma. For each left vertex
(i,alpha), define

```text
F_(i,alpha) = direct_sum_(j=0)^2
              (P_(i-1,alpha_j) direct_sum P_(i,alpha_j)),
```

omitting the first summands when i=0. Denote their generators by w_j and
b_j respectively. For every normal-form basis path a in
e_alpha E_(4-i) e_beta and every j, take a copy of P_(3,beta_j).
Their direct sum is Q_(i,alpha). Its generator indexed by (a,j) maps to

```text
partial(a,j) = sum_k w_k Phi(a)_(k,j)
               - sum_k b_k delta(a)_(k,j).
```

The w terms are omitted at i=0. Entries of Phi(a) are placed starting at
level i-1, and entries of delta(a) starting at level i, so both outputs
end at level three. These are maps of right Gamma-projectives. The
verifier constructs every map and checks injectivity. Define
J_(i,alpha)=coker partial_(i,alpha).

For a base arrow x:(i-1,alpha)->(i,beta), define a right Gamma-linear map
F_(i,beta) -> F_(i-1,alpha) on generators by

```text
x w_j = -sum_k w_k Phi(x)_(k,j) + sum_k b_k delta(x)_(k,j),
x b_j =  sum_k b_k Phi(x)_(k,j).
```

Again omit nonexistent w generators. The Phi and delta identities make
the image of partial stable under these maps. The verifier checks this
for all 24 arrows, descends the maps to the cokernels, and checks every
base relation on the descended maps. Thus the direct sum of the eight
rows J_(i,alpha) is an ordinary Gamma-Gamma bimodule J.

The row dimensions are:

| Level | dim F, for each parity | dim Q, for each parity | dim J, for each parity |
| --- | ---: | ---: | ---: |
| 0 | 45 | 3 | 42 |
| 1 | 78 | 12 | 66 |
| 2 | 48 | 18 | 30 |
| 3 | 18 | 12 | 6 |

Consequently dim J=288 and dim(Gamma semidirect J)=352. Here the extension
has multiplication (g,j)(g',j')=(gg',gj'+jg'), so J²=0. Its right
projective dimension over Gamma is at most one by the displayed
projective presentations.

Its left projective dimension is also at most one. The verifier constructs
the eight right modules D(J e_v) and checks Ext²(S,D(J e_v))=0 for every
simple right Gamma-module S and every v. Minimal injective resolutions
detect injective dimension on simples, so each D(J e_v) has injective
dimension at most one. Dualizing gives the stated left bound. In
particular Tor_d^Gamma(M,J)=0 for every right module M and d>=2.

## Four lowering calculations

Use the positive coefficient family at level zero, with generators g_j
of parity (-1)^j, 0<=j<=2m, and relations

```text
g_j H + ((2m+1)/2) g_j C + g_(j+1) X
       - [j-(2m+1)(j mod 2)] g_(j-1) Y = 0.
```

Missing generators are zero. Call the cokernel N_m. The ordered vertices
are 0+,0-,1+,1-,2+,2-,3+,3-. Its dimension vector is

```text
(m+1,m, 3m+1,3m+2, 3m+1,3m+2, m+1,m).
```

For m=0,1,2,3, QPA verifies pd_Gamma N_m=3 and the following actual module
identities, including the output arrow actions:

```text
Tor_0(N_0,J)=Tor_1(N_0,J)=0;
Tor_0(N_m,J) ~= Tor_1(N_m,J) ~= N_(m-1),    1<=m<=3.
```

Each asserted isomorphism is supplied by the unique Hom-basis map, checked
to be invertible. This is stronger than equality of dimension vectors.
The computation uses D Tor_d(N,J)e_v = Ext^d(N,D(J e_v)) and dualizes
the maps induced by right multiplication on J. It checks degrees zero
through three explicitly; the global left-pd bound handles all higher
degrees.

These four checks do not prove the all-m lowering formula. The coefficient
calculation in the earlier strict-model note suggests such a formula, but
identifying the finite presentation's tensor differential with that
coefficient calculation for every m still needs an argument.

## Canonical implications

There is now an explicit ordinary finite bimodule with the required
lowering in four checked instances; the construction is no longer only
a coefficient complex or a quadratic-window guess. Its size remains too
large: over this 64-dimensional base the target requires dim J<=271,
whereas this J has dimension 288.

The next task is a smaller realization or a justified reduction preserving
unbounded finite pd. The smaller polynomial complex in the
[homotopy-action note](2026-10-19-152941-polynomial-cherednik-lowering.md)
remains another possible starting point. The single-parity restriction
obstruction still applies to the current family.

Disposable probes are in `.research-scratch/openai-homological-counterexample-audit/below336/`:
`probe_fusion352_quotients.py`, `probe_fusion352_pair_quotients.py`,
`probe_fusion_quotient_tor.py`, and `probe_fusion352_smaller_bases.py`.
They include quotient candidates and unsuccessful base reductions, but
are not part of this certificate and establish no smaller witness.

The [computation manifest](../../../results/openai-homological-counterexample-audit/cherednik-fusion-finite-bimodule.md)
records the reproducible construction and exact scope. The best established
little-FDC counterexample dimension remains 336.
