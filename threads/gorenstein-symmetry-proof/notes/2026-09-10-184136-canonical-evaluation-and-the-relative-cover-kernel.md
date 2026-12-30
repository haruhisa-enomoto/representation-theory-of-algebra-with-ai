# Canonical evaluation and the relative cover kernel

Date: 2026-09-10T18:41:36+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; localization evaluation independently checked in outline by /root/fresh_gsc_route; all four sections independently audited in full by /root/fresh_arc_route
Scope: finite-dimensional algebras over any field, id(_A A)=2; actual canonical bimodules

Use the notation and identities of
[the universal top-Ext theorem](2026-09-10-183117-canonical-top-ext-representability-and-grade-two-rigidity.md):

    T=DA, U=RHom_right-A(T,A), V=H²U,
    K_can=U tensor_A^L T,
    K_can -> A -> R -> K_can[1],
    Q=V tensor_A T=H²K_can=H¹R,
    C=coker[A -> H⁰R].

Let G₂ be the finite LEFT modules H with Hom_A(H,A)=Ext_A¹(H,A)=0.
The cited note proves that V and Q belong to G₂, that V is projective
in its inherited exact structure, and that

    T tensor_A^L H = Hom_A(V,H)[2]      for H in G₂.     (1)

The output left A action on W_H=Hom_A(V,H) is precomposition with
the right A action on V. If H carries a commuting right action, W_H
retains it by postcomposition. All tensor products below use these
actions.

## 1. The ordinary evaluation is an edge of the actual localization

Tensor the canonical triangle with H in G₂. Equation (1) identifies
its first term as

    U tensor_A^L W_H[2] -> H -> R tensor_A^L H -> .     (2)

The first term has cohomology in degrees at most zero, since U<=2
and W_H is ordinary. Its zeroth cohomology is V tensor_A W_H.
The cohomology sequence of (2) therefore gives a natural exact
sequence

    0 -> H^(-1)(R tensor_A^L H)
      -> V tensor_A Hom_A(V,H) --epsilon_H--> H
      -> H⁰(R tensor_A^L H) -> 0,                      (3)

and R tensor_A^L H<=0. Here

    epsilon_H(v tensor w)=w(v).                        (4)

To identify the map rather than just its source, represent U by the
dual of a finite right projective resolution P_2->P_1->P_0 of T.
The degree-two tensor-Hom comparison in (1) takes a top tensor cycle
to the map from coker(P_1*->P_2*)=V given by evaluation. The first
map of (2) is the tensor of perfect evaluation U tensor T->A.
Its degree-zero edge is consequently exactly (4). Comparison lifts
of left endomorphisms of T give the right V action and commute with
this evaluation, as in the cited proof. Thus (3) retains all actual
outside actions; for bimodule H it is an A-bimodule sequence.

In particular, H is V-generated if and only if H⁰(R tensor_A^L H)=0.
Here V-generated means a quotient of a finite direct sum of V; the
image of (4) is precisely the ordinary V-trace of H. Tensoring a
finite A-generating set of W_H makes the image a quotient of V^r,
and every map V->H occurs as v->v tensor w followed by (4).

## 2. The canonical evaluation of Q has a V-generated kernel

The previously audited opposite-localization identity is

    R tensor_A^L Q<=-1,
    H^(-1)(R tensor_A^L Q)=Q tensor_A C.

Its full proof and actual multiplication map are in
[the first-Ext and localization proof](2026-09-10-124306-first-regular-ext-and-the-two-localization-defects.md),
Section 7, equations (M6)–(M9).

It gives the actual A-bimodule exact sequence

    0 -> Q tensor_A C -> V tensor_A Hom_A(V,Q)
      --epsilon_Q--> Q -> 0.                           (5)

Both the middle term and its kernel are V-generated. Indeed the
middle term is an ordinary tensor with V, and

    Q tensor_A C=V tensor_A (T tensor_A C).

Finite generation of the other tensor factor gives the required
finite epimorphism from copies of V. Sequence (5) does not say that
its middle term belongs to add(V). Its kernel has not been proved
to belong to G₂ merely from this generation statement.

For comparison, taking H=V in (3) identifies H^(-1)(R tensor^L V)
with the kernel of V tensor_A End_A(V)->V. This evaluation splits
as an A-bimodule map by v->v tensor id_V, with the precomposition
left and postcomposition right actions on End_A(V). Therefore that
kernel is also V-generated. This split evaluation likewise does not
make its whole middle term an object of add(V).

## 3. The exact finite obstruction for an actual add(V)-cover

Put

    E=End_A(V)^op, W=Hom_A(V,Q).

For e in E corresponding to f in End_A(V), set

    v e=f(v),              e w=w composed with f.

These make V a right E module and W a left E module. The canonical
right A action on V induces an algebra map A->E; restricting these
E actions recovers the A actions in (5). The remaining left A action
on V and right A action on W commute with the E actions.

Consequently the canonical quotient map

    V tensor_A W -> V tensor_E W

is an A-bimodule epimorphism. Its kernel J_E is the image of the
finite A-bimodule map

    V tensor_k E tensor_k W -> V tensor_A W,
    v tensor e tensor w |-> (v e) tensor w - v tensor (e w).

