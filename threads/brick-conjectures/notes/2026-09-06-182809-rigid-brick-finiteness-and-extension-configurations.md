# Ordinary rigid-brick finiteness: extension configurations and the remaining gap

Date: 2026-09-06T18:28:09+09:00
Agent: codex

## Target and status

Let A be a finite-dimensional algebra over an algebraically closed field k,
and use finite-dimensional left modules. The selected question is:

> If all but finitely many isomorphism classes of bricks B satisfy
> Ext^1_A(B,B)=0, must A be brick-finite?

This is the ordinary rigid-brick conjecture already in the brick pool.
Mousavand–Paquette, *Brick infinite algebras admit infinitely many
non-tau-rigid bricks*, arXiv:2606.27063v2, state it explicitly in
`Version_August2026.tex`, lines 439–441. Their theorem concerns the stronger
tau-rigidity hypothesis. The selected question remains **open**. The
extension criterion below is **proved/agent**, followed by a reduction and
an exact account of the failed implication. No campaign resolution or
publication novelty is claimed.

## Extension configurations force nonrigid brick families

Let S be a semibrick. Either of the following conditions gives an infinite
semibrick of nonrigid A-modules of one dimension vector:

1. Distinct X,Y in S satisfy dim Ext^1_A(X,Y)>=2. The dimension vector of
   the resulting family is dim X+dim Y.
2. There are distinct X,Y_1,...,Y_4 in S with Ext^1_A(X,Y_i) nonzero for
   every i. The family has dimension vector 2 dim X+sum_i dim Y_i.

The second condition also works with all four extension directions reversed;
the same dimension vector results. No rigidity or projective-dimension
assumption on the members of S is needed.

### Realizing bipartite extension data

Partition a finite semibrick into source objects X_i and sink objects Y_j.
For each pair choose linearly independent classes in Ext^1_A(X_i,Y_j).
Make a bipartite quiver Q with one arrow i->j for each chosen class. There
is a k-linear, fully faithful, exact functor

```text
F : rep_k Q -> mod A
```

sending vertex simples to their corresponding bricks. Here rep_k Q means
representations with arrow maps in the displayed direction.

For completeness, choose k-linear splittings of extension representatives.
Their off-diagonal action maps are cocycles
z_a:A->Hom_k(X_i,Y_j), satisfying

```text
z_a(ab)=rho_Y(a) z_a(b)+z_a(a) rho_X(b).
```

For a representation V of Q put

```text
F(V)=(direct sum_j Y_j tensor V_j) direct sum
     (direct sum_i X_i tensor V_i).
```

The action is diagonal on these two layers, with off-diagonal part
sum_a z_a tensor V_a. Products of two off-diagonal terms vanish, so the
cocycle identities give an A-module. A quiver morphism gives the
corresponding diagonal module morphism. The functor is exact on underlying
vector spaces.

To check fullness, any module map between two such objects preserves the
sink layer, since Hom(Y_j,X_i)=0. Its maps on the sink and source layers
are scalar matrices on the multiplicity spaces: the objects form a
semibrick and their endomorphism rings are k. Compatibility with extension
classes forces precisely the arrow commutation equations, by linear
independence of the chosen classes. These equations also make the chosen
cocycles commute exactly. The remaining off-diagonal block would therefore
be A-linear from a sum of X_i to a sum of Y_j, and is zero. Thus every
module morphism comes from a unique quiver morphism.

A fully faithful exact functor preserves nonsplit extensions: a splitting
after applying F would lift by fullness to a splitting before applying F.
In fact it induces injective maps on Ext^1. Thus it suffices to construct
the asserted families in rep_k Q. This construction is the standard
two-layer extension construction used in Mousavand–Paquette's v2 proof of
`lem:thin`, lines 285–332; the following witnesses use affine configurations
instead of their five-leaf wild configuration.

### Two parallel arrows

Choose two independent classes for X,Y and use the two-arrow quiver.
For each lambda in k take V_lambda of dimension vector (1,1) with arrow
maps 1 and lambda. Its endomorphisms are scalar. A map from V_lambda to
V_mu first has equal scalar components, and its second arrow equation
forces that scalar to be zero when lambda!=mu.

For an acyclic quiver the usual projective presentation gives the exact
sequence

```text
0 -> End_Q(V) -> direct sum_v End_k(V_v)
  -> direct sum_a Hom_k(V_source(a),V_target(a))
  -> Ext^1_Q(V,V) -> 0.
```

Here the middle dimensions are 2 and 2, so dim Ext^1_Q(V_lambda,V_lambda)=1.
Fullness and exactness of F give the first assertion, including
nonrigidity of every member rather than merely all but finitely many.

### Four leaves

Use the quiver with a central source and four sinks. For lambda in
k minus {0,1}, give the source space k^2, each sink space k, and arrow
maps

```text
(1,0), (0,1), (1,1), (1,lambda).
```

The first two arrow equations make a morphism's central matrix diagonal;
the third makes it scalar. The fourth makes the scalar zero between
distinct parameters. Thus these representations again form an infinite
semibrick. The vertex endomorphism spaces have total dimension 4+4=8,
as do the arrow Hom spaces. The displayed exact sequence therefore gives
one-dimensional self-Ext for every parameter. Applying F proves the second
assertion. Duality proves the reversed-direction case. These arguments work
in every characteristic.

## Consequences for a hypothetical counterexample

Write the cofinite-rigidity hypothesis as H(A). The following deductions
do not assume the second brick Brauer–Thrall conjecture.

Morita equivalence preserves all brick, Hom, and Ext^1 assertions used
here. We may work with a basic algebra, and a brick-infinite connected
block if needed, when applying sources with those standing conventions.

