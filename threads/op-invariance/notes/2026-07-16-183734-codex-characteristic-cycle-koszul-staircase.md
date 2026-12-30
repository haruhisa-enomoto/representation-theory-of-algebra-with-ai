Date: 2026-07-16T18:37:34+09:00
Agent: codex
Type: proof
Strand: representation-directed AR transport
Campaign: representation-directed graded OP
Related strands: Iyama occurrence ladders; Boolean layer gates; mesh Green functions

# Characteristic-cycle Koszul staircase: aggregate before assigning owners

## Outcome

Claim 106 treated one injection of occurrence modules `A:T->P`.  In a
complete Iyama characteristic there is a canonical way to aggregate all
local occurrences before applying that lemma: at a characteristic term
`L_i`, take the cycle object

`Z_i=im(d_(i-1))=ker(d_i)`

and its single monomorphism `a_i:Z_i->L_i`.  The cokernel is canonically the
next cycle `Z_(i+1)`.  Applying the Boolean occurrence-pushout to `a_i`
passes the residual to `Z_(i+1)` through an exact, choice-free staircase.
Consequently, once an actual filtered gate packet realizes these aggregate
cycle inclusions, overlapping local occurrence windows require neither a
disjoint cover nor an exact-once owner.

This closes the formal ownership and overlap-coherence problem *after
aggregate filtered gate realization*.  It does not prove that the actual
Q/S gate-current complexes realize the required aggregate Boolean terms.
That is the remaining representation-theoretic gate.  This distinction is
essential: the old literal-chart Cech theorem already warned that resolving
duplicate charts does not construct the decorated incidence map to the
weighted current.

## 1. Categorical occurrence-pushout

Let `R` be a commutative ring, let `A` be an `R`-linear abelian category,
and let `U` be a nonempty finite ordered set of size `m`.  For `X in A`,
write

`K_U(X)^j = X tensor_R Lambda^j R^U`,

where tensoring by a finite free `R`-module means the corresponding finite
biproduct, and take differential `w wedge -` for
`w=sum_(u in U)e_u`.  Choose `lambda in (R^U)^*` with `lambda(w)=1`.
Interior multiplication by `lambda` satisfies

`i_lambda d+d i_lambda=id`,

so `K_U(X)` is functorially contractible in the additive category.  Thus
claim 106 is not confined to ordinary modules: its proof works verbatim in
every `R`-linear abelian category, in particular in the functor categories
of coordinate resolutions.

For a monomorphism `a:Z->L`, put `Q=coker a`.  Define

`W_U(a)=C_U(a)`

by using `K_U(Z)` below degree `m`, putting `L` in degree `m`, and using
`a d` as the terminal differential.  Let

`B_U(X)=brutal truncation_(<m) K_U(X)`;

thus `B_U(X)` has the terms of `K_U(X)` in degrees `0,...,m-1` and zero in
degree `m`.  There are two natural short exact sequences of complexes:

```text
0 -> W_U(a) -> K_U(L) -> B_U(Q) -> 0,                 (1.1)

0 -> L[-m] -> W_U(a) -> B_U(Z) -> 0.                  (1.2)
```

In (1.1), the first map is `a` on all proper Boolean faces and the identity
on the terminal `L`; this is claim 106's comparison.  Its quotient is
`B_U(Q)`.  In (1.2), `L[-m]` is the subcomplex supported only in terminal
degree, and deleting it leaves `B_U(Z)`.

Since the full Boolean complex is contractible,

```text
H^j(B_U(X))=0                  for j != m-1,
H^(m-1)(B_U(X))=X.                                  (1.3)
```

Under the terminal Koszul identification in (1.3), the connecting map of
(1.2) is precisely `a:Z->L`, up to the one global orientation sign.  Hence
`H^m(W_U(a))=Q`.  The connecting map of (1.1) identifies
`H^(m-1)(B_U(Q))=Q` with `H^m(W_U(a))=Q`, again up to that fixed sign.  No
splitting, basis owner, or choice of a representative in `Q` occurs.

All of this is valid in a graded abelian category.  It is also valid for a
strict exhaustive filtration after passing to the Rees category.  Therefore
the statement retains the selected-coordinate grading whenever the
occurrence and gate maps are actually homogeneous or filtered.

## 2. The cycle staircase of an exact characteristic

Let

```text
0 -> L_0 -> L_1 -> ... -> L_r -> 0                   (2.1)
```

be a finite exact complex in `A`.  Put

```text
Z_i=im(L_(i-1)->L_i)=ker(L_i->L_(i+1)),
```

with `Z_0=0` and `Z_(r+1)=0`.  Exactness gives canonical short exact rows

```text
0 -> Z_i ->[a_i] L_i -> Z_(i+1) -> 0.                (2.2)
```

Apply Section 1 to every `a_i`.  The quotient of the `i`th target window is

```text
K_U(L_i)/W_U(a_i) = B_U(Z_(i+1)).                    (2.3)
```

But the quotient of the next source window by its terminal term is the
*same complex*:

```text
W_U(a_(i+1))/L_(i+1)[-m] = B_U(Z_(i+1)).             (2.4)
```

Equations (2.3)--(2.4), not a chosen bijection of basis states, are the
overlap datum.  The two augmentations meet by the identity on the canonical
cycle object `Z_(i+1)`, and their connecting morphism is the next cycle
inclusion `a_(i+1)`.  Successive 3-by-3 diagrams, or equivalently their
mapping-cone totalization, therefore give a functorial staircase through the
whole characteristic.  Naturality under maps of exact characteristics is
inherited from claim 106 and from functoriality of kernels, images, and
cokernels.

This is the correct aggregate meaning of occurrence ownership:

- all incoming local occurrences and all their mesh relations are first
  combined into `Z_i`;
