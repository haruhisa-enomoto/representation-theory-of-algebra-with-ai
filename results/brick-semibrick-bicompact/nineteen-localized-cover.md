# A parameter-uniform localized cover of the dimension-19 family

Date: 2026-10-17T18:45:57+09:00
Agent: OpenAI coding assistant
Status: verified-computationally for the 76 stated polynomial presentations

## Scope and mathematical consequence

The [constructing proof](../../threads/brick-semibrick-bicompact/notes/2026-10-17-184557-one-square-zero-corner-and-localized-cone-covers.md)
uses this certificate to settle the last nonresonant dimension-19 models.
Together with the existing normal forms, resonant pencils and smaller rows,
it proves E-finite implies brick-finite for triangular algebras with
commutative local corners when at least one corner has square-zero radical.
The other corner and input dimensions are unrestricted. The general
finite-size target remains open.

The coefficient ring is

    S=Z[h,1/(h(h-1)(h^2-h+1))].

There are 76 distinct composition presentations, including all 66 self and
directed-adjacent tests of a 22-sector cover. Every one of those 66 cokernels
is zero over S. This is a finite symbolic certificate with a proved
base-change argument, not a screen of parameter values or characteristics.

## Reproduction

```bash
uv run --script experiments/brick-semibrick-bicompact/verify_nineteen_localized_cover.py
```

Program: `experiments/brick-semibrick-bicompact/verify_nineteen_localized_cover.py`.
Output: `data/brick-semibrick-bicompact/nineteen-localized-cover.json`.
Pinned per-script dependencies: qpa-rust 0.2.1 and SymPy 1.14.0; Python >=3.12.
The recorded run used Python 3.12.11. Runtime versions are stored in the JSON.
No project dependency manifest is changed. No scratch input, randomness,
search or retry is required.

## Algebra and universal bases

Use right modules over the opposite algebra, row actions, traversal-order
paths, and cochain degrees -1,0. The source loop is y with y^6=0; old loops
x,w,z have all pairwise products zero. For a:s->r use

    y a x=a w+y^3a,
    y a w=a z+(h-1)*y^4a,
    y a z=-h*y^5a.

The projectives P,Q have vertex dimensions (6,9),(0,4). The source basis
of P is 1,y,...,y^5, and its old basis is

    a,ya,y^2a,y^3a,y^4a,y^5a,ax,aw,az.

Q has basis 1,x,w,z. The note proves these are free Z[h]-bases by a
spanning reduction and their independent images in the explicit commutative
sum model. It also proves that all 142 basic composition products have
coordinate degree at most one in h.

QPA supplies basic Hom maps and composition coordinates over QQ at h=0,1.
The proved degree bound makes exact interpolation sufficient to recover the
universal tensors. A third evaluation at h=2 checks all products against the
interpolated tensors. These evaluations do not estimate parameter-uniform ranks.

QPA's internal basis is not treated as an integral lattice. The determinants
of the explicit path-basis changes are [1,1] at h=0,1 and [-1/2,1] at h=2.
The integral argument concerns the universal path basis, established before
specialization, not the internal QPA coordinates.

## Localized elimination and actual coverage

The host assembles direct-sum composition matrices from QPA's tensors.
It splits them by the internal grading deg(y,x,w,z,a)=(1,2,3,4,0).
All row reductions divide only by certified units of S. In the completed
run the 20,904 pivots were among

    +/-1, +/-h, +/-(h-1), +/-h(h-1), +/-(h^2-h+1).

No nonzero residual is accepted. The largest full target rank is 2835;
the largest graded block has target rank 442. Unit tests inside the verifier
explicitly reject 2, 1/2 and h-2 as permissible units.

Four gaps in the fourteen-complex skeleton have free cokernel ranks
2,2,1,1, with the representatives specified in the note and verifier.
Universal extensions and coextensions handle each rank-two gap, followed
by a fixed extension representing the middle direction. The two rank-one
gaps use ordinary primitive extensions. All final differentials are fixed
block matrices of path-image maps.

The completed primitive directions are four coordinate rays and

```
(1,-3),(1,-2),(4,-7),(3,-5),(5,-8),(2,-3),
(7,-10),(5,-7),(8,-11),(3,-4),(7,-9),(4,-5),(5,-6),
(1,-1),(4,-3),(3,-2),(5,-3),(2,-1)
```

The complexes on directions (3,-5),(5,-7) have actual vectors (9,-15),
(15,-21). No primitive or indecomposable replacement is assumed. The
66 final composition cokernels are all zero, so the adjacent sectors lie
in actual silting cones. Their directions cover the plane.

## Targeted encoding checks and output contents

QPA independently of the block-assembly code computes every entry of two
whole shifted-Hom presentations at h=2: target ranks 36 and 315, with
36 and 344 retained nonzero boundary rows. Both match exactly in the
specified path Hom bases. This is a software encoding check using the same
selected engine, not an independent mathematical audit.

The JSON records all 142 polynomial composition products, all complex
coefficients and internal shifts, g-vectors and primitive directions,
76 presentation records, each graded block's matrix hash, ranks, free
columns and pivot-unit counts, the 66 final cover checks, and the two QPA
matrix comparisons. Module and path indices in the JSON are zero-based.
It reports `all_checks_passed: true` and `named_conjecture_resolved: false`.

The normal-form completeness, universal free-basis argument, degree bound,
flat-degeneration transfer and finite-cover implication are constructing-agent
proofs in the linked note and its dependencies. No audit or owner-check
status is asserted for them.
