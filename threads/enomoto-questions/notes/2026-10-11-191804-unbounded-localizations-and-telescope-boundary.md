# Unbounded semisimple embeddings, smashing localizations, and the telescope boundary

Date: 2026-10-11T19:18:04+09:00
Agent: OpenAI coding agent
Status: proved/agent; deductions from the constructing-agent semibrick, not independently audited or owner-checked

## Scope and principal conclusions

Serves: the owner's request to investigate large-module and unbounded-derived
consequences of the fixed infinite all-degree self-orthogonal semibrick,
including telescope/smashing questions. Work over a characteristic-zero field
k with LEFT C-modules. Write D(C)=D(Mod C), and D=Hom_k(-,k).

We use the [recorded input](2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md):

    Hom_C(L_m,L_n)=delta_(m,n) k,
    Ext_C^{>0}(L_m,L_n)=0,
    dim L_n=4(n+1), pd_C L_n=infinity.                  (1)

Here Loc denotes closure under triangles, all shifts and all set-indexed
coproducts. A localization kernel is smashing when the fully faithful right
adjoint of its quotient functor preserves coproducts; equivalently its
associated endofunctor localization preserves coproducts.

For any subset S of N we obtain:

1. A coproduct-preserving fully faithful embedding
   F_S:product_(n in S) D(k)->D(C), with image Loc{L_n:n in S}.
   This image has no nonzero ambient compact objects and is NOT smashing
   when S is nonempty.
2. A localization Phi_S:D(C)->product_(n in S) D(k), whose right adjoint
   uses PRODUCTS, not sums. Its kernel K_S is smashing exactly when S is
   finite (including the empty set).
3. Consequently the countable intersection of the singleton smashing
   kernels K_{ {n} } is a non-smashing, non-compactly-generated
   localization kernel. Its quotient has no single compact generator.
4. The nonzero reduced product U=(product_n L_n)/(direct_sum_n L_n)
   belongs to that intersection and is right orthogonal to Loc{L_n}.

None of these statements is a telescope counterexample. We have NOT
established whether any finite-S smashing kernel K_S fails compact
generation. This is the exact remaining telescope test.

No new computations, data outputs, independent audit, or novelty claim
is involved. The constructions below work formally for a family of finite
modules satisfying (1); their relevance here is that the fixed C supplies it.

## 1. Tor orthogonality and unbounded conventions

Finite-dimensional tensor-Hom duality gives

    DL_n tensor_C^L L_m ~= delta_(n,m) k in D(k).        (2)

Indeed the dual of Tor_a(DL_n,L_m) is Ext_C^a(L_m,L_n).
The diagonal degree-zero identification is evaluation, which is nonzero
and hence an isomorphism of one-dimensional spaces.

DL_n has a resolution by finitely generated right C-projectives in every
degree. Thus Tor_a(DL_n,-) commutes with products of modules as well as
coproducts. For arbitrary vector spaces V_m, (2) implies

    DL_n tensor_C (product_m (L_m tensor_k V_m)) ~= V_n,
    Tor_a^C(DL_n,product_m (L_m tensor_k V_m))=0 (a>0).  (3)

The statement is about products of MODULES. It does not claim that
DL_n tensor_C^L - commutes with arbitrary products of unbounded complexes.
We handle that issue explicitly below.

For a set S put A_S=product_(n in S) Mod k, the category of arbitrary
families of vector spaces. This is a semisimple Grothendieck category;
every complex splits into its cohomology. Its derived category is
D(A_S)=product_(n in S) D(k). For infinite S this is NOT the module or
derived category of the unital ring product_(n in S) k: modules over
that ring also include objects not determined by the coordinate
idempotents. No infinite-product ring-epimorphism claim is made here.

## 2. The coproduct embedding and its compactness defect

Define

    F_S((V_n))=direct_sum_(n in S) (L_n tensor_k V_n),    (4)

on complexes. It is exact and preserves coproducts. On modules it is
fully faithful, and all positive ambient Ext between its image modules
vanish. To see the latter, Ext out of a direct sum becomes a product,
while each L_n has a degreewise finitely generated projective resolution
and hence its Ext functors commute with coproducts. Equation (1) applies.

For completeness, this proves full faithfulness on UNBOUNDED derived
categories too. Both source and target image complexes can be represented
by zero-differential complexes of sums of the L_n. For an image module M
and such a complex Y, a bounded-above projective resolution of M gives

    Hom_{D(C)}(M,Y[t]) ~= Hom_C(M,H^t Y).                (5)

The Hom totalization is a product over the target degrees, products of
vector spaces are exact, and all the positive Ext to each target term
vanish; negative Ext between modules also vanish. Decomposing the source
complex as the coproduct of its cohomology shifts then proves the full
faithfulness of (4), with no boundedness assumption on either complex.

