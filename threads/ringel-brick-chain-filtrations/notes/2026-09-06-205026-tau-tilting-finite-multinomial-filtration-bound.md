# A multinomial bound for brick chain filtrations in finite type

Date: 2026-09-06T20:50:26+09:00
Agent: codex
Evidence: proved/agent; literature inputs identified below

## Statement and source of the question

Let A be a finite-dimensional algebra over any field k. All modules are
finite-dimensional left A-modules. Write S_1,...,S_r for the simple
isomorphism classes, d_i=[M:S_i], and m=sum_i d_i=length(M). A brick
has division endomorphism ring; no splitting assumption is imposed.
Write b(M) for the number of actual brick chain filtrations

```text
0=M_0 < M_1 < ... < M_t=M,
M_i/M_{i-1} in Filt(B_i),   Hom(B_i,B_j)=0 for i<j,
```

where every factor is nonzero. Put b(0)=1.

**Theorem.** If A is tau-tilting finite, then

```text
b(M) <= m! / (d_1! ... d_r!) <= m!.
```

In particular the factorial bound holds for every module over every
representation-finite finite-dimensional algebra. The bound m! is sharp:
the direct sum of m pairwise nonisomorphic simple modules has exactly m!
brick chain filtrations.

This resolves the finite-type refinement already recorded as open in
`brick-conjectures/STATUS.md` and the Ringel part of this thread's ledger.
It is a locally formulated refinement of Ringel's question, not a formally
labelled conjecture of Ringel. Ringel asks whether a length-m module can
have more than m! brick chain filtrations in *Brick chain filtrations*,
arXiv:2411.18427v4, `bricks5.tex`, lines 613–618. The unrestricted bound
was already refuted by this thread's Kronecker construction. The owner
authorized a pivot away from Sentieri's general question; the selected
seventeenth union target is the finite-type bound above.

## A counting lemma for integral polytopes

Let P be an integral polytope in the coordinate box [0,d] in R^r, where
d is a nonnegative integer vector and both 0 and d are vertices. An
increasing edge path is a sequence of vertices from 0 to d whose
successive segments are edges and whose differences are coordinatewise
nonnegative and nonzero.

**Lemma.** The number of increasing edge paths in P is at most
(sum_i d_i)!/product_i d_i!.

**Proof.** We first replace each increasing edge [u,v] by a path of
positive coordinate unit steps from u to v such that no intermediate
lattice point is a vertex of P. These replacements are fixed once for
each increasing edge.

Put delta=v-u. If delta has only one nonzero coordinate, every internal
point of its unique coordinate path lies in the relative interior of
the edge, so none is a vertex of P.

Otherwise choose a linear functional theta exposing exactly [u,v], with
theta nonzero on at least one coordinate in the support of delta.
Here is why such a choice exists, including when P is not full
dimensional. The normal cone of an edge has dimension r-1 and linear
span delta-perp. Functionals exposing exactly the edge are its relative
interior. If all of these vanished on every coordinate in supp(delta),
their span would lie in a coordinate subspace of dimension
r-|supp(delta)| <= r-2, a contradiction. Choose one outside that
subspace. Since theta(delta)=0 and delta is positive on its support,
both positive and negative coordinate values of theta occur there.

Order the delta_i copies of each coordinate step as follows: all steps
with positive theta-value first, then the steps with zero value, then
all steps with negative value. Every nonempty proper prefix has
strictly positive theta-value. Before the negative steps this is
immediate; during them the prefix value is the negative of the sum of
the strictly negative remaining steps. Consequently every intermediate
point x satisfies theta(x)>theta(u), whereas theta(y)<=theta(u) for
all y in P. These intermediate points lie outside P, and in particular
are not vertices of P.

Concatenate the chosen replacements along an increasing edge path.
The result is a coordinate unit-step path from 0 to d. Its lattice
points that are vertices of P are exactly the vertices of the original
edge path, in order. Thus the original path can be recovered, and this
construction is injective. There are precisely
(sum_i d_i)!/product_i d_i! coordinate unit-step paths in the box. This
proves the lemma. The case d=0 has one empty path. ∎

The replacement paths need not lie in P. Their deliberate avoidance of
other vertices is what makes the encoding injective. Simply refining
an arbitrary chain of comparable lattice points would not give this
argument.

## Filtration steps are polytope edges

Identify K_0(mod A) with Z^r using the simple classes. Define

```text
P(M) = conv{[U] : U is an A-submodule of M}.
```

This is an integral polytope contained in [0,d], and its unique
coordinatewise minimum and maximum are 0 and d. For a torsion class T,
write t_T(M) for its largest submodule of M belonging to T.

We use the following checked literature statement. If A is tau-tilting
finite, the map

```text
T |-> [t_T(M)]
```

takes torsion classes onto the vertices of P(M). When U<T is a cover,
the two images either coincide or are the endpoints of an edge. A
submodule whose class is one of these vertices is uniquely determined
by that class. These assertions follow from the normal-fan contraction
theorem of Aoki–Higashitani–Iyama–Kase–Mizuno and its preceding
uniqueness lemma; exact locators are below. Their theorem works over
any field. Their g-finiteness is tau-tilting finiteness; all torsion
classes are then functorially finite. The Hasse-quiver orientation in
their statement points downwards; here paths are read upwards.

Fix a brick chain filtration as in the theorem. Let

```text
T_i = T(B_1,...,B_i),
U_i = T_i intersect {X : Hom(X,B_i)=0},
```

