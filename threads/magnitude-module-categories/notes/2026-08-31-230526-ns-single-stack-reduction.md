# (NS) reduces to a single length-two stack

Date: 2026-08-31T23:05:26+09:00

Agent: Claude (Fable 5)

## Scope and status

This note closes the all-lift case of `(NS)` (Claim 89) by an
elementary irreducibility observation, so that `(NS)` can fail only in
one completely explicit configuration: the doubly monochromatic stack
around a length-two module, with both monochromatic meshes
three-middle.  It then develops the stack's rigid local structure and
isolates the one remaining global gap.  All statements except the
final orbit discussion are `proved/agent`.  Notation follows the
reduction and case-collapse notes: `eps: 0 -> A -> B_1 + B_2 + B_3 ->
X -> 0` almost split, `b_3: B_3 -> X` monic, `C = coker(b_3)` simple,
`delta` the assumed all-epic mesh ending at `C`, `q: X -> C`.

WITHDRAWN IN PART (2026-08-31, late evening): Theorem 2 and
Corollary 3 depend on the case-collapse note's Proposition 1 and on
the unproven exhaustiveness of the lift/factor dichotomy, both
invalidated by the false-dichotomy withdrawal
([`2026-08-31-235613-false-dichotomy-withdrawal.md`](2026-08-31-235613-false-dichotomy-withdrawal.md)).
`(NS)` is NOT reduced to the length-two stack.  Proposition 1 below
(a lift is an isomorphism) is elementary and stands; Lemmas 4-7
survive as conditional statements about the stack configuration.

## 1. The all-lift case is vacuous

**Proposition 1.**  If `d_l = q t_l` for some arm `d_l` of `delta` and
some `t_l: D_l -> X`, then `t_l` is an isomorphism.

*Proof.*  `d_l` is irreducible and `d_l = q t_l`.  So `t_l` is a split
monomorphism or `q` is a split epimorphism.  A split epimorphism
`q: X -> C` with indecomposable `X` would be an isomorphism, but
`ker q = B_3 != 0`.  A split monomorphism `t_l: D_l -> X` into the
indecomposable `X` is an isomorphism.  ∎

Combined with Proposition 1 of the case-collapse note (`q = d_l v_l`
forces `D_l ~ X` with the arm sequence isomorphic to `zeta`), both
sides of the V.5.6 dichotomy now force the same conclusion, with no
case distinction and for either value of `alpha_C`:

**Theorem 2.**  If `(NS)` fails at `b_3`, then `q` is irreducible.
The all-lift rigidity of the reduction note concerned an empty case
and is superseded.

With the case-collapse note this pins the entire failure locus:

**Corollary 3.**  `(NS)` holds at every three-middle mesh whose end
has length different from two.  A failure forces: `length(X) = 2`
uniserial with simple socle `S := B_3` and simple top `C`; `q` and
`b_3` irreducible; the mesh `delta` ending at `C` all-epic
three-middle with middles `X, D_2, D_3`; the mesh `mu` starting at `S`
all-monic three-middle with middles `X, W_2, W_3`; and `eps` of type
`(0,1)` with middles `tau C, B_2, S` and all maps except `b_3` epic.

## 2. Splitting facts and the stability table

**Lemma 4.**  An irreducible epimorphism never lands in a projective
(it would split), and an irreducible monomorphism never leaves an
injective.  Consequently, in the stack: `X, S, C, tau C, B_2, D_2,
D_3` are nonprojective, `tau^(-1)S, W_2, W_3` are nonprojective as
translates, and `X, S, C, tau C, A, W_2, W_3` are noninjective (`C`
via the monic arrow `C -> tau^(-1)X` out of a simple; `tau C` and `A`
as `DTr`-images).  In particular `X, S, C, tau C` all survive in the
stable quiver.

**Lemma 5.**  The middles of the mesh `xi` ending at `tau^(-1)X`
contain `C` and `tau^(-1)S`.  A third middle exists if and only if
`B_2` is noninjective (then it is `tau^(-1)B_2`) or an injective
module admits an irreducible map from `X`; the cap `alpha <= 3` allows
at most one of these.  When `alpha(tau^(-1)X) = 2`,

```text
0 -> X -> C + tau^(-1)S -> tau^(-1)X -> 0
```

has mixed type `(1,1)` and `length(tau^(-1)X) = length(W_2) +
length(W_3)`, and its two smoothing pairs sit consistently with the
extremality and minimality facts (the minimal epi occurrence `q` of
charge `S` directly below `tau^(-1)S ->> tau^(-1)X`; the `mu`-arm
occurrence of `g_1` directly above `C -> tau^(-1)X`).

