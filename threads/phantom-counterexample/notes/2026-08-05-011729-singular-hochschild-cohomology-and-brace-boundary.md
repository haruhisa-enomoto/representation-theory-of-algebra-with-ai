# Singular Hochschild cohomology and the exact brace boundary

Date: 2026-08-05T01:17:29+09:00
Agent: codex

## Status and scope

The KLS algebra cannot refute Keller's singular-Hochschild conjecture at the
level of graded algebras: Keller's theorem already identifies the two graded
cohomology algebras for every finite-dimensional complex algebra.  The
conjectural content is a lift of that canonical comparison to the homotopy
category of `B_infinity`-algebras.

For the KLS singularity category, the graded algebra on the categorical side
can nevertheless be calculated explicitly enough to expose the exact first
brace test.  Its Hochschild cohomology has dimension `1732` in every integer
degree, despite its Hochschild homology being zero.  Thus Hochschild-homology
invisibility does not extend to Hochschild cohomology.  This is a reduction
and obstruction, not a counterexample and not campaign completion.

## 1. What Keller proved and what remains conjectural

Let `A` be the finite-dimensional complex KLS algebra and write

```text
S = D_sg(A).
```

Because `A/rad(A)` is separable over `C`, Keller's canonical map is an
isomorphism of graded algebras:

```text
Phi: HH_sg^*(A)  ~=  HH^*(S_dg).                              (1)
```

Keller proves (1) in arXiv:1809.05121v10, `arxiv-source.tex` lines
322--342.  His conjecture is that this particular comparison lifts to an
isomorphism in `Ho(B_infinity)`; see lines 371--380.  Chen--Li--Wang state
the finite-dimensional version, with their opposite/left convention, at
arXiv:2007.06895v3, `Chen-Li-Wang-2021.tex` lines 3069--3099.

Accordingly, neither vanishing nor a discrepancy of graded dimensions can
produce a KLS counterexample to Keller's conjecture.  A failure must occur in
the Gerstenhaber brackets or higher brace operations.

## 2. Hochschild cohomology of the odd Laurent algebra

Put

```text
U = C[t,t^{-1}],        |t|=1,        dt=0,
```

as an associative graded Laurent algebra, not a graded-commutative algebra.
This convention is explicit in KLS, arXiv:2608.00177v1, `draft6.tex` lines
1747--1753.

There is a two-cell semifree resolution of the diagonal `U` over `U^e`.  If

```text
x=t tensor 1,      y=1 tensor t^op,
```

then `yx=-xy`; take a new generator `e` of degree zero and set

```text
de=x-y.
```

The augmentation sends the free degree-zero generator to `1 in U`.  The skew
Laurent normal form shows that multiplication by `x-y` is injective and that
the cokernel is the diagonal module, so this is a resolution.

After applying `Hom_{U^e}(-,U)`, the differential on the homogeneous element
`t^n` is, up to a harmless global sign,

```text
t^n |-> (1-(-1)^n)t^{n+1}.                                  (2)
```

The even classes therefore come from the first cell and the odd classes from
the dual of `e`.  With

```text
z=t^2,                       |z|=2,
eta=t partial_t,             |eta|=1,
```

the cup product and graded commutativity give

```text
HH^*(U) ~= C[z,z^{-1}] tensor Exterior(eta).                  (3)
```

In particular, `HH^n(U)` is one-dimensional for every `n in Z`.  The Euler
derivation representative also gives the Gerstenhaber bracket

```text
[eta,z]=2z.                                                   (4)
```

The degrees in (3) are total Hochschild degrees: `z` is represented by the
internal-degree-two zero-cochain `t^2`, while `eta` is an internal-degree-zero
one-cochain.

## 3. The constant dimension 1732

KLS prove the dg Morita equivalence

```text
S ~=_Morita Perf(P tensor U)                                  (5)
```

