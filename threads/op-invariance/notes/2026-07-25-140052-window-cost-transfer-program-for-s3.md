Date: 2026-07-25 14:00:52 JST
Agent: claude
Type: program (unverified), with a proved prototype
Strand: covering campaign, stratum S3

# Window-cost transfer program for equivariant OP on the universal cover

Owner direction this session: pursue the covering route, using the
representation-directed case.  This note states the S3 mechanism suggested by
today's claim 137, in the generality the covering reduction needs, with
precise unverified statements and discriminators.  Nothing here is claimed as
verified beyond the prototype; the point is that S3 now has a candidate
mechanism with a *proved working instance*, which it did not have this
morning.

## What is being served

Claim 131: for standard representation-finite `A`, graded OP is equivalent to
equivariant orbit-graded OP on the universal cover `R = k(Gamma~)`, which is
locally representation-directed, with `G = pi_1(Gamma_A)` free and admissible.
Claim 133's transfer route died at its reversal step: identifying `M_S` with
a reversal of `M_Q` needs `R^op ~= R`, which happens only in the self-injective
case where OP is trivial.  Claim 132 killed the bijection-restriction and
Coxeter-transport routes.

Claim 137 (today) proved the string-cover instance of exactly the kind of
statement S3 needs — a `Z`-equivariant, orbit-graded count identity on a
locally representation-directed cover — by a mechanism that **never compares
the Q-transfer to the S-transfer**.  That evades the claim-133 blocker by
construction.

## The prototype, abstracted

Claim 137's proof has four parts:

- (P1) **Window theorem with forced entry.**  For a finite window with
  forced boundary data `alpha`, the cost-weighted sum over good sets equals
  `Lambda . w(alpha)`: a scalar (the free window value) times a universal
  cost of the entry state.  In the string case this is claim 2-FORCED.
- (P2) **Cost flag.**  The seam-state space carries the filtration by
  cost-collapse relations; its bottom is exactly the line of the cost vector
  `w`.
- (P3) **Descent.**  One lemma pushes each window transfer one flag level
  down (claim 137's F3).
- (P4) **Trace additivity.**  Around the cycle the transfer kills every
  graded piece and acts on the `w`-line by `prod Lambda`; the trace is the
  `Lambda`-product.

Equality of the Q- and S-side answers came from the *finite window theorem*
(both sides evaluate to the same free value), not from any structural map
between the two transfer operators.

## The program

Setup: `Gamma~` simply connected, locally representation-directed; first the
cyclic case `G = <g>`; `F` a fundamental domain (finite convex), seams
`Sigma_t` between `g^t F` and `g^{t+1} F`.  By claim 128(i) the per-position
closure criterion is local (only the finitely many `Y` with `Hom(Y,X) != 0`
matter), so compatibility across a seam is carried by a finite state: the
deleted-set trace on a collar of Hom-range width, possibly enriched (risk 2).

- **(WC — window cost lemma; unverified.)**  Let `B_t` be the window algebra
  between two seams — a finite representation-directed algebra.  For entry
  state `sigma` and the downstream cost functional on the exit state, the
  weighted sum over Q-good deleted sets of the window equals
  `Lambda_Q(B_t) . w_Q(sigma)`, with `Lambda_Q` independent of `sigma`.
  This is a boundary-cost strengthening of claim 124 for window algebras;
  the tools are claim 129's local row transport and claim 126's trace
  criterion (which is what a forced boundary means categorically).
- **(DF — descent flag; unverified.)**  The seam-state space carries a
  finite filtration by cost-collapse relations, bottom `Q . w_Q`, and each
  window transfer descends one level (the F3 analogue).
- **(CE — common scalar.)**  `Lambda_Q(B) = Lambda_S(B)` for every window
  algebra `B`: an OP-with-boundary-costs statement for finite
  representation-directed algebras — *this* is where the
  representation-directed case does the work, per the owner's direction.
  It is a strengthening of claim 124, not claim 124 itself.

Given WC + DF + CE on both sides: `R_Q(A;q)` and `R_S(A;q)` are traces of the
respective window transfers, each equal to its `Lambda`-product by (P4), and
the products agree by (CE).  OP follows for every standard
representation-finite `A` with cyclic `pi_1`; general free `G` needs the
multi-generator bookkeeping after the cyclic case works.

## Why the recorded obstructions do not apply

- No pointwise bijection is built (claim 132's negative half untouched;
  claims 77/93's no-rigid-mechanism constraints untouched — the mechanism is
  a filtration, not a matching).
- `M_S` is never identified with any transform of `M_Q` (claim 133's
  blocking step bypassed; each side has its own flag).
- The Coxeter packaging is not transported upstairs (claim 132's second
  negative): flags live on seam states, not in `W(Delta)`.

## Risks, honestly

1. WC may fail as stated: on branching (D/E-type) slices the boundary cost
   may not factor per position as it does for string covers.  The correct
   cost functional might be the box/harmonic weights of claim 109.
2. The seam state may need more than the deleted-set trace (regeneration
   data); locality bounds its width but not its shape.
3. CE is a genuine strengthening of claim 124; the sorting proof must be
   rerun with boundary costs, plausibly via claims 126/128/129, but this is
   unwritten mathematics.

## Discriminators, in order

- **D1** (bookkeeping): the `Z A_l` stripe reproduces claim 133's Nakayama
  calibration with flag length 1.
- **D2** (the real test): `Gamma~ = Z D_4`, `G = <tau>`.  Downstairs is
  Riedtmann type `(D_4, 1, 1)` — OP trivially true, mechanism nontrivial.
  Build the Q-side window transfer directly from the mesh-matrix criterion
  (claim 93 form: Q-good iff `M_D^{-1} >= 0`, computed by claim 129's local
  path sums — no algebra construction needed) and compute its spectrum.
  Pure `{Lambda, 0, ..., 0}` with a cost eigenvector: program lives, extract
  the flag.  Not pure: program as stated is dead; record the failure shape.
- **D3**: one proper stable subquiver of `Z D_4` with projectives upstairs
  (downstairs non-self-injective, non-string, OP known only computationally)
  — the first genuinely open configuration.

## Dictionary to claim 137

String covers of in-degree-one cycle algebras are the case where: windows =
grid trees, window theorem = claim 2-FORCED, seam state = the `P_1` subset,
costs = `c_l = q^l/[l+1]`, flag = cost-collapse relations, descent = F3.
Claim 137 is this program executed to completion there, modulo its one open
lemma.
