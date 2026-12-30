# The solid-lattice converse and the ambient-submodule obstacle

Date: 2026-10-03T12:11:14+09:00
Agent: Codex (constructing agent)

Status: The finite-dimensional hereditary question remains unresolved in this
investigation. The symbolic boundary below is proved/agent, not independently
audited or owner-checked. No novelty certification is claimed.

## 1. Exact question and the existing boundary

For a finite right module M over a finite-dimensional hereditary algebra A,
write Sol(M)={U<=M : Hom_A(U,M/U)=0}, with actual inclusion order. Does
Sol(M) being a lattice force

    Hom_A(U,M/V)=0 for every solid U<=V?                 (K)

The converse (K)=>lattice is already proved in the finite-length setting.
The rigid hereditary theorem and equioriented type-A classification remain
the two positive cases. Source framing preserves both properties and has
only its established transfer role.

The September note already records the uniserial word 1/2/1 over
k(1<->2)/(ab), whose four submodules are solid but whose socle and radical
are incompatible. That finite-dimensional algebra is not hereditary.
Below we reuse this familiar mechanism inside a hereditary length category;
this is not a newly discovered word example.

The result rules out an Ext^2-only proof, but does not answer the stated
finite-dimensional-algebra question.

## 2. A hereditary length category with a four-element counterexample

Let k be any field and C the category of finite-dimensional nilpotent
representations of the oriented two-cycle p --a--> q --b--> p.
Take N_p=kx+ky, N_q=kz, with a(x)=0, a(y)=z, b(z)=x.

There are exactly four subobjects:

    0 < U=(kx,0) < V=(kx,kz) < N.

If the q-space is zero then the p-space lies in ker(a)=kx. If the
q-space is kz then the p-space contains im(b)=kx, so it is kx or N_p.

All four are solid. A map U->N/U must send x to a vector killed by
the induced a, which sends the class of y isomorphically to z.
A map V->N/V=S_p must kill x=b(z). These are the only nontrivial
solidity checks. But Hom_C(U,N/V)=Hom_C(S_p,S_p)=k.
Hence Sol_C(N) is a four-element chain although (K) fails.