- `Z_i->L_i` is the single occurrence map used at wave `i`;
- its residual is not assigned to one later state but is canonically
  `Z_(i+1)`;
- repeated occurrences at the next wave are already identified by the
  image/kernel equality in (2.1).

Thus an exact complete characteristic supplies its own overlap resolution.
Trying to allocate each incoming path separately discards the cycle
relations and creates the artificial exact-once ownership problem.

## 3. Inward D4 is exactly the two-toggle staircase

The coefficient-level D4 source characteristic of claims 103--105 is

```text
0 -> T ->[1;1] T^2
  ->[[1,-1],[1,-1]] P ->[1,-1] Sign -> 0,             (3.1)
```

where `T=Z`, `P=Z^2` is the two-arm permutation lattice, and `Sign=Z` is
the sign quotient.  At the term `P`, the incoming cycle is the mesh
diagonal

```text
a:T -> P,       a=[1;1],       coker a=Sign.          (3.2)
```

For the two toggles `{4=P_1,5=anchor}`, the aggregate source window
`W_U(a)` is precisely the first three terms of (3.1), while the actual
target gate window certified in claim 105 is `K_U(P)`.  Their quotient is

```text
B_U(Sign):       Sign -> Sign^2 -> 0.                 (3.3)
```

The terminal deletion sequence

```text
0 -> Sign[-2] -> K_U(Sign) -> B_U(Sign) -> 0          (3.4)
```

has connecting map `id_Sign`.  Hence the effective sign class appearing as
the cokernel of the mesh diagonal and the sign class in the target quotient
are the same canonical cycle, in opposite Boolean parity.  This proves that
the D4 coefficient comparison has no unresolved local ownership or overlap
choice.  The identity on the unminimalized occurrence pair from claim 105
is exactly the terminal map required by (1.1).

The signed partitions and integral matrices needed for (3.1)--(3.4) are
already certified by
`experiments/op-invariance/d4_occurrence_ladder_diagonal.py` and
`data/op-invariance/d4_occurrence_ladder_diagonal.json`.  No new numerical
scope is asserted here.

The inward-A3 mixed clause is the one-toggle boundary case.  Its old AR row

```text
0 -> 1 -> 2 -> 5 -> 0
```

provides the canonical cycle inclusion behind the arrow-image functor which
distinguishes old bases `{5}` and `{2,5}`.  There is no overlap to allocate;
the point of the control is that the actual arrow map, not its support, must
be retained.

## 4. Relation to the new universal mesh-Green notes

The universal campaign notes
`2026-07-16-182002-claude-u-mesh-recursion-theorem.md` and
`2026-07-16-182154-claude-defect-mesh-laplacian-theorem.md` were checked
independently for this use.  For `W notin E`, exactness of
`Hom(E,-)` on the almost-split sequence ending in `W` immediately gives the
stated mesh recursion for `u(W)=H_EE^(-1)H_(E,W)`.  Subtracting it from
`HK=I` gives the defect Green equation; block inversion gives
`H/H_EE=(K_FF)^(-1)`.  These are correct numerical shadows of the same
complete characteristic.

They do not by themselves supply selected-coordinate filtration or the
actual Q/S gate incidence.  In particular, positivity of a Green function
cannot identify the aggregate cycle object or produce the map from a
closure-state packet to `K_U(L_i)`.  Their value here is conceptual: they
confirm that the matrix-pivot route and the occurrence-characteristic route
are using the same finite mesh resolution, not two unrelated mechanisms.

## 5. The remaining theorem is filtered aggregate gate realization

The former open formulation asked for a cover of later credit by local
windows, exact-once ownership of target states, and separate overlap
coherence.  Sections 1--2 show that this is unnecessarily strong.  The
correct remaining statement is:

> **Aggregate characteristic-window realization.**  After stratifying by
> the actual gate-neutral toggle set and retaining old/hammock selected-state
> labels, every relevant Q/S characteristic wave realizes a filtered cycle
> row `0->Z_i->L_i->Z_(i+1)->0`; its source gate complex is
> `W_U(Z_i->L_i)` and the opposite credit complex is `K_U(L_i)`.

If this holds, (2.3)--(2.4) totalize the packet without any owner choice,
and the finite characteristic terminates.  What still must be proved is:

1. the actual closure gates furnish the *aggregate* Boolean term `K_U(L_i)`,
   not merely several uncoordinated local charts;
2. the characteristic maps preserve the full selected-coordinate/Rees
   filtration across gate changes, walls, and repeated occurrences;
3. claim 91's boundary adjointness and claim 90's mesh homotopies identify
   these coefficient cycle maps with the categorical Q/S coordinate maps;
4. after the staircase is totalized, reverse minimalization gives the
   opposite packet complex and the common-core composites are the required
   filtered projectors.

This is not a Cech tautology.  The support-uniform literal-chart theorem in
`2026-07-14-153130-codex-global-claimant-cech-current-and-contact-commutator.md`
already proves that duplicate actual cells admit an exact Cech resolution,
while warning that such a resolution does not create the decorated current
map.  Here the additional content is the canonical *characteristic cycle
inclusion* and the exact comparison sequences (1.1)--(1.2).  Actual filtered
gate realization remains load-bearing and prevents circularity.

## Proposed ledger changes

1. Add a durable claim for the categorical occurrence-pushout sequences and
   the characteristic-cycle staircase, including graded/Rees naturality.
2. Record that the inward-D4 coefficient comparison has canonical cycle
   ownership and overlap coherence; its remaining gate is categorical and
   filtered, not a local exact-once allocation.
3. Replace “marked occurrence-window cover plus ownership” in the active
   discriminator by aggregate characteristic-window realization, followed
   by reverse minimalization and the common-core partial-inverse check.