Its image is precisely S_S=Loc{L_n:n in S}: it is closed under cones and
coproducts by full faithfulness, and every image object is a coproduct of
shifts of the L_n. Each L_n is compact IN S_S, corresponding to a single
coordinate k in D(A_S). But it is not compact in D(C), by infinite pd.

If S_S were smashing, its inclusion would have a coproduct-preserving
right adjoint. Adjunction would then make each intrinsically compact
L_n compact in D(C), a contradiction. Therefore S_S is not smashing
when S is nonempty.

Also S_S intersect perf C=0. A perfect C-complex has bounded finite-dimensional
cohomology. If it belongs to S_S, it is therefore a finite sum of shifts
of finitely many L_n. Any nonzero such object has a shifted L_n as a
summand, which cannot be perfect.

These arguments distinguish relative compactness from ambient compactness.
The localizing lattice interval [0,S_N] is Boolean, isomorphic to P(N):
every object splits into coordinate shifts, and any nonzero coordinate
has k as a summand of a sum of shifts. This is an unbounded version of
the earlier bounded semisimple embedding, not a smashing-subcategory claim.

## 3. The simultaneous localization uses a product right adjoint

Define

    Phi_S(X)=(DL_n tensor_C^L X)_(n in S),
    Psi_S((V_n))=product_(n in S) (L_n tensor_k V_n).     (6)

Tensor-Hom adjunction gives Phi_S left adjoint to Psi_S. On each
coordinate, RHom_k(DL_n,V_n)=L_n tensor_k V_n because DL_n is finite
and k is a field. Products in D(C) may be computed by termwise products,
which preserve quasi-isomorphisms since products of modules are exact.

We prove that the counit Phi_S Psi_S -> Id is an isomorphism. For objects
of A_S in degree zero this is exactly (3), including all positive Tor
vanishing and the evaluation counit. For an arbitrary object V of D(A_S),
choose a zero-differential cohomology representative. Then Psi_S(V) is a
zero-differential complex whose degree-q term is

    product_(m in S) (L_m tensor_k H^q(V_m)).

Each term satisfies (3). Tensor a bounded-above projective resolution of
DL_n with this complex. Since its second differential is zero, the tensor
totalization splits as a DIRECT SUM over q of the corresponding shifted
module tensor complexes. Cohomology commutes with this sum, and (3)
leaves only H^q(V_n) in degree q. Thus the counit is a quasi-isomorphism
for every V. This argument is why no unjustified interchange of unbounded
products and derived tensor is needed.

Consequently Psi_S is fully faithful and Phi_S is a localization with

    K_S=ker Phi_S,
    D(C)/K_S ~= product_(n in S) D(k).                  (7)

