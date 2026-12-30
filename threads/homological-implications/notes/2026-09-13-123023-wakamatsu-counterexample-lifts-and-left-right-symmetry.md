# Wakamatsu counterexample lifts and left–right symmetry

Date: 2026-09-13T12:30:23+09:00
Agent: /root
Status: proved/agent; constructing-agent proof check, not independently audited or owner-checked
Scope: finite modules over finite-dimensional algebras over each fixed field k

## 1. Statements and conventions

Write WTC_R(A) for the assertion that every finite RIGHT Wakamatsu
tilting A-module of finite projective dimension is classical tilting.
Write WTC_L(A)=WTC_R(A^op). This separates the two projective-dimension
versions; it does not build both sides into the definition of WTC(A).
Write findim_L(A) for the little finitistic dimension of left modules.

For every nonzero finite-dimensional k-algebra A there is a fixed
connected k-algebra B=B(A) such that

    dim_k B = 2 dim_k A + 2,
    number of simple B-modules = number of simple A-modules + 1,
    Z(B) is isomorphic to k[epsilon]/(epsilon^2),
    B is right Kasch, and findim_L(B)=0.

Here right Kasch means every simple right module embeds in the right
regular module. Every right Wakamatsu tilting A-module T lifts to a
right Wakamatsu tilting B-module U with

    pd_B U = pd_A T,
    U is tilting iff T is tilting.                         (1)

In particular WTC_L(B) holds, and WTC_R(B) implies WTC_R(A).
The algebra B depends only on A, not on T.

Consequently the following assertions, each quantified over all
finite-dimensional k-algebras, are equivalent:

1. WTC_R holds universally.
2. For every A, WTC_L(A) implies WTC_R(A).
3. For every A, WTC_L(A) and WTC_R(A) have the same truth value.
4. WTC_R holds for all A with findim_L(A)=0.
5. WTC_R holds for all right-Kasch A.
6. For every A, findim_L(A)<infinity implies WTC_R(A).

In item 5 one may even restrict to connected algebras with center the
dual numbers. These are equivalent-strength reductions, not proofs
of WTC or of its side symmetry. Item 6 concerns the OPPOSITE-side
finitistic-dimension hypothesis, not the familiar same-side sufficient
condition. No WTC=>FDC arrow is proved.

## 2. The triangular algebra

Put C=k[epsilon]/(epsilon^2), N=D(_A A), and give N a left C-action
through C->k, so epsilon N=0. Thus N is a C–A bimodule and is an
injective cogenerator as a right A-module. Set

    B = [[A, 0],
         [N, C]],
    e = diag(1,0), f = diag(0,1), Q=fB.

