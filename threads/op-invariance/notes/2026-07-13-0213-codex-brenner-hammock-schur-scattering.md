Date: 2026-07-13 02:13 JST
Agent: codex
Type: handoff

# Brenner hammocks and principal compression: exact realizability, exterior scattering, and the A3 inheritance obstruction

## 0. Outcome

I read Sheila Brenner's *A combinatorial characterisation of finite
Auslander--Reiten quivers* from the full extraction

```text
references/derived/text/brenner-combinatorial-characterisation-finite-ar-quivers.txt
```

and separated three logically distinct tiers:

```text
(TQ)  the defining translation-incidence axiom;
(H)   Brenner's individual hammock conditions H1/H2;
(PC)  inheritance of those hammocks under a principal/factor compression.
```

The 68 synthetic asymmetric witnesses corrected in
`2026-07-13-0153-codex-synthetic-translation-quiver-axiom-correction.md`
fail `(TQ)`, so they say nothing about `(H)`.  At the genuine realizability
tier, Brenner's theorem is exact: for an acyclic locally finite translation
quiver, H1/H2 are necessary and sufficient for being the AR quiver of a
locally representation-finite category.

The useful negative result is that `(H)` does **not** imply `(PC)`.  Even the
hereditary A3 fork has a nonnegative principal Green block which retains two
matched projective/injective endpoint pairs but is Q-only.  Thus the ambient
row/column hammock pairing is not inherited by vertex deletion, endpoint
balance, or the hammock endpoint swap.

The exact reason is a Schur-complement term.  For a paired hammock, the Q and
S principal rows have the same interior term but different orientations of an
exterior scattering operator through the complementary vertices.  This gives
a clean formula and a very narrow sufficient lemma, but not an aggregate OP
identity.  Keeping all such exterior scattering data for every subset
reconstructs every principal Green matrix and is therefore equivalent-strength,
in agreement with
`2026-07-11-1610-hammock-reliability-obstruction.md`.

I also replaced the invalid random knitting by a generator which preserves
`(TQ)` at every step and recorded a fixed deterministic sweep.  No asymmetry
occurred among 1,774 generated genuine translation quivers profiled through
eight vertices or among all 233 generated H1/H2 quivers profiled through ten
vertices.  This is bounded positive evidence, not a theorem.

Permanent artifacts:

```text
experiments/op-invariance/brenner_hammock_realizability_probe.py
data/op-invariance/brenner_hammock_realizability_probe.json
results/op-invariance/brenner_hammock_realizability_probe.md
```

Exact command:

```bash
bash tools/uv-run python \
  experiments/op-invariance/brenner_hammock_realizability_probe.py
```

## 1. Brenner's exact H1/H2 condition

Brenner works with a locally finite, loop-free, multiplicity-free translation
quiver `Gamma` without oriented cycles.  Before hammocks enter, the defining
translation incidence says

```text
pred(x) = succ(tau x)                                      (TQ)
```

for every nonprojective `x`, with multiplicities in the valued version.  See
the extracted text, lines 164--176.  This is precisely the axiom omitted by
the superseded synthetic generator.

For each vertex `x`, Brenner constructs a forward semi-additive function
`ell_x`; dually, each `y` has a backward semi-additive function `ell^y`.  If

```text
ell_x = ell^y >= 0,
```

the common function is a hammock function joining `x` to `y`.  Her hammock
condition is (extracted lines 860--907):

```text
(H1) There is a bijection h:P -> I from projective to injective vertices
     such that p is joined to h(p) by a hammock for every p in P.

(H2) For every vertex x, P_x={p in P:ell_p(x) != 0} is nonempty and finite.
```

For a finite quiver, only nonemptiness in H2 is substantive.  The map `h` is
the hammock bijection.

The main theorem states that, for every field `k`, a locally finite acyclic
translation quiver is the AR quiver of a locally representation-finite
`k`-category if and only if it satisfies H1/H2 (lines 2968--2989).  In the
necessity proof, if `P_s` and `I_s` are the projective cover and injective
envelope of one simple, then

```text
ell_s(M) = dim_k Hom(P_s,M) = dim_k Hom(M,I_s).         (1.1)
```

Thus H1 is an **individual** row/column equality, not merely equality of a
total additive length function.  In matrix conventions compatible with the
principal-cone notes, put

```text
Phi = I-Theta+Tau,            H=Phi^(-1).
```

Then H1 says, for every paired `p <-> i=h(p)`, that

```text
e_p^T H = (H e_i)^T =: u_p^T,                            (1.2)
```

