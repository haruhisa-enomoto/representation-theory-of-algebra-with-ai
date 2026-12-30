Date: 2026-07-16T15:03:19+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# THEOREM P: no projective-injective summand in a base-case fake trace

Lemma shape A of `2026-07-16-150059` is now a proved theorem, uniform
over all representation-finite algebras.

## Statement

Let Lambda be representation-finite, Y indecomposable, and
T = P + T'' (direct sum) with P projective-INJECTIVE, Y not iso P.
If T <=_Hom Y and dvec T = dvec Y, then no such configuration exists —
i.e. the fake trace of a base-case violation contains NO
projective-injective direct summand.

## Proof

By Zwara's representation-finite theorem, T <=_Hom Y with equal
dimension vectors gives a degeneration: there is an exact sequence

    0 -> Z ->(iota) Z + Y ->(pi) P + T'' -> 0.

STEP 1 (projectivity strip).  q := pr_P . pi : Z + Y ->> P splits, so
Z + Y = P + X0 with X0 = ker q, and iota(Z) <= X0 (since pi.iota = 0).
pi restricts to X0 ->> T'' with kernel iota(Z):

    0 -> Z -> X0 -> T'' -> 0,     X0 iso (Z + Y) minus one P.

Krull-Schmidt on Z + Y iso P + X0 forces P | Z (P | Y would give
Y iso P).  Write Z = P + Z', so X0 iso Z' + Y and the sequence reads

    0 -> P + Z' -> Z' + Y -> T'' -> 0.

STEP 2 (injectivity strip).  iota restricted to the P-summand is a
mono P -> Z' + Y; P is injective, so it SPLITS: Z' + Y = iota(P) + V,
V iso Z' + Y minus one P.  Krull-Schmidt forces P | Z' (again P not
iso Y); write Z' = P + Z''.  Quotienting by iota(P):

    0 -> Z' -> V -> T'' -> 0,  i.e.  0 -> P + Z'' -> Z'' + Y -> T'' -> 0

— the SAME shape with the Z-side strictly smaller.  Infinite descent
against dim Z < infinity.  QED.

(Both strips are exact-sequence surgery: kernels/quotients identified
by Krull-Schmidt and the nine-lemma-free direct computations above;
no minimality of the sequence is needed.)

## Corollaries

1. **Self-injective algebras**: every projective is projective-
   injective, so in the base case supp(u) lies entirely in the STABLE
   part.  A connected self-injective RFS algebra has ONE stable
   component, so the whole trace mass lives ON the violation's
   component: the folded analysis with source chi_Y - U-bar, U-bar
   supported on the folded graph, is the COMPLETE picture — U > 0
   is not a separate sector, and it is a finite computation per family
   (positivity bounds U-bar through C-bar^{-1} > 0).
2. **D_{3m} family, general m, s**: the residue survivors with a
   projective in the trace (the (i,4)-type and mixed (i,3)-type of
   note 151304) are dead UNIFORMLY.  What remains of the family is
   pure-stable traces = Lemma B (mouth-trace Schur block).
3. The k[x]/x^2 escape (H_EE = [2]) is the theorem's boundary case
   seen numerically: End(P) >= 2 was the arithmetic shadow of this
   module-theoretic impossibility.

## Proposed ledger changes

- Record THEOREM P at proved/agent (statement + proof above); U > 0
  sectors over self-injective algebras collapse into the folded
  finite computations; D_{3m} general-m closure now needs only
  Lemma B + the folded U-bar sweep.
