# Liu's component question and the limit of numerical mesh arguments

Date: 2026-09-10T11:49:25+09:00
Agent: /root
Status: proved/agent for the obstruction below; FDA23-064 remains open

## Allocation and exact source

The owner requested another eligible union problem and a fresh resolution
goal after the derived tensor counterexample. Allocation 44 selects
FDA23-064, the following assertion for all finite-dimensional algebras over
algebraically closed fields:

> If a stable Auslander–Reiten component contains infinitely many
> nonisomorphic modules of one composition length, it has shape Z A∞.

There is no restriction to tame, self-injective, monomial, or finite-global-
dimension algebras. A proof for a proper algebra class, a numerical translation
quiver, or a finite calculation does not resolve this allocation. The broader
goal permits other eligible targets and pivots. The entire parallel classical
pool and the other exclusions in UNION-PROGRAM.md remain binding.

The frozen Atlas statement is Conjecture 14.40, p. 271, attributed to
Shiping Liu, *Shapes of connected components of the Auslander-Reiten
quivers of Artin algebras*, in *Representation theory of algebras and
related topics* (Mexico City, 1994), CMS Conference Proceedings 19,
AMS, 1996, pp. 109–137. The original is Problem 2, p. 131.
Liu defines stable components as components of the full subquiver obtained
by deleting the translates of projectives and injectives (pp. 120–121).
The assertion above uses that original convention; it includes regular
components of the whole Auslander–Reiten quiver.

The local source is the Benson volume
`maths-papers/ba/bautista-martinezvilla-pena/representation-theory-of-algebras-and-related-topics.pdf`.
Its existing derivative is
`references/derived/text/bautista-martinezvilla-pena-representation-theory-related-liu-shapes.ocr.txt`.
PDF pp. 143–144, printed pp. 130–131, were checked against rendered source
images: Proposition 5.2 and Theorem 5.3 cover repetition in one τ-orbit;
Problem 2 expressly removes that hypothesis. The source convention is finite
right modules. Composition length is the number of simple factors.

The owning status index, ledger, claim catalog, and notes contained no
resolution or competing allocation. The public Atlas still displays the
question. The forward-citation query for the correctly spelled title did
not match a provider record. Repeating the query with Semantic Scholar's
printed misspelling “Auslansder-Reiten” retrieved all 28 reported citations,
merged to 27 records. That record incorrectly lists 2004 and Maurice
Auslander as a coauthor; it is used only as a discovery lead. OpenAlex did
not match either spelling. Thus coverage and publication priority are not
certified. The two query outputs are preserved as
`data/fd-atlas-problem-resolution/liu-components/citations.json` and
`data/fd-atlas-problem-resolution/liu-components/citations-provider-spelling.json`.
Their respective queries, run from the repository root, were:

```sh
uv run python tools/reference_citations.py 'Shapes of connected components of the Auslander-Reiten quivers of Artin algebras' --json
uv run python tools/reference_citations.py 'Shapes of Connected Components of the Auslansder-Reiten Quivers of Artin Algebras' --json
```

These files preserve literature-discovery responses, not mathematical
certificates. Repeating a query may give different provider coverage.

The plausible later lead Liu–Xu, *Auslander–Reiten components with bounded
short cycles*, arXiv:1701.02794v1 (still the current arXiv version), concerns
an additional bound on the depths of maps in short cycles. Its source
`arxiv-source.tex`, lines 475–541, gives finite sections and finitely many
τ-orbits under that bound. It does not remove the hypothesis in Problem 2.
Other citation titles concern morphism degrees, tilted components, infinite
quivers, or complexes; no exact settlement was identified in this screening.

## A branching numerical model

Let F be the free group on a,b. Give its Cayley tree Δ the arrows
g→ga and g→gb. Each vertex has two incoming and two outgoing arrows.
Let h:F→Z send both generators to 1. The repetition quiver Γ=ZΔ has
vertices (n,g), translation τ(n,g)=(n−1,g), and arrows

    (n,g) → (n,ga),       (n,ga) → (n+1,g),
    (n,g) → (n,gb),       (n,gb) → (n+1,g).

All valuations are one. This is a connected locally finite stable
translation quiver. Put t(n,g)=3n+h(g). Every arrow increases t by either
one or two, so Γ has no oriented cycle. Every vertex has four immediate
predecessors, so Γ is not Z A∞.

Define integers L_t for all t∈Z by

    L_0=2,  L_1=3,  L_(t+1)=3L_t−L_(t−1),  L_(−t)=L_t.

Equivalently, if r=(3+sqrt(5))/2, then L_t=r^t+r^(−t). In particular
all L_t are positive integers, L_t grows strictly with |t|, and
L_t≥|t|+2. Assign ℓ(n,g)=L_(t(n,g)).

**Theorem.** This assignment has all the following properties:

1. Every mesh satisfies ℓ(x)+ℓ(τx)=Σ_(y→x)ℓ(y).
2. Infinitely many vertices have value two.
3. Every τ-orbit contains only finitely many vertices below any fixed value.
4. For every d≥1, every directed path contains at most 2^d vertices of
   value at most d, including nonconsecutive vertices.
5. For every arrow x→y, 1/9≤ℓ(y)/ℓ(x)≤9.

**Proof.** The polynomial identity

    z³−2z²−2z+1 = (z+1)(z²−3z+1)