Every relation evaluates to zero. Via the injection in (5), regard
J_E as an actual sub-bimodule of Q tensor_A C, and define

    O_Q=(Q tensor_A C)/J_E.

There is then the actual A-bimodule exact sequence

    0 -> O_Q -> V tensor_E Hom_A(V,Q) -> Q -> 0.         (6)

Thus O_Q is finite and V-generated. It records the E-balancing
relations not yet proved to exhaust the canonical kernel in (5).

Now choose ANY epimorphic right add(V)-approximation p:P->Q, and
put K=ker p. Such p exists: Q is V-generated, and a finite set of
maps spanning Hom_A(V,Q) gives an epimorphism which is a right
approximation. It is not necessary to require minimality.

First K belongs to G₂. The regular Ext sequence gives Hom_A(K,A)=0.
The remaining obstruction Ext_A¹(K,A) is the kernel of
Ext_A²(Q,A)->Ext_A²(P,A). Its dual is the cokernel of
Hom_A(V,P)->Hom_A(V,Q), by the canonical top-Ext identity. That
map is onto by the approximation property, proving the assertion.

Apply Hom_A(V,-) and then V tensor_E -:

    Hom_A(V,K) -> Hom_A(V,P) -> W -> 0.

The first row is short exact before tensoring. Tensoring is right
exact, and evaluation V tensor_E Hom_A(V,P)->P is an isomorphism
for P in add(V). The resulting epimorphism P->V tensor_E W has
kernel exactly the image of

    V tensor_E Hom_A(V,K) -> P.

That image is trace_V K inside K. Comparing with (6) proves

    0 -> trace_V K -> K -> O_Q -> 0.                   (7)

Sequence (7) is an ordinary LEFT-module sequence: no right A action
on an arbitrary approximation P or its kernel K has been supplied.
The quotient O_Q has its independent canonical A-bimodule structure
from (6). The isomorphism in (7) is natural for a chosen approximation,
while that quotient is defined independently of the choice. In particular,

    K is V-generated  iff  O_Q=0
       iff J_E=Q tensor_A C.                           (8)

Applying (3) to this actual K in G₂ also identifies
O_Q=H⁰(R tensor_A^L K), since both are the cokernel of the ordinary
V-evaluation on K. Thus the finite balancing quotient is the actual
degree-zero localization obstruction of the cover kernel.

Equation (8) gives the exact obstruction for the kernel of an ACTUAL
add(V)-approximation, whose obstruction retains its canonical A actions.
It is stronger information than the generation of the different
kernel in (5), but no vanishing of O_Q has been proved.

## 4. What a nonzero obstruction would force

Let I=trace_V K. Since I is a quotient of copies of V, Hom_A(I,A)=0.
Using (7) and K in G₂ now gives Hom_A(O_Q,A)=Ext_A¹(O_Q,A)=0.
Thus

    O_Q belongs to G₂ and is V-generated.              (9)

The natural map Hom_A(V,K)->Hom_A(V,O_Q) is zero because (7) kills
every image of a map V->K. Dualizing the canonical top-Ext identity,
the map Ext_A²(O_Q,A)->Ext_A²(K,A) is therefore zero. The regular
Ext sequence of (7) gives the precise isomorphism

    Ext_A¹(I,A)=Ext_A²(O_Q,A).                          (10)

If O_Q is nonzero, its V-generation implies Hom_A(V,O_Q)!=0, so
the right side of (10) is nonzero. In that case I does NOT belong
to G₂. This is exactly why the relative projectivity of V in G₂
cannot be applied to (7) to lift the identity of O_Q.

There is also an ordinary first-Ext identification

    Ext_A¹(V,I)=Hom_A(V,O_Q),                           (11)

because the Hom map just described is zero and Ext_A¹(V,K)=0 by
K in G₂. Thus the obstruction retains a definite nonzero extension,
not an unspecified failure of exactness.

The canonical hypotheses currently prove (3)--(11). To iterate
right add(V)-covers of Q inside the V-generated part of G₂ one must
first prove O_Q=0, and then control the analogous counits for later
kernels. Neither the rigidity of V nor relative projectivity in G₂
does this: the trace I in (7) is precisely the potential term outside
that exact category. No assertion that all of G₂ has enough
projectives, and no GSC or SNC resolution, is made.

## Canonical implications

Claim 113 records the actual evaluated localization and the finite
obstruction to repeating add(V)-approximations in the V-generated
part of G₂. The nonzero trace defect in (10)–(11) identifies the
precise missing closure. It is not removed by the projectivity
established in claim 112.

The ARC agent audited all four sections at 2026-09-10T18:36:55+09:00
after correction of the cohomological label of Q and specification
that (7) is a left-module sequence. The lead independently checked
the complete argument and its module actions.

The ARC agent independently read all four sections and passed the
revised mathematical text frozen at 18:36:36. Its written audit is
`../arc/canonical-relative-cover-independent-audit.md`, Date18:36:55.
The revision corrected the opening cohomological label of Q to
H²K_can=H¹R and made the ordinary left-module scope of (7) explicit.
This final timestamp adds only audit metadata and the existing exact
source locator in Section 2; no further mathematical change was made.
