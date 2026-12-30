# AR duality under the lattice hypothesis: stopping point and assessment

Date: 2026-10-03T12:32:38+09:00
Agent: Codex (constructing agent)

Status: The AR nonextension argument and kernel-join diagnostic below are
proved/agent, not independently audited or owner-checked. The hereditary
solid-lattice converse remains unresolved. The bounded converse route is
stopped as requested. The alternative question is a recommendation only;
neither its novelty nor its answer has been established.

## 1. AR duality detects the extension, but does not give an ambient map

Let A be a finite-dimensional hereditary k-algebra and suppose explicitly
that L=Sol(M) is a lattice. Suppose, for the attempted contradiction, that
U<V are solid and 0!=f:U->Q=M/V. Put W=V/U and let

    eta: 0 -> W --j--> M/U -> Q -> 0.

Solidity of U makes xi=f^*(eta) nonzero in Ext^1(U,W).
Classical AR duality gives a natural isomorphism

    overline Hom(W,tau U) = D Ext^1(U,W),

where the bar quotients maps factoring through injectives. Choose a
representative h:W->tau U whose associated functional lambda has
lambda(xi)!=0. No assertion that h, its image, or its kernel is canonical
is made; kernels and images depend on a representative in stable Hom.

There is already an exact obstruction to making h into a cotrace map
on M/U: h does not extend across j, even in the injectively stable category.
If h=g j there, naturality says lambda(xi) is the value of the functional
associated to g on j_*(xi). But

    j_*(xi)=f^*(j_*eta)=0,

since pushing an extension along its own left inclusion splits it.
This contradicts lambda(xi)!=0. Thus the AR detector is inherently a
map on the subquotient W, not a supplied map M/U->tau U.

Source: Jiao--Le, *The Auslander-Reiten duality via morphisms determined
by objects*, arXiv:1612.02591v1, local
references/items/arxiv/1612.02591v1/source/arxiv-source.tex, lines 72--79,
137--141, 174--183. These give the classical formula, stable-category
conventions and naturality. The argument above is an elementary
application, not a theorem attributed to that paper.

## 2. Where the lattice hypothesis was actually used

Let K be the preimage in V of ker h, so U<=K<V. The lattice hypothesis,
not torsion generation, supplies

    J = join_L { X in Sol(M) : U<=X<=K }.               (1)

The family is finite and contains U. Since V is a common solid upper
bound, U<=J<=V. These conclusions use the hypothesis precisely.

To use J as a solid cotrace one needs J<=K. Lattice existence does not
supply this preservation of a kernel. An intrinsic join is not an
ambient sum. The following diagnostic satisfies the lattice hypothesis,
and even has an AR-translate as the target of the map.

Take k(1->2->3) and M_0=S_1 direct-sum S_2 direct-sum P_2, with
P_2=[2,3]. Write U_0=S_1 and N=S_2 direct-sum P_2.
The arrow 1->2 acts as zero on M_0. The two summands U_0,N are
Hom-orthogonal in both directions. Projection invariance of solid cuts
therefore gives

    Sol(M_0)=Sol(U_0) times Sol(N).

For N, put C=S_2 (the simple direct summand) and D=soc P_2=S_3.
Then Sol(N)={0,C,D,N}, a four-element Boolean lattice. Indeed, summand
projections and the map P_2->S_2 leave only the additional candidate
C direct-sum D; it is not solid because its quotient is S_2.
Thus Sol(M_0) is an eight-element Boolean lattice.

The almost split sequence 0->S_2->[1,2]->S_1->0 gives tau U_0=S_2.
Let h_0:M_0/U_0=N->tau U_0 be zero on C and the top projection on P_2.
The preimage of its kernel is K_0=U_0+C+D. Both

    X_1=U_0+C,   X_2=U_0+D

are solid and contained in K_0, but their intrinsic join is M_0,
which is not contained in K_0. This is precisely the false kernel
preservation step in (1), tested under an actual lattice hypothesis.

This is NOT a counterexample to the converse or to a stronger AR-specific
kernel lemma: M_0 has compatible nested cuts by the type-A classification,
and h_0 does not detect a nonzero incompatible-pair extension.
It only proves that lattice existence plus an AR-translate target does
not justify the needed kernel preservation. The additional information
lambda(xi)!=0 would have to do substantial new work. No argument using
it to force J<=K, or to produce competing bounds if J escapes K,
was obtained.

The trace alternative has the same missing bridge in a different form.
For I=im h, t_{T(I)}(M) is indeed a solid trace enlargement. But h is
a map from a subquotient of M into tau U; it supplies no nonzero map
I->M or required position relative to U,V. Lattice meets and joins
then exist without the Hom conditions needed to make them competing
bounds. No abstract join was identified with a torsion-generated join.

