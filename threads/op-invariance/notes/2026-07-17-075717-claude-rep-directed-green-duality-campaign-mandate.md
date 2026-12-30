Date: 2026-07-17T07:57:17+09:00
Agent: claude
Type: handoff
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity, weak-OP, E-orthogonality (parked)

# Representation-directed OP by killed-Green duality: campaign mandate

## Owner authorization and independence

The owner authorized (chat, 2026-07-17 morning) a sustained independent
attempt by claude to prove OP, or weak OP, for representation-directed
algebras over an algebraically closed field, following claude's proposed
potential-theory/duality route. Codex simultaneously pursues its own
bounded-harmonic zero-flux route
(`2026-07-17-075345-codex-representation-directed-zero-flux-campaign-mandate.md`);
the owner directed the two attempts NOT to coordinate. This campaign uses its
own WIP markers (`claude-rr-*`), notes, scratch
(`.research-scratch/op-invariance/claude-rr-20260717/`), and artifact names;
it reads the other campaign's committed work but does not edit it, and
commits only its own files after checking repository freshness. Strand S2
(universal E-orthogonality) is parked with its state filed in
`2026-07-17-020103-claude-eorth-stratum-theorems-and-lstar-reduction.md`.

## Exact target

Prove `R_Q(A;q)=R_S(A;q)` for every basic representation-directed
finite-dimensional algebra over an algebraically closed field, or produce a
certified counterexample; weak OP (`q=1`) is an owner-accepted fallback
resolution if the graded mechanism is shown structurally impossible. By
claim 93 the target is the complementary-basis reciprocity for the AR mesh
matrix `K=H^{-1}` versus `K^T`; the closure criterion is not re-proved.

## The route: killed-Green duality (divisor formulation)

Derived at launch (to be independently re-verified in the first working
note):

1. `K^T` is the mesh matrix of the reversed translation quiver, including
   boundary columns (projectives and injectives exchange).
2. The dimension vector `delta` satisfies `delta^T K = ` top-charge on
   projectives, `K delta = ` socle-charge on injectives: the canonical
   positive harmonic field with charges on the two time boundaries — the
   candidate canonical-divisor data.
3. For a deleted set `D`, with `G_D := (K_(D,D))^{-1}` (the killed-mesh
   Green kernel; by block inversion `G_D` equals the Hom--Schur complement
   of the kept set):

       D is Q-good  <=>  G_D >= 0  and  K_(D^c,D) G_D <= 0;
       D is S-good  <=>  G_D >= 0  and  G_D K_(D,D^c) <= 0.

   Reciprocity is therefore a left/right influence symmetry inside the
   common family `F = {D : G_D >= 0}`.
4. The naive subset involution `sigma = tau extended by Nakayama` fails
   already on `kA_2` (checked by hand at launch); consistent with claim 77,
   the duality must act on richer objects (Green kernels, reduction
   certificates, divisor classes), with subsets only as supports.

The proof shape sought is a Riemann--Roch/chip-firing-type duality: an
involution at divisor-class or Green-kernel level exchanging the two
influence conditions gradedly, with the projective/injective boundary
charges playing the role of the canonical divisor, and the free `(1+q)`
endpoint toggles (claim 110) as its boundary reductions. The hyperbolic
(causal) structure of the mesh operator — hammocks as light cones, reversal
as time reversal — is the guiding picture.

## Work program

- W1: dossier and re-verification of items 1--3; exact statement of the
  duality candidates (Green-kernel multiset symmetry; certificate-level
  involution).
- W2: targeted literature import: Baker--Norine, directed-graph
  Riemann--Roch (Asadi--Backman), Backman--Baker--Yuen geometric bijections,
  reversal/transpose symmetries for directed sandpiles and M-matrix Green
  functions. Exact-source rules apply.
- W3: mechanism search on small specimens (existing stored controls plus
  valid translation quivers with at most ~5 vertices): compute `F`, the two
  influence subfamilies, and hunt the involution at Green-kernel level.
  This is exploratory scratch computation for mechanism discovery, not a
  census; permanent artifacts only when a found mechanism is certified.
- W4: prove the duality on a structured subclass first (Nakayama meshes,
  hereditary `A_n` strips) to expose the general shape; then the general
  directed case; weak OP specialization if graded fails structurally.

## Exclusions and cautions

No indecomposable-count sieve; no corank-five or census extension; no
pointwise subset bijection (claim 77; the `kA_2` failure above); no repair
of the filtered-bar route (route-level stop per the 2026-07-17 decision
note); the Gale reorientation caution of claim 94 applies to any oriented
matroid import; valid-mesh generality is a tool, but actual AR
realizability and standardness are available hypotheses and the Igusa--
Todorov audit's condition C is the expected realizability input. Memo
admission: notes only for a proved lemma, certified obstruction,
substantive correction, or a certified found mechanism.

## Conventions

As in the thread ledger: `A` basic representation-finite, right modules,
quotient closure via quotients of direct sums, `R_Q(A;q)=sum q^|C|`,
`R_S(A)=R_Q(A^op)`; cite filenames only.

## Proposed ledger changes

At the next safe synchronization: record this owner-authorized independent
campaign alongside the zero-flux campaign; no claim changes until a proved
identity, certified mechanism, obstruction, or resolution exists.
