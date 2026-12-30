# Rectangular Segre coefficient certificate

Date: 2026-10-28
Agent: /root
Status: verified-computationally over Q, with the precise finite scope below.

The calculation constructs the rank-four module W belonging to the
extension row (b,c,d) in the first remaining coefficient size (p,q)=(1,3).
It computes its entire double dual, endomorphism module, and the cross
Hom modules needed to handle arbitrary mixtures with the earlier inputs.
These are finitely presented module computations over a ring of dimension
three, not an Artinian truncation or a finite-resolution vanishing guess.

Run from the repository root:

```text
uv run python experiments/commutative-auslander-reiten/rectangular_segre_coefficients.py
```

The runner executes
[the native Macaulay2 program](../../experiments/commutative-auslander-reiten/rectangular_segre_coefficients.m2)
and fails unless every assertion completes. The successful backend is
Macaulay2 1.26.06 over QQ, using the installed `Depth` and
`AnalyzeSheafOnP1` packages. Modules use column presentations; all six
ring variables have degree one, W has seven degree-zero generators,
and its three presentation relations have degree one.

Local, ignored outputs:

- `data/commutative-auslander-reiten/rectangular-segre-coefficients.json`
- `data/commutative-auslander-reiten/rectangular-segre-coefficients.log`

The JSON records the backend version, UTC run time, exact program path,
scope, presentations, degree lists, Hilbert series and checked assertions.
The log preserves the complete native output. The tracked deterministic
program and the expected facts below allow regeneration without these
local files.

The ring is S=Q[a,b,c,d,e,f]/J, where

    J=(ae-bd, af-cd, bf-ce,
       a^3+b^3+c^3, a^2d+b^2e+c^2f,
       ad^2+be^2+cf^2, d^3+e^3+f^3).

Set I=(a,e). The module W is the cokernel of the injective matrix

    [ -e   0   0 ]
    [  a   0   0 ]
    [  0  -e   0 ]
    [  0   a   0 ]
    [  0   0  -e ]
    [  0   0   a ]
    [  b   c   d ].

Write H=W** and K=N**, where N is the earlier module with presentation
(-e,a,cf)^t and generator degrees 1,1,0. The native checks establish:

- S has dimension three and depth two; a,e is regular.
- The common zero of b,c,d on Spec(S/I) has dimension zero.
- W has depth one; evaluation W->H is injective; H has depth two.
- H has thirteen minimal generators of degree zero and three of degree one.
- Ann(H/W)=(a,e,cf), so IH is contained in W.
- End(H) has no negative degrees, and its degree-zero space is exactly Q·id.
- Hom(K,H) has no negative degrees. Hom(H,K) and Hom(H,S) have all
  generators in strictly positive degrees, so their degree-zero spaces vanish.
- Hom(W,I) has no component below degree one.
- Ext_S^1(W,I) has six minimal generators of degree zero and a
  six-dimensional degree-zero component, with no negative components.

The [mathematical note](../../threads/commutative-auslander-reiten/notes/2026-10-28-022908-rectangular-segre-modules-and-one-way-hull-maps.md)
uses these full Hom calculations to exclude every rigid ARC action on
S^p direct_sum I^q direct_sum N^r direct_sum W^s, with arbitrary
multiplicities and ungraded actions in characteristic zero. That
unrestricted statement is a proof argument, not the finite scope of
this certificate. This calculation neither proves ARC for all modules
over the final gluing ring nor excludes all rectangular extension rows.
