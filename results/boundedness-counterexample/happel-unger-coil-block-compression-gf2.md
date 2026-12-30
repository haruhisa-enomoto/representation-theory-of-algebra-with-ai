# Happel--Unger coil block compression over GF(2)

Let `A` be the rank-seven, dimension-21 coil algebra on

```text
a:1->2, b:2->3, g:3->4, d:5->3, e:3->6, n:6->7
```

with relations `abg=0`, `den=0`, and `aben=0`.  The published module `Z`
has dimension vector `(1,2,3,1,1,2,1)`, endomorphism dimension two,
projective dimension two, and no positive self-Ext.

For each set partition `pi` of the seven vertices, form the block-idempotent
subalgebra

```text
B_pi = (direct sum over blocks C of GF(2) * sum_{i in C} e_i) + J(A).
```

It has rank equal to the number of blocks and dimension `rank+14`.  The QPA
presentation retains the six arrows and the three original relations and
kills every spurious length-two path created by identifying distinct source
vertices.

All 876 proper partitions were tested against four self-orthogonal source
sums: `Z`, the regular module, the injective cogenerator, and one basic
seven-summand self-orthogonal sum containing `Z`.  For ranks one through five,
every restriction was rejected.  At rank six, `Z` survives six of 21
identifications, while the regular module and injective cogenerator each
survive one; their largest surviving basic sums have six summands, exactly the
target rank.  The seven-summand source sum survives none.

The rank-six stratum was then broadened.  A 32-type source pool was formed
from `Z`, all indecomposable projectives and injectives, and every certified
self-orthogonal indecomposable enumerated through total dimension four.  For
each of the 21 possible vertex pairs, restriction and deduplication gives 31
target types.  Between 22 and 26 types remain self-orthogonal, and the exact
all-degree compatibility graph has maximum clique six in every case.

Every positive Ext assertion uses finite indecomposable-syzygy closure; no
case was unresolved.  Thus this rank-compression route reaches but never
exceeds the reduced rank in the recorded exact scopes.

The machine-readable case table is
`data/boundedness-counterexample/happel-unger-coil-block-compression-gf2.json`.
The verifier programs are under
`experiments/boundedness-counterexample/happel-unger-coil/`.