For finite S, Psi_S=F_S, and this is the localization coming from the
[finite semisimple homological epimorphism](2026-10-11-172416-self-orthogonal-semibrick-consequences.md#4-homological-ring-epimorphisms-with-unbounded-semisimple-rank)
C->product_(n in S) M_(4(n+1))(k), up to Morita equivalence.
For infinite S, the two embeddings F_S and Psi_S are different.

## 4. Exactly which of these kernels are smashing?

For finite S, Psi_S preserves coproducts, so K_S is smashing.

For infinite S, let E_n be the object of A_S with k at coordinate n and
zero elsewhere. The coproduct comparison for Psi_S is

    direct_sum_(n in S) Psi_S(E_n) -> Psi_S(direct_sum_(n in S) E_n),
    direct_sum_(n in S) L_n       -> product_(n in S) L_n.        (8)

This is not an isomorphism. Thus Psi_S does not preserve coproducts,
and K_S is NOT smashing. In particular it cannot be generated by
ambient compact objects: a localizing subcategory generated by compact
objects is smashing.

Equivalently, the quotient in (7) has no single compact generator for
infinite S. Its compact objects have finite coordinate support and a
bounded finite-dimensional complex at every nonzero coordinate. No one
such object generates all coordinates. A smashing quotient of D(C)
would instead have the compact generator Phi_S(C). This also shows that
for infinite S, D(C)/K_S is not equivalent to the unbounded derived
category of any ordinary unital ring or any single-object unital dg
algebra. It does have a set of compact generators, one per coordinate.

It follows directly from the definition that

    K_S=intersection_(n in S) K_{ {n} },
    L_m in K_S iff m notin S.                           (9)

Thus the K_S are pairwise distinct. The finite-S kernels are smashing,
but an infinite intersection of these singleton smashing kernels is not.
For example the decreasing chain K_{ {0,...,r-1} } consists of smashing
kernels, whereas its intersection K_N is non-smashing.

More precisely, [K_N,D(C)] in the localizing-subcategory lattice is a
Boolean interval. Via (7) for S=N, its members correspond to coordinate
supports in product_n D(k), so they are exactly the K_S, in reverse
subset order. This refers to literal intersections of localizing
subcategories; it does not identify such an infinite intersection with
a meet inside any separately defined lattice of smashing subcategories.

## 5. A nonzero object missed by all coordinate localizations

Use T=direct_sum_n L_n, P=product_n L_n, and U=P/T from
[the companion large-module proof](2026-10-11-191804-large-perpendicular-and-product-sum-defect.md).
Equations (2)--(3) show that the map T->P becomes an isomorphism under
every DL_n tensor_C^L -. Consequently

    0!=U belongs to K_N.                               (10)

In fact the endofunctor localization Psi_N Phi_N fixes every L_n but
sends T=direct_sum_n L_n to P=product_n L_n. Its unit at T is the
canonical inclusion, and its localization triangle has kernel term
U[-1]. Thus the same explicit sequence witnesses the failure of
coproduct preservation.

The same note proves Hom_{D(C)}(L_n,U[a])=0 for every n and every a.
Hence U lies in S_N^perp, where all shifts are included. It cannot lie
in S_N, whose coordinate generators detect all its objects. In particular
S_N is not closed under products: otherwise P and then U would belong
to it.

Conversely, Hom_{D(C)}(U,L_n[a]) also vanishes for every individual n,a,
but Ext_C^1(U,T)!=0. It would therefore be wrong to promote this
individual left orthogonality to U in {}^perp S_N. The obstruction is
exactly the infinite coproduct T.

## 6. What is, and is not, established about telescope conjectures

The classical telescope assertion for D(C) asks whether every smashing
kernel K satisfies

    K=Loc(K intersect perf C).                          (11)

Our non-compactly-generated subcategories S_S (nonempty S) and K_S
(infinite S) are NOT smashing. They do not refute (11). On the other
hand, the finite-S kernels ARE smashing, but we have not decided (11)
for them. Infinite projective dimension of the local objects L_n does
not decide compact generation of their complementary kernel. Nor does the rank-one map on
projective K_0 from the earlier note decide this: for a compactly generated
kernel, the compacts of the quotient are the IDEMPOTENT COMPLETION of the
Verdier quotient of compacts. One cannot assume that the corresponding
K_0 map is surjective and deduce a rank bound from it.

There is a concrete starting collection of compacts in every K_S:
Ce and the three modules Z_j of
[the preceding perpendicular proof](2026-10-11-185853-perpendicular-injectives-surjective-arrow-obstruction.md#2-three-monomorphisms-of-c-projectives).
For Ce this follows from eL_n=0. For Z_j, tensor its length-one
projective resolution with DL_n; the resulting t-map is an isomorphism.
Thus all finite-S localizations factor through the compactly generated
localization by Loc(Ce,Z_0,Z_1,Z_2). Classifying the residual kernel is
a specific further task; no ordinary algebra realization of this
intermediate derived quotient is asserted.

Literature checks and scope:

- Bernhard Keller, *A remark on the generalized smashing conjecture*,
  Manuscripta Math. 84 (1994), 193--198; existing local derivative
  `references/derived/text/keller-generalized-smashing-1994.txt`, pages
  1--3, supplies the definitions and a genuine counterexample over a
  non-noetherian commutative ring. Its idempotent radical ideal argument
  is not an argument about our finite-dimensional C.
- Krause--Stovicek, *The telescope conjecture for hereditary rings via
  Ext-orthogonal pairs*, arXiv:0810.1401v2, local source lines 1156--1223,
  proves the classical assertion for hereditary rings and recalls that
  compacts in D(Mod A) are precisely perfect complexes. C is not covered
  by that hereditary hypothesis.
- Hrbek--Sabatini, *Telescope conjecture for quiver representations over
  artinian rings*, arXiv:2509.14179v2, local
  `source/main__reviewed_.tex`, lines 155--178 and 534--549, treats path
  algebras RQ over commutative artinian R. It does not assert the result
  for arbitrary finite-dimensional bound-quiver algebras such as C.
- The module-cotorsion-pair telescope statement has a different direct-limit
  closure hypothesis; the companion note shows explicitly why our pair
  fails it. Neither a module-telescope nor a t-structure-telescope
  counterexample is being claimed.

These are targeted scope checks, not a comprehensive contemporary status
or novelty audit. In particular historical statements about stable
homotopy theory in old sources are not adopted here.

## Canonical implications

Record the two unbounded embeddings separately: sums give a localizing
image, products give the right adjoint of the simultaneous localization.
Record the finite/infinite smashing dichotomy for K_S and the explicit
reduced-product object. Keep the classical telescope question for the
finite-S smashing kernels unresolved. The owner's request authorizes
this directed exploration, not an autonomous telescope-resolution campaign.