gives L_t+L_(t−3)=2L_(t−1)+2L_(t−2). At a vertex of height t,
the four predecessors have heights t−1,t−1,t−2,t−2, and the translate
has height t−3. This proves the mesh equation.

The distinct vertices (0,(ab^(-1))^j), j≥0, all have height zero,
hence value two. Along a fixed τ-orbit the height changes by three
at each step and tends to opposite infinities at its two ends, proving (3).

Along any directed path the integer height increases strictly. If d≥2,
the inequality L_t≥|t|+2 leaves at most 2d−3 allowable heights;
2d−3≤2^d. For d=1 there are none. This proves (4), which is stronger
than the numerical count restriction along sectional paths used with
Harada–Sai. Finally adjacent L-values have ratio between 1/3 and 3;
an arrow changes height by at most two. This gives (5). QED.

The theorem is an exact infinite construction, with an analytic proof.
It uses no finite enumeration or floating-point calculation. There is no
claim that Γ,ℓ is realized by modules over a finite-dimensional algebra.
In particular it is not a counterexample to Liu's question. It refutes
the proposed purely numerical implication from mesh additivity, bounded
adjacent ratios, finite bounded subsets in individual τ-orbits, and the
sectional-path count bound to the conclusion Z A∞.

## Why the unbranched calculation behaves differently

For comparison, suppose a regular component of the whole module-category
quiver is the unvalued quiver Z A∞∞. Use grid coordinates (i,j)∈Z²,
arrows in the positive coordinate directions, and τ(i,j)=(i−1,j−1).
The actual composition-length function satisfies

    ℓ(i,j)+ℓ(i−1,j−1)=ℓ(i−1,j)+ℓ(i,j−1).

Consequently ℓ(i,j)=u(i)+v(j). Fixing one coordinate and using positivity
shows that both integer sequences u and v are bounded below. They attain
minima, say at i₀,j₀. Any vertex of length at most d belongs to

    {i : ℓ(i,j₀)≤d} × {j : ℓ(i₀,j)≤d}.

Each coordinate line is sectional. A sectional path contains at most 2^d
vertices of length at most d: otherwise compose its irreducible maps
between 2^d+1 selected short modules. Harada–Sai makes that composite
zero, whereas the sectional-path theorem of Igusa–Todorov makes it nonzero.
The latter is quoted as Liu's Proposition 1.1, printed p. 111, PDF p. 124,
checked against the source image. The bound 2^d is a safe, nonsharp version
of Harada–Sai.

Thus this regular component contains at most 4^d modules of composition
length at most d. This argument requires the full regular component and
unvalued grid: deleting outside middle summands from a stable-part component
would replace mesh equalities by inequalities. It gives a useful positive
case, not the universal assertion.

A subsequent source check at 2026-09-10T12:04:10+09:00 identifies the
qualitative finiteness conclusion as already known. Eugenia Marmolejo and
Claus Michael Ringel, *Modules of bounded length in Auslander-Reiten
components*, Archiv der Mathematik 50 (1988), 128–133,
DOI 10.1007/BF01194570, prove more: under their regular-component
hypotheses, a covering ZΔ→Γ with Δ finite acyclic, A∞∞, B∞, C∞, or D∞
forces finite fixed-length subsets and a finite covering. For a regular
component of a full finite module category their hypotheses hold: there
are nonzero maps from a projective into the component and from the
component to an injective, and τ has a uniform multiplicative length
bound. Apply the left-module statement to the opposite algebra for our
right-module convention. This ingredient is proved/literature; it is not
a new resolution in this campaign. Our argument above retains its direct
proof and explicit 4^d bound, without a publication-priority assertion.

The exact source is the Benson item
`maths-papers/ma/marmolejo-ringel/modules-of-bounded-length-in-Auslander-Reiten-components.pdf`;
the derivative is
`references/derived/text/marmolejo-ringel-bounded-length-components.txt`.
The hypotheses on printed p. 128, Proposition on p. 129, and grid and
folding proofs on pp. 131–132 were checked against images of PDF
pp. 1–2,4–5. In particular Z D∞ is not an available regular-component
counterexample route either. This source's regular-component hypotheses
must not be silently transferred to Liu's more general stable-part
convention.

## Remaining issue

The original theorem handles repetition in a fixed orbit. The grid argument
handles one unbranched shape. Neither controls bounded modules that escape
through infinitely many branches, and the exact numerical model shows that
the usual length tests cannot supply that control by themselves. A positive
proof must use additional module-category structure, such as the maps from
the finite projective generator. A negative answer must realize the required
connected component in one finite-dimensional algebra, not just specify a
translation quiver.

The [one-point-extension calculation](2026-09-10-115531-one-point-extensions-change-the-old-irreducible-maps.md)
closes the local almost split sequence calculation, but leaves a global
problem: the old bounded family may separate into different new components.
The existing numerical obstruction, the source-covered unbranched and
single-fork cases, and the loss of old irreducible maps leave no justified
full-resolution claim. Increasing a finite neighbourhood of an example
would not certify either infinitely many connected bounded modules or its
global shape. The next worthwhile construction step requires a uniform
description of the new component; failing that, the broad mandate permits
selection of another eligible pool problem. No change of owner direction
or additional permission is needed for that decision.

## Canonical implications

Allocation 44 is active and unresolved. The new goal remains active; there
are 44 union allocations and 33 resolutions, 16 positive and 17 negative.
The previous tensor resolution retains its scope. The parallel classical
campaign and every owner exclusion are unchanged.
