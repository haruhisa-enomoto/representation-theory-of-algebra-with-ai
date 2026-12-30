# Yoneda, cyclic, and interpolation boundaries

Date: 2026-07-23T22:40:58+09:00
Agent: codex; literature boundary found by internal agent `literature_audit`,
interpolation example found by internal agent `sign_attack`, and arguments
audited by lead codex
Status: mixed; exact statuses are stated below

## Subsequent correction

The positive-real zero-free route described as viable in the original
checkpoint is refuted by the fiber-product ADR family recorded in
[`2026-07-23-230926-radical-cyclic-cancellation-boundary.md`](2026-07-23-230926-radical-cyclic-cancellation-boundary.md):
a finite-global-dimension member has two zeros in `(0,1)`. The necessary
implication proved below--negative determinant forces a positive root and
cyclic cancellation--remains valid. What survives is an orientation/parity
problem, not zero-freeness.

Throughout, `A` is a split-basic finite-dimensional algebra, `J=rad A`, and
`S=A/J`. Rows of the Cartan matrix are indexed by simples and columns by their
indecomposable projective covers.

## The ordinary Yoneda criterion

Put

```text
Y(A) = Ext_A^*(S,S)
```

with its ordinary Yoneda product and Ext grading.

**Proved/literature.** If `A` has finite global dimension and the ordinary
algebra `Y(A)` has finite global dimension, then

```text
det C(A)=1.
```

This is the case `e=1` of Paquette--Ingalls, *Homological behavior of
idempotent subalgebras and Ext algebras*, Proposition at
`references/items/arxiv/1703.08725v2/source/arxiv-source.tex`, lines
411--425. The source uses right modules; apply it to `A^op` under the
thread's left-module convention, noting that transpose preserves the Cartan
determinant. In matrix terms, the alternating evaluation at `-1` of the
graded Cartan matrix of `Y(A)` is the Euler matrix of `A`, up to this
transpose. Wilson's theorem makes the graded determinant of `Y(A)`
identically one when `Y(A)` has finite global dimension.

Consequently, every counterexample to the Cartan determinant conjecture must
have

```text
gldim Y(A) = infinity.
```

This does not reduce the full conjecture by itself. The same source explicitly
notes that finite global dimension of `A` need not imply finite global
dimension of `Y(A)` (lines 247--249). The derived endomorphism algebra
`RHom_A(S,S)`, or equivalently the minimal `A_infinity` structure on
`Ext_A^*(S,S)`, retains higher operations discarded by the ordinary Yoneda
product. A successful Yoneda proof must use those higher operations to recover
an orientation statement; ordinary-ring global dimension is a false bridge.

## A radical-graded cyclic obstruction

Let

```text
B = gr_J A = direct_sum_{p>=0} J^p/J^(p+1)
```

and let

```text
C_J(t) = sum_{p>=0} C_p t^p,       D_A(t)=det C_J(t),
```

where `(C_p)_(ij)` is the multiplicity of simple `i` in radical layer `p`
of projective `j`. Then

```text
D_A(0)=1,        D_A(1)=det C(A).
```

**Proved/agent.** Suppose `D_A` has a zero and let `R` be the minimum modulus
of its complex zeros. If `R<1`, then the graded relative-cyclic Euler series

```text
chi_B(t) = chi(HC_*(B,J(B)))(t)
```

has radius of convergence exactly `R`. Equivalently, if
`chi_B(t)=sum_n a_n t^n`, then

```text
limsup_(n->infinity) |a_n|^(1/n) = 1/R > 1.
```

Indeed, Igusa's formula in characteristic zero is

```text
chi_B(t)
  = sum_(m>=1) c_m log D_A(t^m),
       c_m = sum_(d|m) mu(d)/d.
```

The `m=1` summand is `log D_A(t)`, whose radius is `R`. The sum over
`m>=2` is analytic on `|t|<sqrt(R)`: on compact subdisks, the finitely many
initial terms are analytic and the tail converges normally because
`log D_A(t^m)=O(t^m)` and `|c_m|` has at most divisor growth. Since
`R<sqrt(R)`, the latter sum cannot cancel a nearest logarithmic singularity.
The Cauchy--Hadamard formula gives the displayed coefficient growth.

