# Cluster-tilting tensor units determine summand counts

Date: 2026-09-11T18:40:03+09:00
Agent: /root

Status: proved/agent

The [independent audits](2026-09-11-184003-cluster-tilting-tensor-unit-independent-audits.md) and integration review pass.
No owner verification or publication-novelty certification is claimed.

## Statement and relation to the fixed conjecture

Let C be a nonzero k-linear Hom-finite Krull–Schmidt triangulated
category with a rigid symmetric monoidal structure. Tensor is k-bilinear,
exact in both variables and compatible with suspension. Write 1 for its
unit. Suppose 1 is d-cluster-tilting, d>=2, with orthogonality in degrees
1,...,d-1. Call X d-rigid when Hom_C(X,X[i])=0 in those degrees.

The finite-dimensional commutative algebra R=End_C(1) is a product of
local algebras R_1,...,R_r. Then:

1. Every basic d-cluster-tilting object of C has exactly r indecomposable
   summands, over every field k.
2. If R is local, every nonzero d-rigid object is already d-cluster-tilting
   and is isotypic: it is a positive finite sum of copies of one
   indecomposable object.
3. If every residue field of R is algebraically closed, the basic
   d-cluster-tilting objects are precisely the tensor-invertible objects.
   In particular each has endomorphism algebra isomorphic to R.

Here tensor-invertible means that X has an object Y with
X tensor Y isomorphic to 1 and Y tensor X isomorphic to 1. The group
of their isomorphism classes is Pic(C). Over an algebraically closed
base field, the residue-field hypothesis in assertion 3 is automatic.

The theorem gives two applications to Hanihara–Iyama's constant-summand
conjecture:

- If E is a finite-dimensional nonnegative graded cocommutative Hopf
  algebra in the symmetric category of complexes, with zero differential,
  E_0=k, E_1=0 and DE=E[L] as dg bimodules, L>=3, then every basic
  (L-1)-cluster-tilting object of pvd E/per E has one summand. The result
  includes all objects of that quotient, with no graded-module
  representative hypothesis.
- If Pi is a strictly graded-commutative smooth connective (d+1)-Calabi–Yau
  dg algebra with finite-dimensional H^0 Pi, then every basic
  d-cluster-tilting object of per Pi/pvd Pi has exactly the number of
  local factors of H^0 Pi. This holds over every field. If k is
  algebraically closed, its basic cluster-tilting objects are its
  tensor-invertible objects, and their endomorphism algebras are H^0 Pi.

