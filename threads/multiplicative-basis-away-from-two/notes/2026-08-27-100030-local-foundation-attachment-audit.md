# Local foundation attachment audit

Date: 2026-08-27T10:00:30+09:00
Agent: codex
Status: proved/agent; exact attachment audit passed

## Scope

This note checks the first two replacement rows of `ROADMAP.md` against the
successful characteristic-not-two selector in
`normalization-form-refactor`:

1. Claims 1, 9, and 11 must replace the endpoint ideal-chain and port
   consequences previously obtained from Jans; and
2. Claim 2 must replace the sole Bongartz--Gabriel two-object corollary used
   while proving that an order-two fold parameter is the base loop.

The audit concerns exact hypotheses and downstream strength.  It does not
audit zero detection, the contour reductions, or the finite diamond
certificates.

## 1. Endpoint chains without Jans

### 1.1 Primitive corners and endpoint subbimodules

Claim 1 proves the required structure directly from representation-finiteness.
The proof has four elementary steps.

1. The modules `A/I` have dimension at most `dim_k A`, and their annihilators
   recover the ideals `I`.  Finite representation type and Krull--Schmidt
   therefore imply that `A` has only finitely many two-sided ideals.
2. For a primitive idempotent `e`, induction along the corner is fully
   faithful.  Thus `eAe` is representation-finite.  If its radical had
   two-dimensional top, the projective line of nonsplit self-extensions of
   its unique simple would give infinitely many indecomposables.  Hence its
   radical has one generator and

   ```text
   eAe≅k[t]/(t^N).
   ```

3. An endpoint subbimodule `N⊆e_yAe_x` is recovered as the `(y,x)` component
   of `ANA`.  Hence there are only finitely many such subbimodules.  They are
   modules over the commutative local algebra
   `e_yAe_y⊗(e_xAe_x)^op`.  Two incomparable submodules would produce a
   projective line of diagonal simple submodules in their sum modulo their
   intersection.  Therefore the endpoint subbimodules form a chain.
4. The top of a nonzero endpoint bimodule is one-dimensional.  A top
   generator `μ` generates under both endpoint actions, and one of the two
   endpoint radical parameters generates the effective local algebra.  Thus
   one endpoint action alone generates the whole Hom-space.

These are exactly the two facts imported from Jans in the old endpoint-port
proof: one radical parameter at each primitive corner and one controlling
endpoint for every nonzero full Hom generator.  The current proof actually
gives the slightly stronger chain statement for all endpoint subbimodules,
which is used by ray cancellation and by coefficient projections later.

### 1.2 Ray calculus and radical layers

Claim 9 takes the chain structure and identifies the ray of a nonzero
morphism `f` with the top layer

```text
U(f)∖R(f).
```

Leading-layer multiplication is independent of representatives.  The two
one-sided nonvanishing implications in its associativity proof show that the
ray product is associative.  A nonidentity middle endoray lies in the middle
radical and therefore lowers a nonzero product strictly; this is the
cancellation statement used throughout the selector.

Every radical power is itself an endpoint subbimodule.  It is consequently a
terminal segment of the same ray-layer chain.  Thus any ray transversal is a
vector-space basis and its intersection with every radical power is a basis
of that power.  This is precisely the elementary basis and radical-layer
input used in the final assembly; no later normalization theorem is hidden in
it.

### 1.3 Port transport

Claim 11 proves all pathwise consequences used by the old Claim 13.

- A controlling endpoint contains all unit freedom of one ray.
- A bitransit morphism identifies the two effective endpoint quotients.
- A one-way transport has a positive leading exponent, and exponents multiply
  under nonzero composition.
- A nonzero closed transport returning to one radical layer is unramified and
  every edge on it is bitransit.
- A minimal trapped path interval has one one-way edge, a bitransit chain, and
  one oppositely oriented one-way edge; after contraction, all representative
  freedom is one binary sandwich.
- On a tree, unit choices propagate from one root, while repeated occurrence
  of one port is the only source of an integer coefficient such as `2`.

The warning in Claim 11 about a moving presentation ideal does not restrict
this attachment.  The successful selector uses only literal same-ray changes
of specified arrows and exact path calculations; it does not infer a global
legal gauge from the pathwise Fox derivative.  Claim 11 is used only for the
transport statements just listed.

### 1.4 Convention guard

Claim 1 writes `e_yAe_x` in the ordinary algebra convention, so it is the
space of morphisms `x→y`.  Claims 9 and 11 write categorical products from
left to right.  Under this translation, the algebraic action

```text
e_yAe_y · f · e_xAe_x
```

is the categorical target and source action on `f:x→y`, respectively.  The
terms “source-controlled” and “target-controlled” in the current notes agree
after this translation.  No proof step reverses a ramification exponent or a
port orientation.

## 2. The folded-corner corollary without Bongartz--Gabriel

The old selector uses Bongartz--Gabriel items 14 and 14bis at exactly one
place.  In the crossed alternative while proving that the fold parameter is
the base loop, take the full two-object corner `C` on the fold base `x` and a
nonbase cycle vertex `y`, and put `D=rad C(y,y)`.  The required conclusion is

```text
(C D C)(x,x)=0.                                         (2.1)
```

Claim 2 proves exactly `(2.1)`.  Its hypotheses attach as follows.

- The fold relations give the base corner `k[r]/(r^4)` with `r^3≠0`.
- In the two-object corner, `r` is a relative loop.  A factorization through
  the omitted parameter vertex is not a categorical-radical factorization in
  `C`, while the common-cut exclusion forbids a factorization through `y`.
- Cutting the simple competing cycle at `y` gives relative arrows in both
  directions between `x` and `y`.
- An idempotent corner of a representation-finite algebra is
  representation-finite by fully faithful corner induction.

The proof of Claim 2 has an intrinsic dichotomy.  If the nonbase radical
parameter is a second relative loop, the radical-square-zero quotient has two
loops and two cross arrows and admits an explicit one-parameter family of
pairwise nonisomorphic indecomposables.  Otherwise that parameter factors
through the base.  Every return from `x` through the nonbase radical then has
two radical factors on each side, lies in `(r^2)(r^2)`, and vanishes because
`r^4=0`.  This yields `(2.1)` in every characteristic.

The subsequent nilpotent-absorption argument is already reconstructed in
Claim 56: quotienting by the ideal generated by `D` preserves the full base
corner and turns a surviving cross morphism into an equality `h=d^m h` with
`m>0`, contradicting nilpotence.  Thus Claim 2 replaces the exact local
classification use rather than a weaker neighboring statement.

## 3. Audit verdict

The attachment passes.

- Jans is removed from the dependency closure by Claim 1; Claims 9 and 11
  supply all ray-calculus and port-transport consequences used later.
- Claim 2 supplies exactly the sole Bongartz--Gabriel corollary used by the
  successful fold-base argument, and Claim 56 already contains its downstream
  application.
- The only exposition repair required in the final consolidation is to state
  the algebra/categorical composition translation once, before defining
  source and target ports.

No stronger ideal classification or two-object classification is needed.

## Canonical implications

- Mark the Jans and Bongartz--Gabriel replacement rows as attachment-audited.
- Consolidate Claims 1 and 9 into the paper's local ray-structure package,
  followed by Claim 11 as the port-transport lemma.
- Begin the next replacement audit with simultaneous zero detection and its
  deep-contour corollary.