with `u_p>=0`; H2 says the projective rows cover all columns.

The scope matters.  For finite acyclic `Gamma`, H1/H2 already reconstruct a
module category through Brenner's main theorem.  Consequently a proof that
every H1/H2 quiver has reversal-invariant ladder profile would be a proof of
OP for all representation-directed algebras, not a formally weaker matrix
lemma.

## 2. The principal inverse is a Schur complement, not induced Hom

Let `D` be the deleted/principal vertex set and `K` its complement.  Assume
the relevant blocks are invertible and write

```text
G_D = Phi[D,D]^(-1).
```

The exact principal inverse identity is

```text
G_D = H_DD - H_DK H_KK^(-1) H_KD.                       (2.1)
```

For an acyclic translation quiver, a topological ordering makes `Phi`
unitriangular, so every principal block is invertible.  More generally,
invertibility of `Phi[D,D]` is equivalent to that of `H_KK` by Jacobi's
complementary-minor identity.

Now fix a Brenner pair `p <-> i=h(p)` with both endpoints in `D`.  Restrict
the common ambient hammock in (1.2) to `D` and `K`.  Formula (2.1) gives

```text
e_p^T G_D
 = u_(p,D)^T - u_(p,K)^T H_KK^(-1) H_KD,                (2.2Q)

(G_D e_i)^T
 = u_(p,D)^T - u_(p,K)^T H_KK^(-T) H_DK^T.             (2.2S)
```

This is the **hammock exterior-scattering formula**.  The interior hammock is
identical on the two sides.  Its excursions through `K` return with opposite
orientations.  Summing (2.2Q) over projectives of `D` gives the Q old-wall
vector; summing (2.2S) over injectives of `D` gives the transpose of the S
old-wall vector.  When only one endpoint of a pair lies in `D`, there is an
additional wall-cut defect before scattering is considered.

This formula is exactly where the tempting argument “ambient projective row
equals paired injective column, hence the factor rows pair” breaks.  The
factor Hom matrix is `G_D`, not the induced submatrix `H_DD`.  The correction
term is not optional and is deletion-dependent.  It is the matrix version of
the composition-subspace warning in the 1610 hammock-reliability note.

## 3. A3 already kills principal hammock inheritance

Use the committed hereditary A3-fork labels.  The ambient hammock bijection is

```text
0 <-> 3,       1 <-> 4,       2 <-> 5.
```

Take the endpoint-balanced principal set

```text
D={0,1,3,4}.
```

It contains both endpoints of the first two pairs and neither endpoint of the
third.  Nevertheless

```text
G_D = [1 0 1 1]
      [1 1 0 0]
      [0 0 1 0]
      [0 0 1 1],

alpha_D^T G_D = (2,1,1,1),
G_D beta_D    = (2,0,1,2)^T.                            (3.1)
```

Thus `G_D` is nonnegative and the Q vector has full support, while the S
vector does not.  This is a Q-only state inside a real acyclic H1/H2 AR
quiver.  It proves all of the following failures at once:

1. ambient H1 is not inherited by a principal compression;
2. retaining matched old-wall endpoints is insufficient;
3. nonnegativity/strictness of the principal Green block is insufficient;
4. exchanging `p` with `h(p)` is not a Q/S map.  For example, the endpoint
   swap sends `D={1,3}` to `{0,4}`, but Q is false on the first while S is
   true on the second.

The exact fixed-control counts are:

| control | subsets | endpoint-balanced Q/S verdict failures | endpoint-swap failures | Schur failures |
|---|---:|---:|---:|---:|
| A3 fork | 64 | 2 | 30 | 0 |
| D4 star | 4096 | 6 | 312 | 0 |
| lollipop dual | 128 | 3 | 14 | 0 |

D4 is a second acyclic Brenner-scope control.  The lollipop has an oriented
cycle and is used only as the required hostile principal-compression control;
Brenner's acyclic main theorem is not invoked for it.  All three still have
the expected categorical ambient row/column pairing.  Formula (2.1) was
checked exactly on every subset, with no failure.

This does not duplicate the 1610 note.  That note showed that the full tuple
of composition subspaces is equivalent-strength and that D4 defeats a
coordinate pairing of those full states.  The present obstruction occurs one
tier earlier: even Brenner's complete **dimension-hammock realizability** and
the canonical simple-by-simple endpoint pairing fail under principal
compression, already on A3.

## 4. The narrow zero-outside-support lemma

There is one honest, non-target-strength sufficient condition.