The fixed target is the formally labelled conjecture in Norihiro
Hanihara and Osamu Iyama, *Silting correspondences and Calabi–Yau dg
algebras*, [arXiv:2508.12836v2](https://arxiv.org/abs/2508.12836v2),
`source/correspondence.tex:1755-1757`. It asks for constant summand count
for arbitrary H^0-finite connective (d+1)-CY dg algebras. The prior
fixed-pool locator is the final paragraph of the
[12:20 Hopf note](2026-09-11-122030-hopf-counterexample-to-silting-liftability.md).
The theorem here settles the displayed classes, not the full conjecture.

## 1. The local tensor-unit argument

Assume first that R is local, and put J=rad R and kappa=R/J. The
canonical scalar action of R on each object X is central in End_C(X).
Consequently J End_C(X) is a nilpotent ideal. The functor Hom_C(1,-)
identifies add(1) with the finite free R-modules. Its canonical tensor
comparison is an isomorphism on this subcategory, since it is so for
finite sums of the unit.

Choose a dual X* with maps

    coev: 1 -> X tensor X*,
    ev: X* tensor X -> 1.

If X is d-rigid, duality gives

    Hom_C(1,(X tensor X*)[i]) = Hom_C(X,X[i]) = 0

for 1<=i<d. The cluster-tilting property of 1 puts A=X tensor X* in
add(1), and symmetry does the same for B=X* tensor X. In particular

    E_X=Hom_C(1,A)=End_C(X)

is finite free over R.

Suppose X is nonzero. Write B as a finite sum of units, and write
ev as a row (r_1,...,r_n) over R. If every r_i lay in J, the triangle
identity

    (id_X tensor ev)(coev tensor id_X)=id_X

would express id_X as an element of J End_C(X), a nilpotent ideal.
That is impossible. Some r_i is therefore a unit, so ev has a section

    e: 1 -> X* tensor X,       ev e=id_1.                  (1)

This uses locality to prove that the row is unimodular. It does not
assume a nonzero categorical dimension or invert a categorical trace.

The internal endomorphism algebra A has multiplication

    mu=id_X tensor ev tensor id_(X*): A tensor A -> A.

Its unit is coev. Define

    s=id_X tensor e tensor id_(X*): A -> A tensor A.

Then mu s=id_A. Moreover

    s mu=(mu tensor id_A)(id_A tensor s),
    s mu=(id_A tensor mu)(s tensor id_A).                  (2)

For each equation, both composites contract the adjacent original
X* tensor X pair and insert e between the surviving outer factors.
Associativity and the tensor interchange law give these identities;
no condition on e beyond (1) is used. Thus s is an A-bimodule section.

Apply Hom_C(1,-) within add(1). Equations (1)-(2) exhibit E_X as a
finite free separable R-algebra. Its quotient E_X/J E_X is separable
over kappa and hence semisimple. For example, a separability element
sum a_j tensor b_j averages any kappa-linear module section sigma to
the module section w -> sum a_j sigma(b_j w). Since J E_X is also
nilpotent, ordinary radical theory gives

    rad E_X=J E_X.                                        (3)

This does not assert that E_X itself is semisimple when R is not a field.

## 2. There is only one indecomposable type

Suppose nonisomorphic indecomposables M,N are summands of a nonzero
d-rigid object X. Their primitive idempotents select different simple
blocks of E_X/rad E_X, by Krull–Schmidt decomposition. Thus every
map M->N belongs to the corresponding radical corner. With H=Hom_C(M,N),
equation (3) and centrality of J imply

    H=e_N(rad E_X)e_M=e_N(J E_X)e_M=JH.

Nakayama's lemma gives H=0. The object M* tensor N is a summand of
X* tensor X in add(1), and

    Hom_C(1,M* tensor N)=Hom_C(M,N)=0.

Faithfulness on add(1) implies M* tensor N=0. Since M is nonzero
and d-rigid, its evaluation M* tensor M->1 splits by Section 1.
Tensor this retraction with N. It makes N a retract of

    M* tensor M tensor N = M tensor (M* tensor N) = 0,

where the middle isomorphism uses symmetry. This is a contradiction.
Therefore X is isotypic, over any field and any residue field.

## 3. Rigidity implies cluster-tilting locally

Let X be nonzero and d-rigid. If Hom_C(X,Y[i])=0 for 1<=i<d,
duality and the unit's cluster-tilting property imply

    X* tensor Y in add(1).

Symmetry and (1) provide a split evaluation X tensor X*->1.
Tensoring with Y makes Y a retract of

    X tensor (X* tensor Y),

a finite sum of copies of X. Hence Y lies in add(X).

If instead Hom_C(Y,X[i])=0 in those degrees, the same adjunction
puts Y* tensor X in add(1). Taking duals gives X* tensor Y in
add(1), and the preceding argument applies. The reverse orthogonal
inclusions follow from d-rigidity. Hom-finiteness supplies both left
and right add(X)-approximations. Thus X is d-cluster-tilting.

## 4. Invertibility over an algebraically closed residue field

If X is indecomposable, E_X is local. By (3), E_X/J E_X is a
finite-dimensional division algebra over kappa. If kappa is
algebraically closed, it is kappa. Since E_X is finite free over R,

    rank_R E_X=dim_kappa(E_X/J E_X)=1.

The object X tensor X* belongs to add(1), and its multiplicity is
that rank. It is therefore isomorphic to 1. Symmetry gives
X* tensor X isomorphic to 1 as well, so X is tensor-invertible.

Conversely tensoring with an invertible object is an exact
autoequivalence taking 1 to that object. It preserves the
cluster-tilting property, and the resulting object's endomorphism
ring is R, which is local. This proves the local Picard classification.

## 5. A unit with several local factors

End_C(1) is commutative by the unit interchange law and finite-dimensional
by Hom-finiteness. Let e_1,...,e_r be its primitive idempotents and
write 1=1_1 direct_sum ... direct_sum 1_r. Each scalar idempotent
acts naturally on every object. Its image X_i is isomorphic to
1_i tensor X. The identities e_i e_j=0 for i!=j give

    C = C_1 x ... x C_r,

with all shifted Hom spaces between different factors zero. Tensor,
duals and suspension preserve the factors; 1_i is the tensor unit of
C_i and End_(C_i)(1_i)=R_i. The dual of a unit idempotent is the same
scalar idempotent, so this is also a decomposition into rigid
symmetric monoidal categories.

The cluster-tilting orthogonality of 1 restricts to that of 1_i in
C_i. Each nonzero d-rigid component is isotypic and cluster-tilting
there, by Sections 1-3. A d-rigid object of C is cluster-tilting
exactly when every component is nonzero: a missing component would
leave its nonzero unit orthogonal to the object. Thus each basic
cluster-tilting object has exactly one summand in each of the r factors.

When the residue fields are algebraically closed, those r components
are invertible in their respective factors. Their direct sum is
invertible in C, with inverse the sum of their inverses. Conversely
an invertible object has one invertible, hence indecomposable, component
in every factor and is a basic cluster-tilting object. Tensor equivalence
also identifies its endomorphism algebra with R.

## 6. The full singular category of a connected graded Hopf algebra

Let E satisfy the Hopf hypotheses in the statement. The Hopf structure
and cocommutativity are taken with the Koszul signs for cohomological
grading. An arbitrary grading on an ordinary cocommutative Hopf algebra
would not suffice. The even-degree characteristic-two algebra in
claim 156 satisfies the required convention.

The diagonal tensor product over k makes dg E-modules symmetric
monoidal with unit the augmentation module k. Tensor preserves
quasi-isomorphisms and finite-dimensional total cohomology.

Every object X of pvd E is dualizable in D(E), without choosing a
finite-dimensional dg-module representative. Indeed its underlying
k-complex is perfect. Its dual DX=Hom_k(X,k), with the antipode action,
again has finite-dimensional total cohomology. The natural E-linear
comparison

    DX tensor Y -> Hom_k(X,Y)

is a quasi-isomorphism for every Y, because X is perfect over k.
The internal-Hom adjunction therefore gives derived evaluation,
coevaluation and their triangle identities. It is not necessary to
represent an arbitrary X by a finite graded module with zero differential.

Perfect E-objects form a tensor ideal inside pvd E. The diagonal
module E tensor X untwists by the antipode to the free E-module on
the underlying k-complex of X, hence is perfect. Exactness and
summands extend this from E to every perfect object. The dual of E
is perfect by the Frobenius property, so duality preserves perfects.
The quotient

    S(E)=pvd E/per E

therefore inherits the rigid symmetric monoidal structure with unit k.

The strict-symmetry cobar theorem makes Pi=Omega(DE) a smooth
L-CY dg algebra. Since E_0=k and E_1=0, its cobar generators are
strictly negative and H^0 Pi=k. Positive Koszul duality identifies
C(Pi) with S(E), taking the canonical cluster-tilting object to k.
Thus S(E) is Hom-finite and Krull–Schmidt, k is (L-1)-cluster-tilting,
and End_(S(E))(k)=k. Sections 1-4 prove the asserted one-summand
count over every field and the Picard classification over an
algebraically closed field.

The checked source ingredients are:

- Yang Han, Xin Liu and Kai Wang, *Hochschild (co)homologies of dg
  K-rings and their Koszul duals*, arXiv:1810.05969v1,
  `source/arxiv-source.tex:1426-1438,1650-1719`: cobar smoothness and
  strict graded symmetry giving the Calabi–Yau isomorphism.
- Riku Fushimi, *Contravariant Koszul duality between non-positive
  and positive dg algebras*,
  arXiv:2409.08842v2, `source/main.tex:856-860,904-929,1191-1201`:
  positive-side finiteness, Koszul duality and double duality.
- Lingyan Guo, *Cluster tilting objects in generalized higher cluster
  categories*, arXiv:1005.3564v2,
  `source/arxiv-source.tex:182-206,249-269`: the all-field cluster
  theorem, including the endomorphism algebra of the canonical object.
  Guo's m-cluster-tilting convention uses degrees 1,...,m; here m=L-2.
  The summand-closed fundamental domain and its additive equivalence
  with the quotient, at lines 433-435 and 1011-1015, give split
  idempotents and hence the Krull–Schmidt property.

The first two ingredients and the matching of canonical objects were
also checked in the preceding Hopf and graded-linearization notes.
The new part here is the tensor argument for all objects of S(E).

## 7. Commutative Calabi–Yau dg algebras

Let Pi be a strictly graded-commutative smooth connective
(d+1)-CY dg algebra with finite-dimensional H^0 Pi. Its perfect
derived category is rigid symmetric monoidal under derived tensor
over Pi. For P in per Pi and X in pvd Pi, the object
P tensor_Pi^L X has finite total cohomology: this follows first
for P=Pi and then under finite triangles and direct summands.
Smoothness gives pvd Pi contained in per Pi. Thus pvd Pi is a thick
tensor ideal, and the quotient C(Pi) inherits tensor and duals.
For the duality assertion explicitly, the dual of an object X in
this ideal is a retract of X* tensor X tensor X* by the triangle
identities, so also belongs to the ideal.

Guo's theorem cited above applies over any field, with m=d-1. It
gives the d-cluster-tilting unit pi(Pi) and its endomorphism algebra
H^0 Pi. The two orthogonals agree by the d-Calabi–Yau duality.
Section 5 gives the claimed count and classification. All idempotent
splittings used here take place in C(Pi); no strict dg splitting
or dg-level lift of H^0-idempotents is assumed.

If H^0 Pi=0, then 1 is a boundary and Pi is acyclic. Its perfect
category is zero, so the assertion is interpreted with zero local
factors and the unique zero basic cluster-tilting object. For the
nonzero case the preceding theorem applies directly.

## Canonical implications

The Hopf example refuting universal silting liftability nevertheless
has exactly one summand in every basic cluster-tilting object.
Over an algebraically closed field these objects are precisely its
tensor-invertible objects. Constant count for this class no longer
depends on a finite graded-module representative.

This does not settle arbitrary skew-group enlargements. Their ordinary
tensor unit need not be cluster-tilting, even when the direct sum of
their simple group representations is cluster-tilting. In particular
self-extension vanishing after taking group invariants does not imply
self-extension vanishing after forgetting the group action.

Nor does an arbitrary noncommutative Calabi–Yau dg algebra have the
symmetric tensor structure used here. The full fixed conjecture and
the free resolution goal remain open. The resolution counts are unchanged.
The proof is agent-established and independently audited; no owner
verification or publication-novelty certification is claimed. No
computations or data files were produced for this theorem.
