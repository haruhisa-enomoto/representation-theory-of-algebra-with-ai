# Prescribing the category of modules of infinite grade

Date: 2026-12-24T14:41:26+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

One can specify an entire category before constructing an
algebra with counterexamples. For instance take **any**
nonzero finite-dimensional algebra C. We can arrange for
the finite modules of infinite grade to be precisely

* all finite C-modules, with their ordinary Hom and Ext, or
* the finite projective C-modules, with no simple of infinite
  grade in the new algebra.

There is also a version with an arbitrary Ext test. The
description extends to **all** Auslander–Reiten witnesses
and has a symmetric counterpart. We start from the
[cycle construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md)
via [one isolated simple](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md).
The input C needs no conjectural property.

## 1. The result

Use left modules over a field k, all finite unless specified.
Write C₀=C/rad C and D for vector-space duality. Choose
a finite left C-module Y, including possibly zero, and put

    𝒟_Y = { X∈Dᵇ(C-mod) | RHom_C(X,Y) bounded },
    𝒜_Y = { M∈C-mod | Ext_C^{>0}(M,Y)=0 }.

Thus Y=0 gives the whole bounded derived category and all
modules. Taking Y=C₀ gives the perfect category and the
projectives by minimal resolutions.

There is a connected finite-dimensional B and a fully
faithful exact functor of triangulated categories

    J: 𝒟_Y → Dᵇ(B-mod).

The following assertions hold.

1. Its image consists exactly of the complexes of infinite
   grade, meaning RHom_B(−,B)=0. Projection identifies this
   image with the full subcategory ℰ(B) in D_sg(B) of objects
   having bounded regular dual. On the right ℰ(Bᵒᵖ)=0.
2. J induces an equivalence of exact categories from 𝒜_Y
   to the modules of infinite grade, retaining *all* ambient
   extension groups. It carries each nonzero projective of C
   to an Auslander–Reiten counterexample. With Y=0 the functor
   is inflation along a quotient B→C. With Y=C₀ all nonzero
   modules of infinite grade violate Auslander–Reiten and
   none is simple.
3. All finite M with Ext_B^{>0}(M,B)=0, taken modulo projectives,
   form the full subcategory of 𝒟_Y on X satisfying

       H^{<0}(X)=0,            H^{>0} RHom_C(X,Y)=0.                    (1)

   On this subcategory the stable maps and all positive
   extension groups are the maps in the derived category
   in the corresponding degrees. The actual projective-free
   module for X is the last cokernel through degree zero in
   a minimal projective complex for JX. Consequently all
   Auslander–Reiten witnesses are specified by the nonzero X
   in (1) with Hom(X,X[i])=0 for all i>0, allowing projective
   summands on the B-side. There are none on the right.

For Y=C₀ the objects in (1) are precisely the bounded
complexes of projective C-modules concentrated in nonnegative
degrees up to homotopy. Indeed the second condition reads
the degrees of a minimal complex by mapping to the semisimple
quotient. Thus the self-orthogonality condition here is
precisely the presilting condition on these perfect complexes.
Every presilting complex can be shifted into this range.
For Y=0 the answer in (1) is simply D^{≥0}∩Dᵇ(C-mod).
In both cases taking syzygies on the B-side acts by [−1]
on this subcategory of the derived category.

## 2. The triangular algebra

