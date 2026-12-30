# Node splitting preserves the magnitude surplus

Date: 2026-09-05T09:10:58+09:00
Agent: Codex (GPT-6 Astra)

## Result and scope

Let `A = kQ/I` be a basic representation-finite algebra over an
algebraically closed field. Use finite-dimensional right modules and write
`sigma(A) = chi(mod A) - rank(A)`.

A **node** here means a vertex `x` through which every composable pair of
arrows has zero product. Sources and sinks satisfy this definition
vacuously; only nodes with both incoming and outgoing arrows are useful for
reducing the algebra. Split `x` into a source `x_out` and a sink `x_in`,
retaining the arrows and all surviving relations. A loop at `x` becomes an
arrow `x_out -> x_in`. Denote the resulting algebra by `B`.

**Theorem (`proved/agent`).** The algebra `B` is representation-finite and

```text
chi(mod B) = chi(mod A) + 1,
rank(B) = rank(A) + 1,
sigma(B) = sigma(A).
```

Moreover, `A` is special biserial if and only if `B` is special biserial.
Thus both assertions of Conjecture A transfer in either direction through
node splitting. The proof below uses module spaces and Hom matrices. It
uses no covering, standard-form transfer, or global routing assertion.

Node splitting is classical. The new item recorded here is its magnitude
comparison and its use in the cover-free reduction; no literature novelty
claim is made. The node definition and construction agree with Ryan Kinser
and András C. Lőrincz, *Representation varieties of algebras with nodes*,
arXiv:1810.10997v4, `node_splitting-20210526.tex`, lines 612--623 and
675--680. Their `cor:indec`, lines 808--823, records the indecomposable
correspondence. We give the required algebraic argument rather than assume
an equivalence of the module categories: their Hom spaces do change.

## 1. Modules at the split vertex

For an `A`-module `X`, put

```text
U_X = sum of the incoming-arrow images in X_x,
K_X = intersection of the outgoing-arrow kernels in X_x.
```

The node condition gives `U_X <= K_X`. If `K_X/U_X` is nonzero,
choose a complement `W` to `U_X` in `K_X`, and then a complement to
`K_X` in `X_x`. The subspace `W`, supported only at `x`, is a direct
summand isomorphic to copies of the simple `S_x`: incoming images avoid
`W`, and every outgoing arrow kills it. Consequently

```text
X has no S_x summand  ==>  U_X = K_X.
```

For such an `X`, define a `B`-module `X~` by replacing `X_x` with
`U_X` at `x_in` and `C_X = X_x/U_X` at `x_out`. Incoming maps land in
`U_X`, and outgoing maps factor through `C_X`. For a loop, both operations
apply, giving a map `C_X -> U_X`.

Conversely, a `B`-module with neither split simple as a summand has its
incoming images spanning the space at `x_in`, and its outgoing maps
jointly injective at `x_out`. Gluing those two spaces gives an `A`-module
without an `S_x` summand. These constructions are inverse on isomorphism
classes and respect direct sums. The two split simples both glue to `S_x`.

To see indecomposability directly, splitting induces a surjection

```text
End_A(X) -> End_B(X~)
```

whose kernel consists of the arbitrary maps `C_X -> U_X`, extended by
zero elsewhere. The kernel is a square-zero ideal. Hence one endomorphism
ring is local exactly when the other is local. The nonsimple
correspondence therefore preserves indecomposability, and

```text
ind B = {S_in, S_out} disjoint_union {X~ : X in ind A, X != S_x}.
```

In particular, representation-finiteness is preserved and `N_B = N_A+1`.

## 2. The rank-one Hom correction

Index the ordinary indecomposables by `X_1,...,X_d`, excluding `S_x`, and
write

```text
a_i = dim C_(X_i) = dim Hom_A(X_i,S_x),
b_i = dim U_(X_i) = dim Hom_A(S_x,X_i),
G_ij = dim Hom_B(X_i~,X_j~).
```

An `A`-map preserves the incoming-image spaces and induces a `B`-map on
the split modules. Every `B`-map lifts: choose complements to `U_X` and
`U_Y`, and use its two diagonal blocks at `x`. All other arrow equations
are exactly the split equations. The kernel is the unrestricted block
`C_X -> U_Y`. Thus

