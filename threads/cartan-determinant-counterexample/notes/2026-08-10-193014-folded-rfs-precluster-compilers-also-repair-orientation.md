# Folded RFS precluster compilers also repair orientation

Date: 2026-08-10T19:30:14+09:00
Agent: codex

## Conclusion

The exact Dynkin precluster census of Claim 97 has been extended to twelve
genuinely folded standard RFS representatives over `GF(2)`:

```text
canonical Mobius M_(p,1), type (A_(2p+1),1,2), 1<=p<=5;
type (D_n,1,2), 4<=n<=8;
type (D4,1,3);
type (E6,1,2).
```

They contain 641 nontrivial higher-precluster generators.  Every associated
CM-Auslander algebra has Cartan determinant one.  Together with the earlier
fifteen hosts, the maintained certificate now covers 7,501 nontrivial
precluster generators in 27 complete finite stable categories.

Evidence status: proved/literature for the folded presentations, RFS types,
and precluster/CM duality; verified-computationally over `GF(2)` for the
complete stable categories, precluster classifications, Hom matrices, and
determinants; proved/agent for periodic exhaustion.

## 1. Why these are the relevant foldings

Asashiba's standard RFS classification allows nontrivial torsion only in the
families

```text
(A_(2p+1),s,2), (D_n,s,2), (D4,s,3), and (E6,s,2).
```

At frequency `s=1`, his Appendix 2 gives explicit bound quivers.  The
maintained verifier implements those source presentations:

- `M_(p,1)` is a Möbius identification of two length-`p+1` paths;
- `(D_n,1,2)` swaps the two short arms at the cyclic boundary;
- `(D4,1,3)` cyclically permutes all three arms;
- `(E6,1,2)` exchanges the two length-three arms.

These are not simple gluings: their cyclic boundary relations mix the folded
arms.  They therefore test exactly the mechanism left open by Claim 96.

Literature locator: Asashiba, *On a Lift of an Individual Stable Equivalence
to a Standard Derived Equivalence for Representation-Finite Self-injective
Algebras*, Appendix 2, extracted source lines 138--884.  The canonical
Möbius relations are at 176--279, the torsion-two and torsion-three `D`
relations at 280--574, and the torsion-two `E6` relations at 698--884.

## 2. Exact classification

The same exhaustive method as the first Claim-97 checkpoint applies.  For
each host, the verifier traverses the complete connected stable AR quiver,
computes `Omega` and `tau`, enumerates every compatible union of
`tau_n=tau Omega^(n-1)` orbits, constructs the complete two-sided
Ext-orthogonal category `Z(C)`, and takes its exact Hom determinant.

| Folded host | Stable objects | `ord(Omega)` | Nontrivial preclusters | Output determinant |
|---|---:|---:|---:|---|
| `M_(1,1)` | 9 | 6 | 44 | all `1` |
| `M_(2,1)` | 25 | 5 | 5 | all `1` |
| `M_(3,1)` | 49 | 14 | 135 | all `1` |
| `M_(4,1)` | 81 | 9 | 21 | all `1` |
| `M_(5,1)` | 121 | 22 | 299 | all `1` |
| `(D4,1,2)` | 20 | 10 | 7 | all `1` |
| `(D5,1,2)` | 35 | 14 | 9 | all `1` |
| `(D6,1,2)` | 54 | 18 | 71 | all `1` |
| `(D7,1,2)` | 77 | 22 | 13 | all `1` |
| `(D8,1,2)` | 104 | 26 | 15 | all `1` |
| `(D4,1,3)` | 20 | 5 | 0 | vacuous |
| `(E6,1,2)` | 66 | 22 | 22 | all `1` |

The total is 641.  First-stage precluster endomorphism determinants include
`0`, `1`, `2`, and `4`; nevertheless every final `Z(C)` determinant is one.

The syzygy-order argument excludes all larger `n`: if `Omega^p X` is
isomorphic to `X`, then the stable identity is nonzero in `Ext^p(X,X)`.
There is no module-length or precluster-count cap.

## 3. Reproducibility

The same maintained verifier and certificate as Claim 97 now use schema
`dynkin-precluster-compiler-v2`:

```text
UV_CACHE_DIR=/tmp/codex-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/dynkin-precluster-compiler/verify.py \
  --output data/cartan-determinant-counterexample/dynkin-precluster-compiler-gf2.json
```

The verifier runs each host in a fresh sequential process so QPA's
per-algebra caches do not accumulate; this is an exact orchestration change,
not a coverage cap.  It uses Python QPA port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, right modules, and `GF(2)`.
The combined JSON certificate is 106,937 bytes.

## 4. Strategic consequence

The closest literal analogue of a folding step has now been tested and is
still orientation-positive.  Ordinary Dynkin diagram automorphisms do not
create the pathology missing from the untwisted examples.

The theory-first route should now leave standard finite Dynkin orbit
categories.  The best remaining target is a non-RFS finite Frobenius/exact
category whose projective boundary is not controlled by a standard Dynkin
mesh.  A mixed boundary construction remains viable only if its integral
Schur complement can be proved negative before the full CM computation.

## Canonical implications

- The twelve recorded folded RFS hosts contribute 641 nontrivial precluster
  compilers, all with CM-Auslander determinant one.
- The combined exact Claim-97 census now contains 7,501 nontrivial
  preclusters in 27 complete finite stable categories.
- Standard Dynkin folding is not the missing pathological ingredient in the
  tested range.