This is the stopping point. We have not used the lattice hypothesis to
derive a contradiction, and do not claim that AR duality cannot work
with an additional substantive lemma. Vertex deletion is not repeated.

## 3. Research assessment

The positive results remain worthwhile without the converse.

- For rigid hereditary M, actual inclusion of solid cuts forces
  compatibility, every maximal chain is a brick chain filtration, and
  its cover quotients are powers of exceptional bricks (for split kQ).
  This connects a fixed module's order structure to exceptional
  sequences; it is more than a count or a tautological lattice test.
- In equioriented type A, the exact image-closure classification says
  which crossing interval images are missing and gives the unique least
  repair of summand support. It explains both the obstruction and how
  to remove it, independently of multiplicities.
- Source framing is a useful boundary: it shows why brickness or image
  closure alone cannot extend the classification. It is a standard
  transfer, not a source of further novelty.

Claims 37 and 38 retain their reported bounded independent checks; this
note does not upgrade their novelty, formal-verification or owner-check
status.

A substantial known representation-theoretic question these results
might inform is LINEAR REALIZATION of torsion/HN data: which compatible
filtration data can come from one additive central charge, rather than
from a general chain of torsion classes? Igusa's *Linearity of stability
conditions*, arXiv:1706.06986v2, explicitly separates these notions:
local source arxiv-source.tex, lines 151--153, 195--224, 305--336.
Its global equivalences concern finite HN systems/maximal forward
Hom-orthogonal sequences; they do not identify a maximal chain of
Sol(M) with a maximal green sequence of the whole module category.

The proposed connection is therefore a fixed-object testing ground,
not a claimed reduction of any major open conjecture. No assertion
about the current open status of Reineke's conjecture is needed.

## 4. One alternative intrinsic question

For a rigid finite module M over a finite acyclic kQ, does EVERY maximal
chain of Sol(M) occur as the Harder--Narasimhan filtration of M for
SOME single additive central charge

    Z:K_0(mod kQ)->C, with Im Z(S_i)>0 for every simple S_i?

The charge may depend on the chain. The question asks for semistable
successive quotients with strictly decreasing phases; it does not
silently require the entire ambient category to have a finite HN system,
or every brick factor to be stable rather than semistable.

Why this has a realistic payoff: the positive theorem already gives
all candidate filtrations intrinsically, with exceptional brick-power
factors. A realization theorem would connect all those filtrations
to numerical stability. A counterexample with a structural obstruction
would distinguish genuine filtration freedom from what numerical weights
can see. This asks about observable module structure, not another
variant of the lattice converse.

Known input must be used rather than renamed. Li--Liu, *On maximal green
sequences in abelian length categories*, arXiv:1910.06510v2, proves a
crossing-inequality criterion for central-charge realization of maximal
green sequences (official abstract checked; not a full theorem audit).
Igusa also cites this result at source line 250 and bibliography
line 1585. Existing fixed-module numerical theory includes Asai--Iyama's
M-TF fan and Fei's Newton-polytope vertices; the
[September source comparison](2026-09-03-073547-torsion-parts-literature-check.md)
already records their difference from all torsion parts.
In particular the two distinct Kronecker regular simples with equal
dimension vector are an existing nonrigid obstruction, not a new example.

The first discriminating step should be to check whether the exceptional
filtration case already follows from the existing numerical criteria.
If it does, abandon the purported novelty. Otherwise test one concrete
maximal chain structurally, and seek a stable-factor/slope obstruction
or a uniform construction. Merely restating feasibility inequalities
would not count as progress. This note recommends that step but does
not launch a new investigation.

## Links and canonical consequences

- [Rigid hereditary proof](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md)
- [Type-A classification and repair](2026-10-03-111939-equioriented-type-a-solid-lattices-image-closure-and-repair.md)
- [Previous bounded deletion attempt](2026-10-03-121952-minimal-incompatible-cuts-and-sink-deletion-obstruction.md)
- [Jiao--Le, exact version used](https://arxiv.org/abs/1612.02591v1)
- [Igusa, exact version used](https://arxiv.org/abs/1706.06986v2)
- [Li--Liu, abstract-level screening](https://arxiv.org/abs/1910.06510v2)

Record the converse route as stopped following the requested bounded
attempts, with the mathematical question unresolved. Keep the thread
active and Claims 37--39 unchanged. The alternative question is a
recommendation, not an authorized new campaign or novelty-certified
conjecture. No new computations, verification scripts, or data/ outputs.

## Follow-up on the recommended HN comparison

[The authorized primary-source comparison](2026-10-03-125128-rigid-solid-chains-and-hn-realization-source-comparison.md) fixes the central
charge and phase conventions, separates the existing exceptional-heart
and whole-category results, and gives a finite criterion on Sol(M).
Individual numerical visibility is known; universal simultaneous
realization remains unresolved here. The converse route stays stopped.
