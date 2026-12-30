# Algebraically closed Dynkin theorem and componentwise reduction

Date: 2026-08-11T15:03:01+09:00
Agent: codex
Type: proof and structural reduction
Campaign: grothendieck-monoid-cancellation
Status: proved/agent

## Results

### Algebraically closed Dynkin theorem

Let `k` be any algebraically closed field and let `Q` be a possibly
disconnected Dynkin quiver. If `E` is a full additive subcategory of
`rep_k Q` closed under direct summands and extensions, then the ambient
dimension-vector map induces an isomorphism

`M(E) -> { dim X : X in E }`.

In particular, `M(E)` is cancellative. This upgrades the previously recorded
argument over `C` to every algebraically closed field, without a
characteristic restriction.

### Componentwise theorem for representation-directed algebras

Let `k` be algebraically closed, let `A` be a basic representation-directed
finite-dimensional `k`-algebra, and let `E` be a full additive subcategory of
`mod A` closed under direct summands and extensions. Fix a dimension vector
`d`. If `X,Y in E` lie in the same irreducible component of `Rep_A(d)`, then

`[X]=[Y]` in `M(E)`.

Thus, for a representation-directed algebra, failure of injectivity of
`M(E) -> { dim X : X in E }` can only compare objects lying in distinct
irreducible components of the same representation variety.

Both conclusions are agent deductions from the cited degeneration theorem;
the exact Grothendieck-monoid statements were not located in the literature
checked here. Their evidence status is `proved/agent`.

## Literature input

Klaus Bongartz, *On Degenerations and Extensions of Finite Dimensional
Modules*, Advances in Mathematics 121 (1996), 245--287, fixes an arbitrary
algebraically closed field at
`references/derived/text/bongartz-degenerations-extensions.txt`, lines 23--31.
Its abstract and introduction state that, for representation-directed
algebras, every minimal degeneration is obtained from an exact sequence whose
middle term is the more generic module and whose end terms sum to the
degeneration; see lines 15--20 and 192--200. More explicitly, Corollary 4.2
and Lemma 4.3 give equality of the extension and degeneration orders and the
minimal-degeneration replacement, at lines 793--826. The hypotheses and
formulas on published page 260 were also checked visually against the Benson
original. No characteristic-zero hypothesis occurs.

For the geometric boundary, Grzegorz Bobiński and Jan Schröer, *Algebras with
irreducible module varieties I*, arXiv:1709.05841v1, work over an
algebraically closed field and define geometric irreducibility by requiring
all fixed-dimension connected components to be irreducible; see local TeX
`references/items/arxiv/1709.05841v1/source/arxiv-source.tex`, lines 295--304
and 328--353. Their Theorem 1.2 states that a bound quiver algebra without
loops is geometrically irreducible if and only if it is hereditary; see lines
365--380 (proved again at lines 1394--1460).

## Proof of the componentwise theorem

Write `G_d=product_i GL_{d_i}(k)` for the base-change group. It is connected,
so it preserves each irreducible component of `Rep_A(d)`. Since `A` is
representation-finite, the variety has only finitely many `G_d`-orbits. If
`C` is an irreducible component, it cannot be the union of the finitely many
proper closed subsets obtained as orbit closures. Hence one orbit is dense in
`C`. It is unique, because a dense locally closed orbit is open in `C` and two
disjoint nonempty open subsets of an irreducible space cannot occur. Denote a
representative by `G_C`.

Use the convention `M <=_deg N` when the orbit of `N` lies in the closure of
the orbit of `M`. For any `X in C`, representation-finiteness gives a
saturated chain

`G_C=M_0 <_deg M_1 <_deg ... <_deg M_r=X`.                 (1)

Consider one minimal step `M_i <_deg M_{i+1}`. Bongartz's theorem supplies
modules `U,V,Z,W` and a short exact sequence

`0 -> U -> Z -> V -> 0`                                   (2)

such that

`M_i = Z direct-sum W`,
`M_{i+1} = U direct-sum V direct-sum W`.                   (3)

Suppose, working backward, that `M_{i+1}` belongs to `E`. Closure under
direct summands gives `U,V,W in E`; extension closure and (2) give `Z in E`.
Thus `M_i in E`, and the induced conflation gives

`[M_i]=[Z]+[W]=[U]+[V]+[W]=[M_{i+1}]` in `M(E)`.           (4)

Starting from `X`, backward induction along (1) proves
`G_C in E` and `[X]=[G_C]`. Applying the same argument to `Y in E cap C`
gives `[X]=[G_C]=[Y]`, as required.

## Dynkin consequence

For a Dynkin quiver `Q`, each fixed-dimension representation variety is the
affine space

`Rep(Q,d)=product_{a:i->j} Mat_{d_j x d_i}(k)`.

It is irreducible, and `Q` is representation-finite and
representation-directed. The componentwise theorem therefore says that any
two objects of `E` with the same dimension vector have the same class in
`M(E)`. Since every monoid element is represented by a direct sum, the
dimension-vector map is injective; its image is its dimension-vector monoid.
This proves the algebraically closed Dynkin theorem.

## Why this does not settle bound representation-directed algebras

The proof gives one canonical monoid class per irreducible component, not one
class per dimension vector. Bound representation-finite algebras may have
reducible `Rep_A(d)`, so objects in distinct components are not joined by a
common generic orbit.

Nor can this gap be removed by assuming all representation varieties of a
loopless bound algebra are irreducible: Bobiński--Schröer's theorem then forces
the algebra to be hereditary. A representation-directed basic algebra has no
loops (a self-extension of a simple would give a cycle of nonisomorphisms
through its length-two middle term). Hence, within the representation-directed
class, global geometric irreducibility recovers only the hereditary case. The
new live question is whether torsion or torsion-free closure nevertheless
identifies the generic modules of distinct components.

No assertion is made here about non-algebraically-closed descent in Dynkin
types `D` and `E`.

## Canonical implications

- The all-Dynkin claim is valid over every algebraically closed field, not only
  over `C`.
- For representation-directed algebras, the cancellation problem is reduced
  to cross-component comparisons in fixed dimension.
- Requiring global irreducibility does not enlarge the loopless
  representation-directed theorem beyond the hereditary case.
- The universal representation-finite torsion(-free) question remains open.
