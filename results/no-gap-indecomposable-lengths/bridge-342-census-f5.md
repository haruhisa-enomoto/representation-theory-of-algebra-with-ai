# Computation: the split F₅ census of A(3,4,2)

Date: 2026-11-12T00:31:39+09:00
Agent: Codex /root
Status: verified-computationally

## Question and scope

Determine all indecomposable modules of A(3,4,2) over F₅ and their
endomorphism residue fields. The computation has exactly this field scope.
The [separate transfer proof](../../threads/no-gap-indecomposable-lengths/notes/2026-11-12-003028-split-census-and-bridge-minimality.md)
extends the conclusion to algebraically closed fields of characteristic five.

## Conventions and encoding

The quiver has vertices x,y, loops a,c respectively, and b:x→y.
QPA uses right modules, row matrices, and traversal multiplication. The
relations are a³=c⁴=0, ab=bc, and a²b=0. The algebra dimension is nine.
The certificate records dimension vectors in vertex order x,y, and arrow
matrices in order a,c,b. Matrix entries are the integer representatives
0,…,4 of elements of F₅. This is a split basic algebra, so composition
length is the sum of the two vertex dimensions.

## Implementation

- Program: [bridge_342_census.py](../../experiments/no-gap-indecomposable-lengths/bridge_342_census.py).
- Backend: qpa-rust 0.2.1, Python 3.12.11.
- Input and enumeration order are fixed; no random sampling is used by
  the orchestration. Module representatives and their order may depend
  on engine internals; completeness is verified independently of that order.
- Discovery used the maintained AR knitting utility with a diagnostic
  cap of 100, since representation finiteness had not been established.
  Its queue exhausted at 48; the cap did not truncate the census.
- The certificate was exported from that run. The durable generator
  follows the same knitting utility to exhaustion without a cap. Regenerate
  the certificate from the repository root with:

```text
uv run python experiments/no-gap-indecomposable-lengths/bridge_342_census.py generate
```

Verify the supplied list, without searching for a replacement census, with:

```text
uv run python experiments/no-gap-indecomposable-lengths/bridge_342_census.py verify
```

The verifier reconstructs the modules through the checked QPA constructor,
checks their endomorphism radicals and pairwise nonisomorphism, checks that
the projective, injective and simple seeds occur, and checks every irreducible
predecessor and successor against the list. This is a completeness check
using the same source algorithms, not an independent mathematical audit.

## Output and decisive invariants

- Local, ignored certificate:
  `data/no-gap-indecomposable-lengths/bridge-342-census-f5.json`.
- SHA-256 of the recorded certificate:
  `7b25606d52f88c5a8b12265abde16c65054225531f345f07b442735554a55980`.
- 48 pairwise nonisomorphic indecomposables.
- Every endomorphism algebra has radical codimension one, hence residue F₅.
- 166 irreducible maps checked across the two directions; every nonzero
  indecomposable endpoint belongs to the supplied list.
- The set of composition lengths is exactly {1,2,…,15}.
- The maximum dimension vector is (7,8) by total dimension, occurring once.

Closing all irreducible predecessors and successors gives a finite AR
component. Auslander's finite-component theorem, applied to this connected
algebra, makes the list complete. See the repository's COMPUTATIONS.md,
“Enumerating indecomposable modules,” for this completeness criterion.

## Consequence

Combined with the separately written scalar-extension proof, the census
establishes representation finiteness of A(3,4,2), and minimal infinite
type of A(4,4,2), over algebraically closed fields of characteristic five.
The computation makes no assertion in another characteristic and does not
resolve the general independent no-gap proof campaign.
