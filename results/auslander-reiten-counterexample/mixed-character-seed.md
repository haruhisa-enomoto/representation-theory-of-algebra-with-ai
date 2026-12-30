# Mixed-character seed obstruction over Q

Date: 2026-10-09T15:05:35+09:00
Agent: /root
Status: verified-computationally in the scope below

The 51-dimensional corner B_-=h((C tensor C) skew C_2)h has a right
distinguished simple S with Ext^5(S,S)=Q and dim Ext^2(S,B_-)=2.
It fails as a direct exceptional-seed replacement. No assertion is made
about other modules or uncomputed degrees.

## Construction and conventions

Work over Q with q=2. The ten-dimensional seed C has vertices e,f,
arrows x:e→e, u:e→f, t:f→e, and traversal-order relations

    x²=0,       utu=3xu,       tut=6tx.

Let sigma swap the two ordinary tensor factors, and take the orthogonal
idempotents

    h_a=(e tensor e)(1−sigma)/2,
    h_b=e tensor f,
    h_c=(f tensor f)(1+sigma)/2.

The generator uses QPA products in C to assemble the skew tensor product,
then uses QPA vector-space maps to choose corner bases and their coordinates.
Its positive-degree basis is the radical. QPA computes the span of its
products and a complement, giving a three-vertex, seven-arrow presentation.
Closing a path basis produces 94 relations, without claiming a minimal
relation list. All module and resolution operations use Python QPA and
right modules.

## Exact scope and result

The dimension and Cartan matrix are

    dim B_-=51,
    [[10,8,1],[8,12,4],[1,4,3]].

For the h_c-simple, the projective descriptions in degrees 0 through 5
are

    [3], [2], [1,2], [1,2,2], [1,2,2,2,2,2], [1,2,2,2,2,2,2,2,2,2,2,3].

Consequently its self-Ext dimensions in those degrees are
`[1,0,0,0,0,1]`. The regular-Ext rows against the three indecomposable
projectives are `[0,0,0]` in degree one and `[0,1,1]` in degree two.
The program asserts these invariants, including admissible quotient
dimension, arrow count, Cartan matrix and the minimal projective terms.

## Regeneration and local certificate

From the repository root run

```bash
uv run python experiments/auslander-reiten-counterexample/check_mixed_character_seed.py --output data/auslander-reiten-counterexample/mixed-character-seed.json
```

The completed run used Python 3.12.11 and `qpa-rust` 0.1.0 over Q.
No GAP call was used. Runtime was approximately 4.5 seconds. The local
JSON contains the rational corner basis, generator indices, complete
presentation, dimension and homological output. Its run-specific SHA-256
is `49f8b25cefe2695b04f505e05ff28097672f1aaa678d327dc55ef357e195aebe`.
The timestamp and elapsed-time fields make this hash run-specific; the
mathematical invariants above are the deterministic comparison boundary.

The output remains ignored local data. The construction and regeneration
program are tracked. The
[mathematical note](../../threads/auslander-reiten-counterexample/notes/2026-10-09-150910-relative-bimodule-quotients-and-small-seed.md)
places the obstruction within the size-reduction investigation.