The multiplication on triples is

    (a,n,c)(a',n',c')=(aa', na'+cn', cc').

A right B-module is a triple (X,Y,phi), where X is a right A-module,
Y a right C-module, and phi:Y tensor_C N -> X is A-linear. Define

    jX=(X,0,0),       Q=(N,C,canonical isomorphism),
    U=jT direct_sum Q.

Then B_B=jA direct_sum Q. The functor j is exact, fully faithful,
and sends A-projectives to B-projectives, since jA=eB. For every
right A-module X and right B-module V, resolutions therefore give

    Ext_B^i(jX,V)=Ext_A^i(X,Ve),       i>=0.                (2)

In particular pd_B(jX)=pd_A X: lifting resolutions gives the upper
bound, while (2), with V=jY for all finite Y, gives the lower bound.
This also proves equality when projective dimension is infinite.

## 3. Preservation of the Wakamatsu conditions

Take a proper add(T)-coresolution

    0 -> A -> T^0 -> T^1 -> ... .                          (3)

Proper means that applying Hom_A(-,T) preserves exactness. It also
remains exact under Hom_A(-,N), since N is injective. Inflate (3)
and take its direct sum with the split complex 0->Q->Q->0. The result
is an exact add(U)-coresolution of B. It is Hom_B(-,U)-exact by

    Hom_B(jX,jT)=Hom_A(X,T),
    Hom_B(jX,Q)=Hom_A(X,N),

and exactness of the split Q-complex under every additive functor.

By (2), the positive self-Ext of U has only the possible pieces

    Ext_A^i(T,T) and Ext_A^i(T,N),

because Q is projective. Both vanish. Thus U is Wakamatsu tilting,
and pd_B U=pd_A T. In particular no finiteness assumption on pd_A N
has entered the proof.

## 4. Reflection of classical tilting

If T is tilting, take a finite add(T)-coresolution of A and repeat
the construction above. It gives a finite add(U)-coresolution of B;
self-orthogonality and finite projective dimension were already checked.

Conversely suppose U is tilting. Use the algebra quotient pi:B->A
which kills BfB, and put G=- tensor_B A. Then

    G(jT)=T,    G(Q)=0,    G(B)=A.

Moreover Tor_i^B(jT,A)=0 for i>0: apply G to the projective resolution
of jT obtained by inflating an A-projective resolution of T. Its image
is exactly the original resolution. Q is projective, so every object
of add(U) is likewise Tor-acyclic for G.

Choose a finite exact sequence

    0 -> B -> U^0 -> ... -> U^m -> 0,

with U^i in add(U). Tensoring this sequence with A is exact. To check
this without assuming that G is exact on all B-modules, start with
the last cokernel U^m and work backwards through the short exact
sequences of successive cokernels. The Tor long exact sequences show
that every such cokernel is Tor-acyclic and that each short sequence
remains exact after tensoring. The resulting sequence is a finite
add(T)-coresolution of A. Together with (2), this proves T tilting.

Restriction V->Ve would not prove this: Qe=N need not belong to add(T).
The quotient tensor functor and its checked Tor vanishing are essential
to this descent argument.

## 5. The automatic opposite side

Every old simple right module jS embeds in jN, hence in Q, because
N is an injective cogenerator. The new simple (0,k) embeds as
(0,k epsilon) in Q: multiplication into its N-coordinate vanishes
because epsilon N=0. These exhaust the simple types, since the
off-diagonal ideal is nilpotent. Thus B is right Kasch.

For completeness, right Kasch forces findim_L(B)=0 by the following
finite-projective argument. If a monomorphism i:P->P' of finite left
projectives did not split, the cokernel M of

    i*:Hom_B(P',B) -> Hom_B(P,B)

would be a nonzero finite right module. Otherwise i* would split as
an epimorphism onto a projective, and double duality would split i.
Applying Hom_{B^op}(-,B) identifies Hom_{B^op}(M,B) with ker i=0.
But any nonzero finite right module has a simple quotient, and that
quotient embeds in B, giving a nonzero map M->B. This contradiction
shows every monomorphism of finite left projectives splits. A minimal
finite projective resolution can therefore have no positive length.

This also gives WTC_L(B) directly. If V is a finite left Wakamatsu
module of finite pd, it is projective. The first short sequence of
its coresolution, 0->B->V^0->K->0, has pd K<=1. Hence K is projective,
the sequence splits, and B belongs to add(V). Thus V is tilting.

Finally the asserted center and connectedness do not require A to
be connected or split. A central element must be diagonal, say (a,c).
Write c=lambda+mu epsilon. Commuting with N gives n a=lambda n for
all n in N. Faithfulness of N_A implies a=lambda 1_A. Conversely all
such diagonal elements are central. This identifies Z(B) with C,
which has no nontrivial idempotents. The dimension and simple-count
formulas follow directly from the construction.

## 6. Universal implications and bounded-pd variants

Universal WTC implies each displayed restriction or conditional,
including the side statement by applying it to A and A^op. Conversely,
any right WTC counterexample T over A gives by (1) a right counterexample
U over B, where left WTC holds and findim_L(B)=0. This contradicts
any of items 2–6. It proves all the claimed equivalences, over the
original field and with no change of coefficients.

Since projective dimension is preserved exactly, the same argument
works for WTC restricted to pd<=d, for every fixed d>=0: its universal
validity is equivalent to its side symmetry, and to its restriction
to these right-Kasch hosts. For d=0 or 1, claim 173 identifies the
universal assertion with ARC, hence with C using claim 27. This does
not identify unrestricted WTC with C.

## 7. Sources and bounded novelty check

The proof above is self-contained. Its setting and precursor mechanisms
are classical; a claim that the WTC symmetry equivalence is unpublished
would require further evidence.

- Charley Cummings, *Left-right symmetry of finite finitistic dimension*,
  Bulletin of the London Mathematical Society 56 (2024), 624–633,
  DOI 10.1112/blms.12954; checked source
  [arXiv:2211.04394v1](https://arxiv.org/abs/2211.04394v1),
  `source/content_files/fin_dim.tex`, lines 18–47. This proves the
  analogous FDC symmetry reduction. Its cover uses a semisimple gluing
  module, not the injective cogenerator used here.
- Henning Krause, *On the symmetry of the finitistic dimension*,
  Comptes Rendus Mathématique 361 (2023), 1449–1453,
  DOI 10.5802/crmath.481;
  [arXiv:2211.05519v2](https://arxiv.org/abs/2211.05519v2),
  `source/arxiv-source.tex`, lines 340–443. This gives arbitrary-ring
  asymmetric covers and the zero-finitistic-dimension criterion. It
  supplies the closest construction antecedent, not the WTC transfer.
- Kamran Divaani-Aazar, Ali Mahin Fallah, Massoud Tousi,
  *On the Wakamatsu tilting conjecture*,
  [arXiv:2407.06353v3](https://arxiv.org/abs/2407.06353v3),
  `source/On_the_Wakamatsu_tilting_conjecture.tex`, lines 620–655,
  especially Remark labelled 2.15. Their left-Kasch sufficient condition
  concerns RIGHT Wakamatsu modules. Applied to B^op it confirms the
  automatic LEFT side here; it does not settle the right side of B.
- Driss Bennis, Rachid El Maaouy, J. R. García Rozas, Luis Oyonarte,
  *Relative Gorenstein dimensions over triangular matrix rings*,
  [arXiv:2106.10780v1](https://arxiv.org/abs/2106.10780v1),
  `source/arxiv-source.tex`, lines 646–675 and 742–766. Their general
  weak-compatibility lifting theorem is an antecedent for the proof
  technique. Its compatibility hypothesis is not automatic here:
  after passing to the left-module presentation of B^op and exchanging
  the two corners, the bi-infinite epsilon complex over C is a proper
  exact complex of projectives, but tensoring with N kills its maps.
  The present proof needs only the chosen split coresolution at the
  C-corner, not preservation of all such complexes.

All source paths above are under `references/items/arxiv/<version>/`.
The local catalog and targeted searches for Wakamatsu with left–right
symmetry, opposite algebra, right Kasch, asymmetric cover, dual numbers,
and triangular matrix rings did not locate the exact displayed WTC
reduction. This is a bounded negative search, not proof of novelty.

Forward-citation commands on 2026-09-13:

    uv run python tools/reference_citations.py arxiv:2211.04394v1
    uv run python tools/reference_citations.py arxiv:2211.05519v2

OpenAlex returned five and three citing works respectively, with complete
provider pagination. Semantic Scholar returned HTTP 429 for both, so
both commands exited 2 and combined coverage is incomplete. The returned
titles concerned finitistic dimension, derived delooping, injective
generation, Igusa–Todorov functions, serial algebras, and Gorenstein
global dimensions; none identified this WTC reduction. Not every cited
paper was read in full. The related triangular-tilting-subcategory
literature also remains a publication-level novelty-check obligation.

This extends the thread's existing symmetry map: claim 46 records the
literature reductions, and claim 124 gives an earlier, different
square-zero transfer for SNC/GNC. Neither already contains the present
Wakamatsu coresolution lift.

## Canonical implications

- Add the Wakamatsu lift and universal symmetry equivalence as claim 176.
- Keep unrestricted WTC separate from C, C together with GSC, and FDC.
- Record the proof as proved/agent and novelty as provisional; no
  independent audit, conjecture resolution, computation, or manuscript
  is supplied by this note.