Here C really is hereditary. To see this directly, let Q be the finite
acyclic quiver 0 --alpha--> 1 --beta--> 2 with one extra arrow
gamma:0->2. The functor

    F(P,Q',a:P->Q',b:Q'->P)=(Q',P,Q'; alpha=b,beta=a,gamma=id)

is exact and fully faithful. Before nilpotency is imposed its image is
the full subcategory where gamma is invertible, closed under kernels,
cokernels and extensions. Nilpotency preserves these closures: the
nilpotency bound of an extension is at most the sum of the bounds of
its ends. Thus F(C) is wide in mod kQ.

For clarity, hereditaryness of this wide subcategory follows directly
in Yoneda terms. For a two-extension of X by Y with middle image K,
write the right short exact sequence as 0->K->E_0->X->0.
Ambient hereditaryness makes Ext^1(E_0,Y)->Ext^1(K,Y) surjective.
Lift the left short exact sequence across this map. The middle
object of the lifted extension belongs to the subcategory by extension
closure, so the resulting Yoneda nullification occurs inside it.
Therefore Ext_C^2=0.

The cyclic path algebra is infinite-dimensional. C is not mod B for a
finite-dimensional hereditary algebra B: the two simple objects of C have
nonzero Ext^1 in both directions, incompatible with the acyclic species
of a finite-dimensional hereditary algebra. This distinction is also
visible from the absence of nonzero projectives in C. Neither assertion
is needed for the calculations: our example is explicitly outside the
finite-dimensional-algebra scope of Section 1.

## 3. The same object acquires competing ambient bounds

For M=F(N), use spaces (kt,kx+ky,kz) and maps

    alpha(t)=x, beta(x)=0, beta(y)=z, gamma(t)=z.

In the full category mod kQ its solid submodules are exactly

    0, U=(0,kx,0), Z=(0,0,kz),
    V=(kt,kx,kz), R=(0,kx+ky,kz), M.                    (1)

Here is an exhaustive symbolic check over every field. Solidity implies
full invariance: restriction of any endomorphism followed by projection
to M/W is zero for solid W. The endomorphism epsilon sending y to x
and killing x,t,z therefore restricts the middle subspace of a solid
submodule to 0, kx, or kx+ky. The outer spaces have only zero/full
choices. Arrow stability leaves precisely (1) and K=(0,kx,kz).

K is not solid: M/K=(kt,ky,0), and x->y, z->0 defines a nonzero map
K->M/K. Each member of (1) is solid. For U the remaining middle vector
y maps nontrivially to z. For Z the quotient has zero space at vertex 2.
For V the quotient is S_1 and alpha forces any map V->S_1 to vanish.
For R the quotient is S_0 and R has zero space at vertex 0. Endpoints
are automatic.

U and Z have incomparable minimal solid upper bounds V and R; dually,
V and R have incomparable maximal solid lower bounds U and Z. Indeed,

    U+Z = V intersect R = K,

and K is not solid. Thus Sol_{kQ}(M) is a six-element nonlattice.
The incompatible pair U<V survives with Hom_{kQ}(U,M/V)=k.

The new solid subobjects Z and R are outside F(C), since their gamma
maps are not invertible. An exact fully faithful embedding, even of a
wide hereditary subcategory, preserves Hom and extensions but need not
preserve the intrinsic solid poset: ambient subobjects matter. This is
why the hereditary cyclic chain does not transport to a counterexample
in mod kQ.

This functor only exposes a proof boundary. It is distinct from the
generating source framing of Claim 39, which does preserve the whole
solid poset up to one new top.

## 4. Exact unresolved step

For solid U<=V, the sequence 0->V/U->M/U->M/V->0 gives an injection

    Hom(U,M/V) -> Ext^1(U,V/U).                          (2)

Rigidity kills the target in the existing positive theorem.
Hereditaryness alone does not: Section 2 has Ext^2=0, a surviving class
in (2), and a solid chain.

An affirmative proof for finite-dimensional hereditary A must turn a
surviving class into competing SOLID bounds using the ambient module
category. In Section 3, the sink-supported Z and the submodule R do
this. There is currently no construction of such bounds for an
arbitrary map U->M/V.

The tempting torsion class T(U,V/U) already contains V, since V is an
extension of V/U by U. Its torsion part in M therefore contains V and
does not automatically give an upper bound incomparable with V.
Nor may one identify an abstract join with t_{T(U,W)}(M): that
identification requires the compatibility under investigation.

A worthwhile next step is a minimal-incompatibility argument using a
source/sink decomposition of a finite acyclic quiver: construct competing
solid bounds, or identify why they can merge. General species remain a
separate scope issue even after a kQ proof. No stronger conjecture for
triangular algebras is asserted.

## 5. Sources and evidence limits

- [September torsion-part note, Section 5](2026-09-03-090503-torsion-part-theory.md):
  already contains the incompatible length-three chain for the
  nonhereditary finite-dimensional algebra.
- [Compatible cuts, Sections 1--2](2026-09-05-101536-compatible-cuts-and-extension-refinements.md):
  its primary input is Ringel, *Brick chain filtrations*,
  [arXiv:2411.18427v4](https://arxiv.org/abs/2411.18427v4),
  Sections 11.1(2) and 11.2; local source
  references/items/arxiv/2411.18427v4/source/bricks5.tex, lines 1607--1655.
- Adam-Christiaan van Roosmalen, *Abelian hereditary fractionally Calabi-Yau
  categories*, [arXiv:1008.1245v2](https://arxiv.org/abs/1008.1245v2):
  source/Introduction.tex, lines 5--14, and source/CYExamples.tex,
  lines 24--32, under references/items/arxiv/1008.1245v2/.
  This supplies standard hereditary tube context over algebraically
  closed fields. The any-field argument and solid-poset calculations
  above are supplied here, not attributed to that paper.
- Existing positive cases:
  [rigid hereditary proof](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md);
  [equioriented type-A proof](2026-10-03-111939-equioriented-type-a-solid-lattices-image-closure-and-repair.md).
- [Source framing and the question, Section 6](2026-10-03-115352-source-framing-transfer-and-solid-lattice-boundary.md)
  is the immediate predecessor.

Archived D4out/Kronecker census summaries were inspected, but do not
store nested cross-Hom data. Their lattice counts do not verify (K).
No new enumeration was run; no finite census supports the implication.
QPA preflight succeeded, but this result is symbolic and has no
computational dependency. No data/ outputs or verification scripts
were produced.

The bounded source check does not certify novelty or open status in
the literature. The finite-dimensional question is unresolved in this
repository investigation.

## Canonical implications

Replace the ledger's “not yet screened or attacked” description by the
precise obstruction. Preserve the finite-dimensional question as
unresolved and the statuses of Claims 37--39. Do not add a catalog
theorem for this method boundary or the familiar cyclic word example.

## Follow-up on the proposed source/sink route

[The bounded minimal-pair attempt](2026-10-03-121952-minimal-incompatible-cuts-and-sink-deletion-obstruction.md) proves the preserved-interval
lemma and an exact sink obstruction sequence. It identifies two gaps in
naive deletion induction and recommends a different next method. The
finite-dimensional hereditary converse remains unresolved.