*Proof.*  Out-arrows of `X` are the middles of the mesh starting at
`X`; `q` and `g_1` are among them.  Any further noninjective
out-neighbour `Y` gives `tau Y` an in-arrow into `X`, so `tau Y` is a
middle of `eps`: `tau Y = tau C` and `tau Y = S` return the known two,
and `tau Y = B_2` gives `Y = tau^(-1)B_2`, defined exactly when `B_2`
is noninjective.  Lengths from exactness; kinds from the two-middle
kernel/cokernel diagonal.  ∎

**Lemma 6.**  The mesh `rho` ending at `tau C` has exactly the three
middles `A, tau D_2, tau D_3`, pairwise nonisomorphic; so
`alpha(tau C) = 3` as well.

*Proof.*  The mesh starting at `tau C` is `delta`, so the
out-neighbours of `tau C` are exactly `X, D_2, D_3`, all
nonprojective; hence `A = tau X`, `tau D_2`, `tau D_3` all carry
arrows into `tau C` and are middles of `rho`.  They are pairwise
nonisomorphic because `X, D_2, D_3` are (squarefreeness) and `tau` is
injective on nonprojectives.  The cap `alpha <= 3` leaves no room for
further middles.  ∎

**Lemma 7.**  At `delta`, the upper kernels are forced small:

```text
ker(e_2) = nonsplit extension of D_3 by S,
ker(e_3) = nonsplit extension of D_2 by S,
```

both indecomposable (kernels of irreducible epimorphisms), and dually
at `mu` the lower cokernels are `coker(g_2) =` nonsplit extension of
`C` by `W_3`, `coker(g_3)` of `C` by `W_2`, both indecomposable.
Claim 56 supplies the sequences and the lengths match exactly.

## 3. The remaining global gap

The stack survives every local test this campaign owns: Hom-count
balances close, all smoothing directions and extremality claims are
mutually consistent, and the three-middle structure propagates
(`alpha(X) = alpha(C) = alpha(tau^(-1)S) = alpha(tau C) = 3`).  What
remains is genuinely global.  Two observations frame it:

1. Degrees: if the stable meshes of `C` and of `tau^(-1)S` are full
   (no injective `D_l`, no projective `W_j`), both sit on
   degree-three tree vertices.  Over an unfolded `Z Delta`-embedded
   component the unique branch vertex would carry both, and `X` would
   have two out-arrows into a single column — impossible, since a
   `Z Delta` vertex has exactly one out-arrow toward each adjacent
   tree vertex.  The gaps here are the possible injective `D_l` and
   projective `W_j` middles, which deflate the stable degrees.
2. Foldings: quotients `Z Delta / G` with `G` containing a diagram
   automorphism admit two arrows into one folded orbit, so the
   unfolded argument does not extend as stated.  Terminal categories
   do contain cyclic arrow-translation orbits (the corpus tracks
   them), so `tau`-periodic material cannot be excluded wholesale;
   any completion along this route must either engage the folded
   quotients directly or replace the orbit argument.

A micro-probe over incidence 5+6 shows the degree gap is real, not
hypothetical: injective middles of all-epic meshes are the norm (85
of 207 two-middle and 18 of 28 three-middle all-epic meshes have
every middle injective; 97 and 10 have some), while projective
middles of all-epic meshes and injective middles of all-monic meshes
never occur — exactly the two splitting lemmas.  So the stable
degrees of `C` and `tau^(-1)S` genuinely deflate in real terminal
categories, and the stack exclusion cannot lean on full stable
meshes.

The sub-case `C ~ S` is largely closed inside the same frame: there
`A` is a middle of `delta`, arrows run both ways between `A` and
`tau C` (both stable: an epimorphism onto a projective splits), and
an unfolded two-cycle forces `tau`-invariance of the orbit, hence
`tau`-periodicity of the whole component and `tau X ~ X`, impossible
against `length(tau X) >= 7` versus `length(X) = 2`.  The folded
realizations remain with the same status as gap 2.

## Canonical implications

- Update Claim 89: `(NS)` holds at every three-middle mesh with end
  length different from two; the all-lift case is vacuous; the sole
  surviving failure mode is the fully explicit doubly monochromatic
  stack.
- The remaining work on the stack is global: close the
  injective-middle/projective-middle degree gaps and the folded
  periodic scenarios.  Local module-theoretic tests alone appear
  insufficient — the stack passes every Hom-count and order-position
  consistency check this campaign owns.