> **Hammock-isolated principal-block lemma.**  Suppose `D` is endpoint
> balanced:
>
> ```text
> p in D iff h(p) in D                   for every projective p.
> ```
>
> Suppose moreover that every selected hammock is supported inside `D`:
>
> ```text
> p in D implies u_(p,K)=0.
> ```
>
> Then
>
> ```text
> alpha_D^T G_D = (G_D beta_D)^T.
> ```
>
> In particular Q and S have the same verdict on `D`.

**Proof.**  Endpoint balance makes the old projective and injective sums range
over the same hammock pairs.  The outside-support hypothesis kills both
scattering terms in (2.2Q)--(2.2S), leaving the common row `u_(p,D)^T` for
each pair.  Sum over the selected pairs.  ∎

The condition is too rigid to drive OP.  On the controls the numbers of
saturated sets were `2,17,9`, with no failure, but their apparent size is
misleading:

- A3: only the empty and full sets;
- D4: the full set plus arbitrary subsets of four vertices carrying no old
  wall endpoint;
- lollipop: the full set plus arbitrary subsets of three vertices carrying
  no old wall endpoint.

The endpoint-free sets have both wall vectors zero.  Thus the only nontrivial
accepted instance in these connected controls is the full set.  The lemma is
correct but supplies no acyclic class theorem.

## 5. Corrected genuine-TQ/H1--H2 sweep

The permanent generator repairs the exact defect identified in the 0153
correction.  Once `tau^(-1)(y)` has been created, `y` is frozen and may never
acquire another successor.  New mesh vertices are added only when all their
middle predecessors are unfrozen.  Every arrow points from an older to a new
vertex, so acyclicity holds, and the script asserts

```text
mult(y->x)=mult(tau x->y)
```

on every generated object.

For each generated quiver it computes `Phi` and `H=Phi^(-1)` exactly over the
rationals.  H1 is tested by a bipartite matching of projective rows with equal
injective columns, including nonnegative integrality; H2 is exact nonempty
row coverage.  Ladder profiles are computed by the same factor-dependent
truncated recursion used in the OP thread.

Fixed scope:

```text
seed                 20260713
trials               30,000
vertex cap           10
distinct labelled genuine TQs with n>=4     5,691
all genuine TQs profiled for n<=8           1,774
H1/H2 genuine TQs profiled for n<=10          233
reversal asymmetries                             0
```

The per-size table is in the paired JSON/Markdown artifacts.  “Distinct” is
literal labelled-data distinctness, not quotienting by graph isomorphism.
This sweep refutes none of the following live possibilities:

1. OP might hold for every finite acyclic translation quiver;
2. it might require H1/H2;
3. an asymmetric genuine or H1/H2 example may simply lie outside this narrow
   knitting distribution or beyond the caps.

No proof claim is made from the absence of a mismatch.

## 6. Exact obstruction to a general H1/H2 proof shortcut

Brenner H1/H2 do not provide an intermediate invariant between the AR quiver
and the module category in acyclic scope: they are the complete realizability
criterion.  Accordingly,

```text
“all H1/H2 quivers have symmetric ladder profile”
```

is precisely OP for representation-directed algebras.  Calling it a hammock
lemma does not lower its strength.

At the matrix level, the individual ambient hammocks `u_p` plus the exterior
Schur operators for every `D` determine every `G_D=Phi[D,D]^(-1)`, hence every
Q/S principal-cone verdict.  This is another exact but equivalent-strength
encoding.  Discarding the Schur operators loses information already in A3;
retaining them all restores the target.

The possible genuinely new residue is therefore narrower than “use
hammocks”: find an independent conservation law for the **oriented exterior
scattering terms** in (2.2Q)--(2.2S), aggregated over `D` of fixed size.  This
is compatible with the current active-component scattering frontier, but
(2.2) does not itself prove its termination, collision control, or
surjectivity clauses.

## Proposed ledger changes

None without owner instruction.  If the owner asks to record this progress:

- add Brenner H1/H2 and the acyclic realizability theorem as an exact
  literature pointer with the cited local line ranges;
- record the corrected deterministic generated scope only as
  `verified-computationally`, with its seed/caps and explicit no-proof warning;
- record the hammock exterior-scattering formula and the isolated-block lemma
  as `proved/agent`, together with the A3 endpoint-balanced counterexample to
  principal hammock inheritance;
- retain the pure genuine-translation-quiver OP question as open.  Do not
  revive any claim from the 68 invalid synthetic witnesses.