Igusa's formula is stated in Bergh--Madsen, *Hochschild homology and global
dimension*, at
`references/items/arxiv/0803.3550v1/source/arxiv-source.tex`, lines 268--335.
Its hypotheses match `B`: the field has characteristic zero and
`B_0=A/J` is a product of copies of the field.

If `det C(A)=-1`, continuity on the real interval gives a zero of `D_A(t)`
in `(0,1)`. Thus every characteristic-zero counterexample would have the
exponential cyclic-Euler behavior above.

There is also a convergent spectral sequence obtained by filtering every
relative cyclic tensor by its total `J`-adic order across all tensor factors:

```text
HC_*(B,J(B))  ==>  HC_*(A,J).
```

For each total cyclic degree this filtration is finite, and its associated
graded mixed complex is the relative cyclic complex of `(B,J(B))`. A theorem
essentially due to Goodwillie says that, in characteristic zero,

```text
gldim A < infinity  =>  HC_*(A,J)=0.
```

The exact statement is recorded by Igusa--Zacharia at
`references/derived/text/igusa-zacharia-cyclic-monomial.txt`, lines 82--88.
Therefore a counterexample would force an exponentially large Euler signal
on the associated-graded page that is killed completely by later
radical-filtration differentials.

This is an orientation-sensitive necessary condition, not a contradiction:
finite global dimension makes the spectral-sequence target vanish but does
not currently bound the cancellations on its associated-graded page.

## Straight-line Cartan interpolation is false

The superficially simpler strengthening

```text
det((1-t)I+tC(A)) > 0  for 0<=t<=1
```

fails even at global dimension three.

Over any field, let `A=kQ/I`, using right-to-left path composition, where
there are two arrows of each type

```text
a_i: 1 -> 2,       b_j: 2 -> 3,       c_l: 3 -> 1
```

and all `b_j a_i` and `c_l b_j` vanish. The four paths `a_i c_l` are
the only surviving paths of length two and `J^3=0`. For the left projectives
`P_i=Ae_i`,

```text
rad P_1 = S_2^2,       rad P_2 = S_3^2,       rad P_3 = P_1^2.
```

Hence the projective dimensions of `(S_3,S_2,S_1)` are `(1,2,3)`, so
`gldim A=3`. Its Cartan matrix in the thread convention is

```text
       [1 0 2]
C(A) = [2 1 4],
       [0 2 1]
```

and direct expansion gives

```text
det((1-t)I+tC(A))
  = 8t^3-8t^2+1
  = (2t-1)(4t^2-2t-1).
```

It has the two roots

```text
t=1/2,        t=(1+sqrt(5))/4
```

in `(0,1)`. Thus the ordinary straight segment from `I` to `C(A)` loses the
homological layer information and cannot control orientation.

This algebra was located as a degree-zero generalized Green algebra in
Orlov's construction. The twisting rule and generalized Green smoothness
appear in
`references/items/arxiv/2305.19799v2/source/arxiv-source.tex`, lines
1027--1034 and 1506--1516, but the finite-global-dimension assertion above
has been checked directly from the displayed projectives.

In contrast, its radical-graded Cartan matrix is

```text
         [ 1    0    2t ]
C_J(t) = [ 2t   1   4t^2],
         [ 0    2t   1  ],
```

and `D_A(t)=1`. More generally, Fuller--Zimmermann-Huisgen prove
`D_A(t)=1` for finite-global-dimension algebras with `J^3=0` and for left
serial algebras. Their general theorem requires the additional
Cartan-filtered hypothesis; see
`references/derived/text/fuller-huisgen-zimmermann-gnc-cartan-1986.txt`,
lines 587--602.

## Canonical implications

- Ordinary Cartan interpolation is refuted as a proof route.
- Radical-layer zero-freeness would imply the conjecture but is false in
  general: the later fiber-product ADR family has two zeros in `(0,1)`.
  The cited Cartan-filtered classes remain valid positive special cases.
- A negative determinant would force exponential relative-cyclic Euler growth
  on `gr_J A` together with total cancellation in the filtered cyclic
  spectral sequence. Later examples show that such cancellation itself
  occurs; the surviving target is its crossing parity or determinant
  orientation, potentially through the minimal `A_infinity` Yoneda algebra.