```text
dim Hom_A(X_i,X_j) = G_ij + a_i b_j.                    (1)
```

Use similarity matrices with source modules indexing rows and targets
indexing columns. In the orders `(S_x, X_1,...,X_d)` and
`(S_in, X_1~,...,X_d~, S_out)`, respectively, they are

```text
        [ 1       b^T    ]
H_A =   [                ],
        [ a     G+a b^T  ]

        [ 1      b^T     0 ]
H_B =   [ 0       G      a ].                          (2)
        [ 0       0      1 ]
```

The zero blocks in `H_B` express the spanning condition at the split sink
and the joint injectivity condition at the split source. They are
essential: identifying the ordinary Hom spaces without the correction
`a b^T` would give the wrong calculation.

Both full similarity matrices are invertible because they are Cartan
matrices, up to transpose, of Auslander algebras. The Schur complement of
the first entry of `H_A` is `G`, so `G` is invertible. With `1` the
`d`-dimensional all-ones vector, block inversion yields

```text
chi(mod A) = 1 + (1-b)^T G^(-1) (1-a),
chi(mod B) = 2 + (1-b)^T G^(-1) (1-a).                 (3)
```

This proves the magnitude and surplus assertions. Empty ordinary index
sets cause no problem: the bilinear term is zero. As a consequence of the
AR count `chi = 2N - arrows - rank`, node splitting also preserves the
total number of AR arrows and the number of meshes, without requiring an
AR-quiver comparison in the proof.

## 3. Equality and reductions

The algebras have a common radical: `A` is the subalgebra of `B` in which
the coefficients of the two split primitive idempotents agree. Its
idempotent at `x` is `e_out + e_in`. Radical multiplication is unchanged.

Arrow generators for either algebra are arrow generators for the other:
their common `J/J^2` has the same basis, with endpoints split or glued.
The in-degree and out-degree constraints for special biseriality are
unchanged. Every product newly composable after gluing is zero, by the
node condition; every other product is the same radical product.
Consequently the nonzero predecessor and successor constraints are
unchanged too. This proves special biseriality in both directions, also
when it is expressed using another adapted choice of arrow generators.

Repeated node splitting therefore transfers the complete conjecture to
the resulting algebra. If the result is representation-directed, the
existing cover-free directed results (Claims 9--10, using their maintained
proofs) apply. This is a reduction, not a claim that all node-free algebras
are directed.

The operation can also be combined with the existing
projective--injective rejection reduction. Rejection preserves surplus,
and its equality lift is recorded in Claim 92; node splitting preserves
both surplus and special biseriality. These operations terminate when
restricted to nonsimple projective--injectives and nontrivial nodes:
rejection strictly decreases `dim rad A`, while node splitting keeps
that dimension fixed and decreases the number of vertices having both
incoming and outgoing arrows. Thus the residual cover-free problem can
be placed in the class with neither nonsimple projective--injectives nor
nontrivial nodes. The rejection ingredients are inherited agent proofs,
not newly audited in this note.

## 4. An infinite cyclic branching family

For `r >= 2`, let `A_r` have an oriented cycle on vertices
`0,1,...,r-1`, one additional arrow `1 -> z`, and the single relation

```text
(r-1 -> 0)(0 -> 1) = 0.
```

Paths are written in traversal order. Splitting the node `0` gives a
hereditary quiver of type `D_(r+2)`: its branch vertex has arms of lengths
`1,1,r-1`. Hence `A_r` is representation-finite. The hereditary magnitude
formula `chi(mod kD_m) = 2m-3`, together with (3), gives

```text
rank(A_r) = r+1,
chi(mod A_r) = 2r,
sigma(A_r) = r-1.                                    (4)
```