where T(-) denotes the torsion class generated by the displayed modules.
The Hom condition gives T(B_1,...,B_{i-1}) subset {}^perp B_i.
Ringel's Proposition 7.3 therefore gives a torsion-class cover
U_i<T_i labelled by B_i. We claim that its two torsion parts in M are
exactly M_{i-1} and M_i.

First M_i belongs to T_i, and Hom(T_i,M/M_i)=0: the quotient is
filtered by later bricks, and Hom-vanishing passes through extensions
and quotients on the source side and extensions on the target side.
Thus t_{T_i}(M)=M_i.

Second M_{i-1} belongs to U_i. Hence

```text
M_{i-1} subset t_{U_i}(M) subset M_i.
```

Every object X of U_i has Hom(X,B_i)=0, and therefore
Hom(X,M_i/M_{i-1})=0, since that quotient is filtered by B_i.
In particular the natural map t_{U_i}(M) -> M_i/M_{i-1} vanishes.
This proves t_{U_i}(M)=M_{i-1}.

The endpoints differ, so the contraction theorem makes
[[M_{i-1}],[M_i]] an edge of P(M). Doing this for every i associates
an increasing edge path to the original brick chain filtration. Vertex
uniqueness recovers every actual submodule M_i from its class. The
association is therefore injective, including for filtrations with
different numbers of steps.

Applying the integral-polytope lemma proves the stated multinomial
bound. Representation-finite algebras are tau-tilting finite, giving
the asserted consequence. For the sharpness example, every brick
factor of a semisimple module is simple, so its m distinct simples can
occur in any of the m! orders, each giving one actual filtration. ∎

## Checked inputs and literature comparison

1. Claus Michael Ringel, *Brick chain filtrations*,
   [arXiv:2411.18427v4](https://arxiv.org/abs/2411.18427v4), source
   `references/items/arxiv/2411.18427v4/source/bricks5.tex`.
   The definition is at lines 169–179; the original counting questions
   at 613–618; Proposition 7.3 and its proof at 1069–1086. The latter
   applies to every class X contained in {}^perp B, exactly as used
   here. Complete-chain extension and the unique induced filtration
   at 1592–1655 give an alternative derivation of the edge-path map.
2. Toshitaka Aoki, Akihiro Higashitani, Osamu Iyama, Ryoichi Kase and
   Yuya Mizuno, *Fans and polytopes in tilting theory I: Foundations*,
   [arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4), source
   `references/items/arxiv/2203.15213v4/source/arxiv-source.tex`.
   The any-field scope and Newton polytope are at 3232–3255;
   Lemma `inequalities of theta`, including submodule uniqueness,
   at 3260–3295; the torsion-part equivalence relation and edge
   orientation at 3339–3365; Theorem `normal fan is coarsening` and
   its proof at 3370–3428. Its part (c) is exactly the needed
   contraction of the two-term-silting Hasse quiver. The g-finite
   convention and the functorial-finiteness equivalence are at
   1248–1263. The source attributes earlier polytope results to Fei;
   no claim of novelty is made for the contraction or vertex facts.

The local source catalog was checked before discovery. On 2026-09-06
the public arXiv histories still ended at these v4 sources. The command
`uv run python tools/reference_citations.py 2411.18427 --json` retrieved
all five Semantic Scholar citing works. Its OpenAlex branch failed on
a stale extracted catalog title; rerunning
`uv run python tools/reference_citations.py 'Brick chain filtrations' --provider openalex --json`
completed and returned zero citing works.

The five identified sources were checked locally for filtration-count
claims: Wang 2608.00395v1, Asai–Iyama–Mousavand–Paquette 2506.13602v2,
Mousavand–Paquette 2508.11789v1 and 2311.14863v3, and Nasr-Isfahani
2511.12198v3. The Asai et al. paper discusses increasing Newton-polytope
paths, at source lines 1375–1425, in connection with brick-directed
algebras. No matching factorial or multinomial upper bound was found
in these sources or in the focused public searches. This is a limited
selection check, not publication-novelty certification.

## Proof audit and scope

The authoring agent checked the following load-bearing points: actual
submodules rather than filtration types are counted; a single torsion
cover realizes each entire homogeneous factor; the cover can contract
only when its two torsion parts coincide, which does not happen here;
coordinate replacement is reversible by its visited polytope vertices;
axis-parallel edges and lower-dimensional polytopes are included.
Composition multiplicities are used rather than k-dimensions, so no
splitness or algebraic-closure hypothesis enters the bound.

For a one-simple algebra the formula gives b(M)=1. For a length-two
brick with distinct simple factors its triangular submodule polytope
has the direct edge and the two-edge path, matching its two brick
chain filtrations. The known Kronecker counterexamples are outside
the tau-tilting-finite hypothesis. No computational evidence is needed
or asserted, and no data file was produced. This is an agent proof,
not an independent or owner-checked proof.

## Canonical implications

The finite-type factorial refinement is resolved positively over every
field, with the stronger multinomial bound. Record it as Claim 63 in
the owning Ringel strand. Existing distributive and direct-sum claims
apply beyond tau-tilting finite algebras, and the Nakayama formulas and
support factorial bound are stronger in another direction; none is
subsumed. The general Ringel bound remains refuted.

This is the thirteenth union resolution among seventeen allocations:
nine positive and four negative. Sentieri's general question remains
open after the owner's pivot. No new thread or manuscript edit is
part of this checkpoint.