at arXiv:2608.00177v1, `draft6.tex` lines 1189--1212.  Here `P` is Krah's
universal phantom.  Both `P` and `U` are homologically smooth: the first is
an admissible component of a smooth projective surface, and the second has
the two-cell diagonal resolution above.  The tensor product of their perfect
diagonals therefore gives the cochain Künneth isomorphism

```text
HH^*(P tensor U) ~= HH^*(P) tensor HH^*(U)                    (6)
```

as graded algebras.  Equivalently, choose KLS's classical generator of `P`
and use Morita invariance of Hochschild cochains; the generator model is at
`draft6.tex` lines 1227--1233.

Krah records

```text
dim HH^i(P) = (1,0,12,446,853,420)       for i=0,...,5,
HH^i(P)=0                                for i>=6,
```

at arXiv:2304.01269v2, `phantom_on_rat_surface.tex` lines
512--522.  There is no hidden negative part.  Krah computes height four, and
Kuznetsov's height theorem identifies `HH^k(X)->HH^k(P)` for `k<=2`; see
arXiv:1211.4693v2, `arxiv-source.tex` lines 1943--1975.  HKR gives
`HH^k(X)=0` for `k<0` (lines 1600--1622).

Combining this finite support with the one-dimensional group in every degree
of (3), for each `n in Z` one obtains

```text
dim HH^n(S)
 = sum_i dim HH^i(P)
 = 1+0+12+446+853+420
 = 1732.                                                       (7)
```

By Keller's theorem (1), the same exact statement holds on the ordinary
algebra side:

```text
dim HH_sg^n(A)=1732              for every n in Z.             (8)
```

This contrasts sharply with KLS's proved
`HH_*(S)=0`: the periodized phantom is homologically invisible but has large,
two-sided-infinite Hochschild cohomology.

## 4. The first decisive Keller test

Let

```text
z_tilde   = Phi^{-1}(1_P tensor z),
eta_tilde = Phi^{-1}(1_P tensor eta).
```

Any `B_infinity` lift of Keller's canonical comparison must preserve the
Gerstenhaber bracket.  With the fixed side convention, (4) therefore forces

```text
[eta_tilde,z_tilde]_sg = 2 z_tilde.                           (9)
```

A mismatch in (9) would refute Keller's original natural-lift conjecture for
the KLS algebra.  Agreement is only necessary, not sufficient: all higher
braces would still have to match.  For formulations asking merely for the
existence of some unspecified `B_infinity` isomorphism, rather than a lift of
`Phi`, a mismatch for these named preimages alone would require an additional
rigidity argument.

The missing chain-level map is exactly Keller's general obstruction.  His
graded proof passes through derived complexes whose intermediate adjoint
functor need not preserve cofibrant objects, so it does not automatically
transport braces; see arXiv:1809.05121v10, `arxiv-source.tex` lines 794--817.
Chen--Li--Wang construct brace-compatible colimit models for radical-square-
zero algebras, but their preservation results cover one-point
(co)extensions and singular equivalences with level, not KLS's quotient by a
partial-resolution block; compare arXiv:2007.06895v3,
`Chen-Li-Wang-2021.tex` lines 3102--3117 and KLS `draft6.tex` lines
1847--1984.

Thus the next exact computation would be the singular bracket on the two
canonical classes in (9), using a brace-compatible lift through the KLS dg
quotient.  It is a large cochain-level project with no present failure
mechanism.  Absent such a mechanism, Keller's conjecture is a low-expectation
campaign target.

## Canonical implications

- Record the exact constant dimension `1732` for both sides of Keller's
  graded comparison in every integer degree.
- Do not infer Hochschild-cohomology invisibility from the vanishing of
  Hochschild homology or other additive invariants.
- Replace the vague Keller target by the concrete bracket test (9), while
  recognizing that its agreement would not prove the conjecture.
- Do not apply Chen--Li--Wang's invariance theorem to the KLS partial-
  resolution quotient without proving its bimodules give a singular
  equivalence with level.