The hereditary formula is Børve--Horiatakis--Kalck,
arXiv:2607.07555v1, `magnitude.tex` lines 950--974, theorem `thm:Dynkin`.
For the cover-free dependency chain, their intermediate use of a cluster
orbit category is unnecessary here. Reflect the split quiver at the
one-valent source `0_out`. The elementary BGP reflection equivalence
identifies the subcategories excluding the exchanged simple. Factorization
through that simple cannot create arrows between the remaining objects:
on one side it is simple injective with no maps to other indecomposables;
on the other it is simple projective with no maps from them. Each exchanged
simple has one incident AR arrow. Thus `N` and the arrow count are unchanged.
In the resulting orientation all arrows point away from the branch vertex.
The usual finite hereditary AR knitting, also used at source lines
966--974, has `m-1` copies of each vertex of `D_m` and `2m-3` arrows for
each edge of `D_m`. Therefore `N=m(m-1)`, the arrow count is
`(m-1)(2m-3)`, and the AR formula gives `chi=2m-3` directly. This finite
hereditary computation does not use a covering reduction of `A_r`.

This family illustrates the reduction
beyond radical-square-zero algebras. For instance, `r=3` has rank four,
magnitude six, and a nonzero path of length three around its cycle.
It is not special biserial: the arrow `0 -> 1` has two nonzero
successors. These products remain nonzero modulo `rad^3`, so changing
arrow generators cannot remove this obstruction.

## 5. A core that survives both reductions

The existing control `C = Pi(A_4)/soc Pi(A_4)` remains. It has no
projective--injective and is representation-finite (Claim 35), but it has
no node either. In the quiver

```text
1 <--b1-- 2 <--b2-- 3 <--b3-- 4,
1 --a1--> 2 --a2--> 3 --a3--> 4,
```

the nonzero paths `b1 a1`, `a1 a2`, `a2 a3`, `a3 b3` pass through
vertices `1,2,3,4`, respectively. Their nonvanishing is already visible
in degree two: the socle quotient removes degree-three paths. Also,
`b2 b1` and `b2 a2` are both nonzero, so the algebra is not special
biserial. Its established counts are `N=36`, `arrows=60`, `rank=4`,
and `sigma=4`.

Thus the node theorem supplies a genuine extra reduction, but it does not
eliminate the known cyclic branching core. A useful next question is
whether a broader vertex-splitting operation can control the change of
surplus by a nonnegative correction. No such general sign theorem has
been established here.

## 6. A rejected geometric shortcut

One proposed route was to bound the dimension of the variety of
representations of the Auslander algebra `Gamma` with dimension one at
every vertex by `N-rank(A)`. Krull's dimension bound, using the `N-rank(A)`
minimal relations of `Gamma`, would then imply Conjecture A's inequality.
The proposed upper bound is false.

For hereditary `D_4` with three arrows into vertex `4`, there are twelve
indecomposables and fifteen AR arrows. Nine of those arrows form three
disjoint three-arrow stars. Their sources have dimension vectors

```text
(0,0,0,1), (1,1,1,1), (1,1,1,2),
```

and their nine targets are the other nine indecomposables. Setting all
other arrow scalars to zero and choosing these nine arbitrarily kills
every path of length two. Every admissible relation of `Gamma` therefore
vanishes. This embeds affine nine-space in the variety, whereas
`N-rank(A)=12-4=8`. No assertion about mesh-relation coefficients or
standardness is required for this argument. The exact graph certificate
is included in the computation below. The obstruction is unrelated to
the truth of Conjecture A; this algebra has magnitude five and rank four.

## Computational checks

The program and full reproducibility manifest are
[`verify_node_splitting_magnitude.py`](../../../experiments/magnitude-module-categories/verify_node_splitting_magnitude.py)
and
[`node-splitting-magnitude.md`](../../../results/magnitude-module-categories/node-splitting-magnitude.md).
Over `GF(5)`, uncapped QPA knitting on both sides and 2,780 Hom-pair checks
verify (1)--(3) for the dual numbers and `A_r`, `r=2,3,4`. These finite
checks support the algebraic proof; they are not its universal evidence.
Additional targeted checks certify the surviving core's node and
projective--injective exclusions and the nine-arrow geometric obstruction.

## Canonical implications

- Add node splitting to the available cover-free reductions, with surplus
  and special biseriality preserved.
- Preserve the distinction between this first exploration round and the
  paused leaf-routing campaign; no universal cover-free proof is claimed.
- The residual class with neither nonsimple projective--injectives nor
  nontrivial nodes is nonempty and still includes a known branching control.
- Do not pursue the false global thin-Auslander-variety dimension bound.
