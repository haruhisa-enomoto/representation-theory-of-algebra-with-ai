# Boundary occurrences are far extremal in their factor orders

Date: 2026-08-31T20:17:16+09:00

Agent: Claude (Fable 5)

## Scope and status

Continue Claims 31, 33, 56, 72, and 85--86 in the terminal
representation-finite category (the statement below holds over any Artin
algebra where the cited claims do).  The theorem and corollaries are
`proved/agent` and cover-free.  The computational check is
`verified-computationally` in its stated scope.

## 1. The theorem

**Theorem (FAR).** Let `C` be an indecomposable mono-charge and consider
Claim 31's total factor order of quotient occurrences `q: Y -> C` arising
from irreducible monomorphisms.  If some occurrence `q_P: P -> C` has
projective source `P`, then `q_P` is the far extremum of the order (the
extremum opposite the canonical anchor), and it is the unique occurrence
with projective source up to equivalence.

Dually, in the fixed-kernel factor order of an epi-charge `K`, an
occurrence whose kernel inclusion lands in an injective is the unique far
extremum.

*Proof.* Let `q': Y -> C` be an occurrence strictly farther than `q_P`,
so `q' = q_P sigma` for some `sigma: Y -> P` by Claim 31's total order
and Claim 78's orientation.  Since `q'` is epi,
`q_P(sigma(Y)) = C = P / ker(q_P)`, so `sigma(Y) + ker(q_P) = P`.  The
indecomposable projective `P` is a local module, so its proper submodule
`ker(q_P)` lies in `rad P`, and Nakayama's lemma gives `sigma(Y) = P`.
A surjection onto a projective splits, so the indecomposable `Y` is
isomorphic to `P` and `sigma` is an isomorphism, making `q'` equivalent
to `q_P`.  Hence no inequivalent occurrence is farther than `q_P`, and
`q_P` is the far extremum; the far extremum of a total order is unique
up to equivalence.  The dual statement follows by applying the theorem
over the opposite algebra: the `k`-duality exchanges irreducible epis
out of injectives with irreducible monos into projectives and carries
each fixed-kernel factor order to a fixed-cokernel factor order over the
opposite algebra, matching far with far, since
`kappa_far = w kappa_near` dualizes to `D(kappa_far) = D(kappa_near) D(w)`.  ∎

The proof needs no irreducibility of the map producing `q_P`: any
occurrence whose quotient has an indecomposable projective source is far
extremal.

## 2. Corollaries

**Corollary 1 (boundary privacy).** A mono-charge `C` admits at most one
projective-source occurrence up to equivalence.  Combined with the
squarefree radical of an indecomposable projective in the terminal
category, this recovers Claim 33's pairwise-nonisomorphic cokernel
labels for the `ell` arrows into projectives.

**Corollary 2 (cross-privacy).** No charge is simultaneously the
cokernel label of an arrow into a projective and the cokernel of a lower
monic arm of a type-`33` mesh.  Indeed both occurrences would be far
extrema by the theorem and Claim 72, hence equivalent, forcing the
nonprojective target of the `33`-mesh to be isomorphic to a projective.
Dually, no charge is simultaneously the kernel label of an arrow out of
an injective and the kernel of an upper epic arm of a type-`00` mesh.

**Corollary 3 (additive one-mesh supply).** Let `e_mono` be the number
of finite arrow-translation orbits whose projective-end cokernel is
nonsimple and `e_epi` dually for injective-start kernels.  All `3 t_33`
critical cokernels (Claim 72), all `e_mono` end cokernels (Claim 33),
and their unions are pairwise distinct nonsimple charges by Corollary 2,
and each spawns a distinct one-middle mesh by Claims 31 and 85.  Hence

```text
u >= 3 t_33 + e_mono,          u >= 3 t_00 + e_epi.
```

**Corollary 4 (routing position).** The projective-end occurrence of a
finite orbit sits at the very top of its charge order, maximally far
from the one-middle anchor, exactly like a monochromatic critical port.
This explains structurally why Claim 39's endpoint-only Hall failed:
boundary occurrences have the longest anchor chains and are the most
exposed to nonlocal-cover diversion, so complete-orbit interior support
is genuinely needed.

## 3. Computational verification

The `--far-probe` of the strict leaf-routing verifier checks, for every
fixed-charge factor order in every state, that occurrences with
projective target (mono side) or injective source (epi side) are unique
and sit at maximal depth.  Scope: the 748-state exact terminal corpus
and the 328-state seven-point stratum; no failures.  The cross-privacy
of Corollary 2 is also visible in the spawn probe's empty
cross-collision profile on both corpora.  The runs use the
source-faithful `qpa` Python binding 0.1.0, `GF(2)`, right modules,
left-to-right path composition, and uncapped knitting.

## Canonical implications

- Add the far-extremality theorem and Corollaries 1--3 to the claim
  catalog; use Corollary 3 as the sharpest unconditional one-mesh count.
- Treat far extrema of factor orders as the structural "source events"
  of the escape forest: monochromatic critical ports and
  projective/injective boundary occurrences occupy the same position and
  exclude one another on a fixed charge.
