# Source framing transfers solid posets by adjoining one greatest element

Date: 2026-10-03T11:53:52.944236+09:00
Agent: Codex (GPT-6)
Status: proved/agent, elementary consequence of standard generating source
framing. Symbolic over every field; not independently audited or
owner-checked. No novelty claim, computation, or data output.

## 1. Purpose and provenance

The length-five hereditary brick counterexample is an instance of a general
elementary transfer, not a phenomenon requiring further small examples.
This note supplies the transfer proof, including zero and full cases,
then consolidates its boundary with the reviewed positive results.

The source-framing construction is standard; see Engel--Reineke,
Smooth models of quiver moduli,
[arXiv:0706.4306v2](https://arxiv.org/abs/0706.4306v2), Section 3.
Local source:
references/items/arxiv/0706.4306v2/source/smoothmodels210208.tex,
222--229 (one new dimension-one source and arrows), 252--267
(framing pairs and subrepresentations), and 524 (generation condition).
Their moduli setup is over C (135). The argument here uses only
linear algebra and arrow commutativity and proves its field scope
directly. The exact solid-poset consequence is not claimed to be a
named published theorem, or a new theorem.

## 2. Construction, field scope, and hereditaryness

Let k be any field, Q a finite acyclic quiver, and M a finite-dimensional
representation of Q with maps in the arrow direction. Choose finite
families of vectors

    m_{i,1},...,m_{i,r_i} in M_i,

whose images generate M as a Q-representation. Such a choice always
exists: take a k-basis of each nonzero M_i. A smaller generating family
also works. No genericity, algebraic closure, or infinite-field
assumption is involved.

Adjoin one vertex infinity and, for each selected vector, one arrow

    beta_{i,j}: infinity -> i.

Keep every old arrow. Let Qhat be this finite quiver, and define E by

    E_infinity=k,   E_i=M_i for old vertices,
    E_alpha=M_alpha for old arrows,
    E_beta(i,j)(1)=m_{i,j}.

There are NO algebra relations, old or new. The matrices may annihilate
some paths or make two path actions equal on E; these are properties of
the representation, not imposed relations in kQhat.

A directed cycle through infinity is impossible because no arrow enters
infinity. All other directed cycles would lie in Q. Thus Qhat is finite
and acyclic, and kQhat is finite-dimensional hereditary.

Regard M as the actual subrepresentation Mbar of E with zero at infinity
and the full old spaces. Thus E/Mbar is the new simple S_infinity, and
Mbar is always a proper submodule, including when M=0.

## 3. End(E)=k and all proper submodules

Every endomorphism f of E has f_infinity=lambda id_k for some lambda in k.
Commutativity with beta_{i,j} gives

    f_i(m_{i,j})=lambda m_{i,j}.

Since f commutes with every old arrow, it acts by lambda on every
path image of these vectors, hence on their spans. The chosen vectors
generate M, so f_i=lambda id_{M_i} at every old vertex. Conversely every
scalar is an endomorphism. Consequently End(E)=k and E is a brick.

If W<=E has W_infinity=k, its old spaces contain every m_{i,j}; being
a subrepresentation, they contain all their path images and hence all
of M. Thus W=E. Every proper submodule has W_infinity=0.
Conversely every Q-submodule U<=M extends by zero at infinity to a
submodule Ubar of E, because all new source spaces in its domain are zero.

Therefore the entire submodule poset of E, not only its solid part, is
Sub_Q(M) with one new greatest element E adjoined.

The generation assumption is essential: if the chosen vectors generate
only a proper submodule G<M, then (k,G) is a proper subrepresentation
with nonzero infinity component. Merely adding a source without a
generating framing does not prove the transfer.

## 4. The Hom identity and exact solid-poset transfer

For ANY Q-submodules U,V<=M, restriction to the old vertices gives a
canonical k-linear isomorphism

    Hom_{Qhat}(Ubar,E/Vbar) ~= Hom_Q(U,M/V).           (1)

Indeed, a morphism on the left has at infinity the unique zero map
0->k. For each new arrow, its commutativity equation has zero on both
sides: the source representation Ubar has zero new arrow maps, and
the infinity component of the morphism is zero. The other equations
are precisely those defining a Q-map U->M/V. Every such Q-map extends
uniquely by zero, proving both directions of (1).

Taking V=U shows that Ubar is solid in E if and only if U is solid
in M. Since all proper submodules arise this way and E itself is solid,

    Sol_{Qhat}(E) ~= Sol_Q(M) with one new greatest element E.    (2)

The identification preserves ACTUAL inclusions: it is extension by
zero on the new source.

Boundary cases are explicit:

- U=0: both sides of (1) for V=U are zero, and 0 is solid.
- U=M: E/Mbar=S_infinity and Hom(Mbar,S_infinity)=0 by disjoint
  vertex support. Thus the old greatest element M becomes a proper
  solid submodule Mbar of E.
- The full new module E is solid because Hom(E,0)=0.
- If M=0, use no new arrows. E=S_infinity, End(E)=k,
  Sol(M)={0}, and Sol(E)={0,E}; (2) still holds.

For U<=V in Sol(M), (1) also identifies the nested-cut compatibility
spaces Hom(Ubar,E/Vbar) and Hom(U,M/V).
The only additional nested pairs involve E as upper member; their
target E/E is zero. Thus the condition

    all nested solid U<=V have Hom(U,M/V)=0             (K)

is preserved and reflected by generating source framing.

## 5. Consequences, with the limits stated

Adjoining one new greatest element preserves and reflects the lattice
property. In one direction the old solid poset is the principal interval
[0,Mbar] in Sol(E), so if Sol(E) is a lattice, so is Sol(M).
Conversely, if Sol(M) is a lattice, its old operations remain valid
after adjoining a new greatest element, with U join E=E and
U meet E=U. Thus

    Sol(E) is a lattice iff Sol(M) is a lattice.        (3)

Also add(E) is image-closed: by End(E)=k and Krull-Schmidt, its objects
are finite sums E^r and its maps are scalar matrices. Row/column
reduction shows every image is E^s. Equivalently,

    Fac(E) intersect Sub(E)=add(E),

since any object in the left side is the image of E^r ->> Z -> E^s.

Therefore, across varying finite acyclic quivers, restricting M to a
brick (hence indecomposable) with image-closed add(M) does not remove
the intrinsic solid-lattice problem: up to the harmless new greatest
element, every finite path-algebra example already occurs in that class.
These hypotheses ALONE cannot be sufficient. This does not say that no
classification using additional information is possible, nor does it
extend type-A necessity to arbitrary hereditary algebras.

Take the already known A3 module M=I[1,2] direct-sum I[2,3].
Choose one generator at vertex 1 and the top generator of I[2,3] at
vertex 2. Then Qhat has exactly arrows 0->1,0->2,1->2,2->3, and E
is precisely the length-five brick in the
[earlier complete counterexample](2026-10-03-114844-image-closure-fails-for-a-hereditary-brick.md).
Thus that example is explained by (2), not a reason to collect more
framed counterexamples.

No new counterexample or theorem number is needed. Claim 39 is
consolidated around this standard elementary mechanism and retains
the explicit small witness.

## 6. Consolidated positive results and the meaningful remaining question

Three positions now have distinct explanations.

1. Hereditary and rigid M: all nested solid cuts are compatible,
   and Sol(M) is a finite lattice. The proof kills
   Ext^1(U,V/U) for nested solid U<=V. Covers have rigid brick-power
   quotients and maximal chains have the established brick-chain
   structure.
   [Full proof](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md);
   [reported bounded review](2026-10-03-105539-rigid-solid-lattice-review-and-prior-art-boundary.md).

2. Equioriented type A, arbitrary M: lattice existence is equivalent
   to compatibility of all nested solid cuts and to intersection-closed
   interval support, equivalently image-closed add(M).
   The least support repair is forced by missing interval images.
   [Full proof](2026-10-03-111939-equioriented-type-a-solid-lattices-image-closure-and-repair.md);
   [reported bounded review and prior-art boundary](2026-10-03-114100-type-a-solid-lattice-review-and-bounded-prior-art.md).

3. Arbitrary finite acyclic Q: brickness, indecomposability and image
   closure alone are no simplification, by source framing.
   This statement and the transfer proof are proved/agent, not covered
   by either of the preceding independent reviews.

A genuine remaining structural question is:

    For a finite module M over a finite-dimensional hereditary algebra,
    does Sol(M) being a lattice force (K)?

Equivalently, can there be an intrinsic solid lattice containing nested
solid cuts that cannot belong to one compatible filtration?
The forward implication (K)=>lattice is already elementary in the
finite-length setting. The reverse is known in the reviewed
equioriented type-A classification, while the rigid theorem gives (K)
directly. No converse for general hereditary M is asserted.

This asks whether the Hom/extension obstruction necessarily creates
an ORDER obstruction to joins or meets. For nested solid U<=V, the
sequence

    0 -> V/U -> M/U -> M/V -> 0

gives an injection

    Hom(U,M/V) -> Ext^1(U,V/U),

because Hom(U,M/U)=0. The rigid argument annihilates this extension
group; the type-A argument turns a surviving map into a persistent
missing-image obstruction. The unresolved issue is whether a nonzero
such map can coexist with a lattice by a different repair mechanism.

The question is not settled by source framing: (1)--(3) preserve BOTH
sides. It is not another hypothesis about End(M) or add(M), and it
distinguishes intrinsic order from compatibility of filtration cuts.
It should be screened against existing examples and primary literature
before attack. It is a proposed next question, not a conjecture,
a prior-art-certified open problem, or an authorized new campaign.
No search for further examples is performed here.

## Canonical implications

Consolidate Claim 39 around the framing transfer and its hereditary
image-closure boundary; do not append another claim merely for the
standard construction. Preserve the exact scopes and review statuses
of Claims 37 and 38. Reorganize the overview around the two positive
mechanisms and the framing boundary, and record the proposed
compatibility-versus-lattice question with its unresolved status.

## Follow-up

The authorized bounded attack is recorded in
[the ambient-submodule obstruction note](2026-10-03-121114-solid-lattice-converse-and-the-ambient-submodule-obstacle.md).
The finite-dimensional hereditary converse remains unresolved; the note
rules out an Ext^2-only proof and explains why a hereditary tube chain
does not transport as a lattice counterexample into the ambient module category.