**Reduction to a minimal quotient.** Inflation along A->A/I preserves
bricks, and Ext^1_(A/I)(X,X) injects into Ext^1_A(X,X): an A-linear
splitting between modules annihilated by I is also A/I-linear. Hence H(A)
implies H(A/I). A counterexample has a quotient C of minimal dimension
among its brick-infinite quotients, and H(C) holds.

**Finitely many bricks in each dimension.** A rigid module has an open
orbit, and a representation variety has finitely many irreducible
components. Therefore it has finitely many rigid orbits of a fixed
dimension vector. Adding the finitely many nonrigid exceptions gives
finitely many bricks of each vector, hence of each total dimension.
Consequently a hypothetical counterexample is brick-discrete and has
rigid bricks of unbounded dimensions. It cannot be strictly wild, since a
full exact representation embedding from the three-arrow Kronecker
algebra supplies an infinite fixed-dimension brick family; see MP-TAU,
`prop:wild`, lines 269–281.

**Almost all bricks of C are faithful.** Mousavand–Paquette,
*Hom-orthogonal modules and brick-Brauer-Thrall conjectures*,
arXiv:2407.20877v2, `arxiv-source.tex`, lines 616–623, prove that a minimal
brick-infinite algebra with infinitely many unfaithful bricks has an
infinite family in one dimension. The preceding paragraph excludes that
case.

**Infinitely many rigid bricks escape the tau-rigid theorem.** By
[Claim 2](../CLAIMS.md#2-almost-all-bricks-tau-rigid-forces-brick-finiteness),
C has infinitely many non-tau-rigid bricks. Delete the finitely many
nonrigid and unfaithful bricks. The remaining infinite family consists of
faithful rigid non-tau-rigid bricks. Each has projective dimension greater
than one, allowing infinite projective dimension: for a module of
projective dimension at most one, rigidity implies tau-rigidity by the
Auslander–Reiten formula. The dual argument gives infinitely many faithful
rigid non-tau-inverse-rigid bricks of injective dimension greater than one.
These two infinite families need not coincide; no assertion about their
intersection is made.

**Constraints on every semibrick.** The extension criterion shows that for
distinct members X,Y of any semibrick, dim Ext^1_C(X,Y)<=1. Each member
has at most three distinct outgoing and at most three distinct incoming
Ext^1-neighbors in that semibrick. Otherwise H(C) fails.

If C admits an infinite semibrick, delete its finitely many nonrigid and
unfaithful members. The undirected Ext^1 graph has degree at most six.
Greedily choosing a vertex and deleting it and its neighbors produces an
infinite independent subset. Thus C admits an infinite semibrick of
faithful bricks whose Ext^1 spaces vanish for every ordered pair, including
equal members.

In particular, if C has infinitely many tau-rigid bricks, MP-TAU's
`prop:nonrigid-g`, lines 357–366, and the quoted Asai theorem give an
infinite semibrick, so this last conclusion follows. If C has only
finitely many tau-rigid bricks, almost all its bricks instead already
have projective dimension greater than one. This dichotomy is a
reduction, not a contradiction.

## The unresolved implication

The ordinary hypothesis has not been shown to force cofinite tau-rigidity
or a fixed-dimension brick family. Mere faithfulness cannot bridge that
gap: the independently recorded
[faithful rigid brick of infinite projective dimension](../../brick-semibrick-bicompact/CLAIMS.md#90-faithful-singular-minimum-rank-contractions-occur-over-brick-finite-algebras)
already refutes that local implication.

Nor does an infinite Ext-orthogonal rigid semibrick contradict finite
dimensionality of the ambient algebra. [Claim 4](../CLAIMS.md#4-an-infinite-ext-orthogonal-rigid-semibrick-in-global-dimension-two)
constructs one over a 21-dimensional algebra. That algebra also has a
four-arrow Kronecker quotient, and hence infinitely many nonrigid bricks;
it is not a counterexample to H(A)=>brick-finiteness. Higher extensions
prevent the rank bound used for tau-rigid sums from applying to it.

The remaining task is to use the global finiteness of the nonrigid bricks
to exclude these unbounded faithful rigid families. Neither the local
homological conditions nor the semibrick extraction presently does so.
In particular, the stronger E-finiteness and finite-tau-rigid-brick
conclusions recorded for a counterexample to Enomoto's conjecture cannot
be imported here: a counterexample to this conjecture might admit an
infinite semibrick.

## Selection check and scope

The local source catalog, brick status map, and settled-conjecture index
were checked before allocation. The public arXiv history still ends at
2606.27063v2, revised 2026-08-19. Focused searches on the rigid-brick
statement found no general closure. On 2026-09-06 the command

```text
uv run python tools/reference_citations.py 2606.27063 --json
```

completed Semantic Scholar's single page with zero citing works; OpenAlex
failed exact-title matching. Coverage is incomplete and this is not a
novelty certification. The extension construction is standard; its proof
here is an agent derivation used for this investigation.

The owner explicitly excluded specific preprojective-algebra brick targets
and asked for a general question already in the four-source pool. This
allocation obeys that direction. Reading the earlier obstruction does not
resume the separately owner-paused Asai–Enomoto campaign. No computational
data, new thread, or manuscript was produced.

## Canonical implications

- Allocate the ordinary rigid-brick conjecture as the fourteenth union
  target, with all finite-dimensional algebras over algebraically closed
  fields as its scope. Keep it open and retain twelve resolutions.
- Record the extension-configuration criterion as a reusable agent claim.
- Record the explicit exclusion of preprojective-brick-specific targets
  in the union mandate and brick ledger.