Let d=dim C. Use K for the output algebra of
[the isolation construction](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#1-construction-and-result)
with its simplest two-vertex auxiliary algebra and with
loop count l greater than d as well as the required lower
bound there. Use the same letter S for the resulting
one-dimensional injective simple. Thus pK=k p, S=D(pK)
and put f=1−p. We need the following properties.

* S has infinite grade, and ℰ(K) consists of the sums of
  its shifts. On the right ℰ(Kᵒᵖ)=0.
* With K₀=K/rad K there is a γ>0 such that

      dim Tor^K_n(K₀,S) ≥ γ l^n                     (n≥1).             (2)

  Indeed in the auxiliary algebra the n-th syzygy of its
  marked simple is a sum of l^{n−1} copies of the loop
  simple. Tensor the two minimal resolutions from the
  isolation construction and take the term using degree
  zero in the other factor. Subsequent induction to the
  sink is exact on this resolution, with no change of
  old tops. The estimate follows.
* K₀ may be taken separable over k. Start the construction
  of the input simple over the prime field, as in
  [the one-sink construction](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#2-three-rows-testing-finite-projective-dimension).
  Its semisimple quotient is separable over that perfect
  field and stays so on extension to k. The marked module,
  its grade and one-dimensional right projective extend
  as well by tensoring the resolution. Apply the isolation
  argument over k, which needs no basic assumption at the
  remaining vertices. The other factor and sink are split.

Put A=K⊗ₖ C. Thus A₀=K₀⊗C₀ since the latter is semisimple
and the sum of the two radical ideals is nilpotent. Write
⊠ for external tensor product. On the right use the module

    V_* = DA ⊕ (DK ⊠ C₀) ⊕ (fK ⊠ C₀),
    V   = V_* ⊕ (pK ⊠ DY).                                            (3)

Take

    B = ( A  0 ),            JX = B e ⊗ᴸ_A (S ⊠ X),
        ( V  k )

where e is the old idempotent and c=1−e is the sink.
B is connected even for disconnected C since V contains DA,
which sees every block. There are two identities

    RHom_A(S ⊠ X,A)=0,               V_* ⊗ᴸ_A (S ⊠ X)=0.                (4)

Indeed S has infinite grade, DK⊗ᴸ_K S=0 and fS=0. Tensor
products of resolutions give (4), including for unbounded
negative tails since both resolutions are bounded above.
The last row of V gives DY ⊗ᴸ_C X. Thus JX is bounded
exactly for X∈𝒟_Y and its e,c components are

    S ⊠ X,                       DY ⊗ᴸ_C X.                            (5)

## 3. What the first three tests detect on the left

The essential assertion in D_sg(A) is

    V_* ⊗ᴸ_A L bounded      ⇔      L ≃ S ⊠ X for X∈Dᵇ(C-mod).           (6)

The X in (6) is functorial. In fact S ⊠ − is fully faithful
by tensoring projective resolutions and using RHom_K(S,S)=k.
By (4) the composite with projection to D_sg(A) is again
fully faithful since maps out of S ⊠ X kill perfect cones.
One direction of (6) is clear. For the other take L bounded
finite over A with the left condition. On restriction to K
its regular dual is bounded. Indeed DK ⊠ C lies in the
thick subcategory generated by DK ⊠ C₀ by a composition
series, and testing it gives DK⊗ᴸ_K L.

It follows that on restriction L belongs to ℰ(K) modulo
perfects. Form X=RHom_K(S,L) with its C-action. This is
bounded and finite in cohomology. In fact its cohomology is
the graded maps from S to L in D_sg(K) by infinite grade,
so the description of ℰ(K) applies. Use the evaluation

    S ⊠ X → L → Z → .

It is defined over A using a projective resolution of S.
Its cone Z is perfect over K, since the first arrow induces
an isomorphism on maps from all shifts of S and these detect
zero in ℰ(K). All the tests by V_* are still bounded on Z.
We prove Z perfect over A.

Set F=C₀ ⊗ᴸ_C Z with its left K-action. This complex can
be unbounded below at this stage. It has a bounded-above
K-projective model with sizes in degree −n bounded by
O(d^n). Indeed truncate a bounded-above finite A-projective
resolution of Z sufficiently far to the left, with last
cokernel there. This cokernel is K-projective because Z is
perfect over K, by splitting the contractible tail over K.
The resulting bounded complex of A-modules is termwise
K-projective. Tensor it over C with a free right C-resolution
of C₀ built by taking at most the dimension of each kernel
as the number of generators. This gives the asserted bound,
which applies also to H^{−n}(K₀⊗ᴸ_K F).

Now fF and DK⊗ᴸ_K F are bounded by the two tests in (3)
after DA. Thus at sufficiently negative degrees the
cohomology of F is a sum of copies of S, since f kills it.
If a copy occurs at degree −m there, it contributes at
least γ l^{n−m} to H^{−n}(K₀⊗ᴸ_K F) for every n>m.
Indeed such cohomology groups split off: take truncation
to all cohomological degrees ≤−m. On that part the maps
from cycles to cohomology extend termwise by injectivity,
giving a quasi-isomorphism to the graded cohomology. The
triangle with the remaining bounded part splits as well,
since every connecting component goes to an injective in
a strictly lower degree. Equivalently use the
[finite window argument](2026-12-24-133114-detecting-both-regular-duals-when-the-tensor-is-nonzero.md#1-an-elementary-observation-about-complexes-of-projectives)
on each interval [−n,−m]. This contradicts l>d, so F is
bounded. It now belongs to ℰ(K) modulo perfects. If nonzero
there it is a nonempty sum of shifts of S and gives the
same contradiction to (2) and the size bound. Here high
Betti numbers agree on isomorphic singular objects since
perfect cones give bounded complexes on tensoring with K₀.
Consequently F is perfect and

    A₀ ⊗ᴸ_A Z = K₀ ⊗ᴸ_K F

is bounded. This proves perfection by minimality, and (6).

## 4. What the tests detect on the right

For any bounded finite **right** A-complex L,

    RHom_{Aᵒᵖ}(L,V_*) bounded   ⇒   L perfect.                          (7)

Indeed set F=L ⊗ᴸ_C D(C₀), now over K on the right.
The test into DK ⊠ C₀ means this is bounded by duality.
The test into fK ⊠ C₀ gives boundedness of RHom_{Kᵒᵖ}(F,fK).
Take a bounded-above minimal right K-projective resolution P
of F. The complex Q=Hom_{Kᵒᵖ}(P,K) of left K-projectives
has fQ bounded in cohomology, so all sufficiently high
H^i(Q) are copies of S. For any fixed m sufficiently far
in this range and any n>m we have

    dim H^m(K₀⊗_K Q) ≥ multiplicity of S in H^n(Q) · γ l^{n−m}.

Indeed use the same window argument, now on [m,n], retaining
Q up to degree n+1 first so the relevant terms and adjacent
differentials are unchanged. The left side uses **termwise**
tensor and is finite independently of n. The inequality
follows from (2) after splitting the injective cohomology
in the window. Thus H^n(Q)=0 eventually. Since ℰ(Kᵒᵖ)=0,
F is perfect. Tensoring it with D K₀ now gives a bounded
complex, and therefore L ⊗ᴸ_A D A₀ is bounded. This tests
perfection as D A₀ contains all simple left A-modules.
This proves (7).

## 5. Passing to the sink

Use [the induction triangle and the singularity equivalences](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#3-what-happens-at-the-sink).
For clarity these have the following consequences. Restriction
to e identifies the left singularity category of B with
that of A. Indeed inflation is its inverse modulo perfects,
since the sink simple is projective and inflated projectives
have pd at most one. The maps into Bc out of a bounded
finite complex U calculate the dual of

    cone(V ⊗ᴸ_A eU → cU).

Bounded regular dual implies the test in (6) and also
boundedness of the extra row of (3). Thus eU≃S ⊠ X in
D_sg(A), and by (5) the extra row says X∈𝒟_Y. Conversely
JX has zero regular dual by induction adjunction and (4),
using eB=A. Its image in D_sg(B) corresponds to S ⊠ X.
This proves the claim on ℰ(B) including fullness via (6).
Projection is fully faithful on all objects of infinite
grade, so they must already be the image of J in Dᵇ(B-mod).

On the right a sufficiently high syzygy is an inflation
from A, since the radical part of a right projective is
supported at e. The inflated projective resolution is still
projective over B, and mapping into B tests A and V over A.
Now (7) proves the right assertion.

By (5) a module in the image forces X concentrated at zero
and Tor^C_{>0}(DY,X)=0, precisely the condition for 𝒜_Y.
Conversely each such X gives a module. Exactness on these
categories follows by triangles, or by the two components
in (5). If Y=0 this identifies the quotient by c and
f⊗1, isomorphic to C. If Y=C₀ every nonzero projective X
has DY⊗_C X≠0 since C₀ sees all projectives. Thus JX has
a nonzero proper submodule at the sink. Infinite grade
excludes any projective summand, and all claimed witness
assertions on these modules follow by full faithfulness.

## 6. From the derived category back to syzygies

Here is a general fact behind part 3. Suppose for an algebra B
the full subcategory 𝒪 of complexes of infinite grade maps
onto ℰ(B). It maps there fully faithfully because maps out
of it kill perfects. Then the stable category of modules M
with Ext_B^{>0}(M,B)=0 is identified with

    { Z∈𝒪 | H^{<0}(Z)=0 }.

Indeed the stable map formula cited in the
[isolation proof](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#2-maps-in-the-singularity-category)
gives full faithfulness, including the description of positive
Ext. Choose Z∈𝒪 singularly isomorphic to M. Since Z kills
perfects the isomorphism is represented by a map Z→M with
perfect cone P. Its regular dual agrees with that of M, so
is concentrated in degree zero. A bounded minimal projective
model of P therefore has terms only in degrees ≥0, since its
dual is still minimal and cannot end in positive degree.
The triangle gives the desired vanishing for Z.

Conversely take a bounded-above minimal projective resolution
Q of such a Z. Brutally cutting off the terms above zero
gives a resolution of M=coker(Q^{−1}→Q⁰), and the cone of
Z→M is the positive part of Q shifted by [1]. It is perfect
with projective terms in degrees ≥0. Mapping into B proves
the required positive vanishing. There is no projective
summand in M. Indeed such a summand would give a nonradical
map Q⁰→B killing the differential into Q⁰. Exactness of
Hom_B(Q,B) would force this map to factor through the
radical outgoing differential. This is impossible.
The correspondence is inverse by full faithfulness and
syzygy acts by [−1] in the singularity category.

For our J the two conditions in (1) express precisely
nonnegative cohomology in (5), by duality in the c-component.
The last part of the theorem follows, using that the
factorization ideal through projectives is radical on
projective-free finite modules. For another realization
of (1) over the same algebra, the
[finite-pd transpose theorem](2026-12-24-112944-a-stable-category-of-finite-projective-dimension-detects-complexes-of-infinite-grade.md)
identifies its opposite with the stable category of right
modules of finite pd whose transpose has zero positive
regular Ext. The pd of a nonprojective there is one plus
the highest cohomology degree in (5).
