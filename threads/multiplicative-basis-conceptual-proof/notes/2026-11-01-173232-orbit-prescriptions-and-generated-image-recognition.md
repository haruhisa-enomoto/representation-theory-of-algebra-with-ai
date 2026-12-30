# Orbit prescriptions and recognition with generated images

Date: 2026-11-01T17:32:32+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proofs, not independently
audited or owner-checked. No computational or novelty claim.

## 1. The remaining equivariance problem

The [Boolean-relation criterion](2026-11-01-172343-boolean-relations-and-image-generated-transports.md)
handles arbitrary-rank transports whose images lie in the span of canonical
incoming lines, but assumes trivial projective monodromy. Its proof extends
an independent set inside an admissible spanning set. The final example
there shows that this extension need not be equivariant: an invariant
spanning set in a permutation module can contain no permutation basis.

This note removes that monodromy restriction. Prescribe the binary
evaluation of each orbit of a possible permutation module. Canonical
Hom→Ext¹ connecting kernels decide whether those finite prescriptions
can be realized, including the prescribed incoming vectors. Binary
Plücker coordinates separate this finite orbit test from the existing
monomial equations. No basis of an unknown k-vector space is searched.

The resulting theorem covers arbitrary-rank diagrams with generated
images over finite posets in characteristic two, with arbitrary normalized
monodromy and arbitrary scalar twists. The generated-image hypothesis
remains. The full characterization of general algebras remains open.

## 2. A relative extension theorem for finite orbit prescriptions

This local result works over any finite field F and any field extension
k/F. Let H be a finite group, V a finite kH-module and D⊂V an
H-permuted independent set. Put W=kD and Q=V/W, and assume

    0→W→V→Q→0 splits; Q is an actual permutation module.          (2.1)

Let Ω⊂V* be an FH-form of its k-span S, stable under H, whose
evaluations on D lie in F. Put U=Hom_F(Ω,F), and let E⊆U be any
H-stable subset. Write p_D:D→U for evaluation. Require p_D(D)⊆E.

For K≤H, up to conjugacy, let P_K=k[H/K] and define

    R_K(V,S)=im[Hom_kH(V*,P_K)→Hom_kH(S,P_K)]
            =ker[Hom_kH(S,P_K)→Ext¹_kH(V*/S,P_K)].                (2.2)

Its ambient space is k⊗Hom_FH(Ω,F[H/K]). These are images of
restriction, equivalently kernels of the canonical connecting maps.

Enumerate finite H-sets

    X=D ⊔ X',        kX'≅Q.                                    (2.3)

Only finitely many orbit multiplicity vectors are possible, since
|X'|=dim Q. They are tested by Krull–Schmidt multiplicities of
k[H/K]. Enumerate the H-maps p:X→E with p|D=p_D. A map on a
transitive orbit H/K is specified by one point of E fixed by K.
Each such p gives an FH-map

    j_p:Ω→(FX)*,       j_p(r)(x)=p(x)(r),                         (2.4)

and restriction images

    R_K(p)=im[Hom_FH((FX)*,F[H/K])
                       →Hom_FH(Ω,F[H/K])],                      (2.5)

where the arrow is precomposition with j_p. No injectivity assumption
on j_p is made when enumerating these finite candidates.

### Theorem 2.1

Under (2.1), there is an H-permuted basis of V containing D and with
all its Ω-evaluation vectors in E if and only if one candidate (X,p)
in (2.3)–(2.4) satisfies

    R_K(V,S)=k⊗_F R_K(p) for every K≤H.                          (2.6)

**Necessity.** Take X to be the basis as an H-set, with its actual
incoming subset D, and let p record its evaluations. The corresponding
isomorphism kX→V identifies S→V* with k⊗j_p. Restriction commutes
with extension of scalars, so (2.6) follows.

**Sufficiency: pass to injectives.** Put

    P=⊕_K P_K,        Γ=End_kH(P),
    I(T)=D_k Hom_kH(T,P).

Use right Γ-modules. On add(P), I is covariant, fully faithful and
takes values in injectives: Hom(-,P) is the contravariant equivalence
to projective left Γ-modules, followed by vector-space duality. The
regular summand kH occurs, and the symmetric group-algebra pairing
identifies the corresponding component of I(T) naturally with T.

Let R=⊕_K R_K(V,S). It is stable under postcomposition by Γ. Its
dual Y=D_kR is the image of I(S)→I(V*), hence embeds in I(V*).
Condition (2.6) says that the image under restriction from (kX)* is
the same R. Thus I(S)→I((kX)*) factors through an embedding of the
same Y. At the regular component this already implies that k⊗j_p
is injective, since the original S→V* is injective and kH is injective.

Identify kD with W by its labelled vectors. Splitting (2.1) and (2.3)
give

    I(V*)≅I(W*)⊕I(Q*),
    I((kX)*)≅I(W*)⊕I(Q*).

Both embeddings of Y have the same first component a:Y→I(W*).
Indeed p agrees with actual evaluation on D, so their precompositions
with the surjection I(S)→Y are both induced by restriction S→W*.

**Sufficiency: preserve the incoming vectors.** Write the embeddings as
(a,b_1) and (a,b_2). On K_0=ker a, both b_i are embeddings into
the finite injective module I(Q*). Any two embeddings of one finite
module into the same finite injective module are conjugate by an
automorphism. To see this, extend them to embeddings of its injective
envelope, using injectivity of the target and essentiality of the module
in its envelope; those embeddings split, and their complements are
isomorphic by Krull–Schmidt. The induced isomorphism of the envelope
summands therefore extends to an automorphism of the target.

Choose c with c b_1=b_2 on K_0. The difference b_2−c b_1 then
factors through a(Y)⊆I(W*), and injectivity of I(Q*) extends the
factor to h:I(W*)→I(Q*). The automorphism

    (w,q)↦(w,h(w)+c(q))

takes the first embedding to the second and preserves projection to
I(W*). Full faithfulness on add(P) makes it an isomorphism
f:V*→(kX)* preserving projection to W*. At the regular component,
f|S=k⊗j_p. Dualizing gives f*:kX→V fixing the vectors of D and
giving the basis X exactly the prescribed evaluations p. This is the
required permutation basis. □

This is an extension theorem for finite prescriptions, rather than a
test involving only the dimensions of Hom or Ext. It needs neither
projectivity over kH nor a spanning hypothesis on S.

## 3. A finite Plücker-support test in characteristic two

Now let F=F₂ and k be algebraically closed. Suppose

    Ω=⊕_A Ω_A

is a direct sum of FH-submodules, and the allowable normalizations of
the observed forms are Ω_θ=⊕_A θ_A Ω_A, θ_A∈k×. We identify all
of them with the abstract Ω by componentwise scaling. Suppose the
admissible set E and the incoming evaluation map p_D are fixed under
these identifications. Section 4 verifies this for the application.

For each K choose an F₂-basis of

    U_K=Hom_F₂H(Ω,F₂[H/K])
        =⊕_A Hom_F₂H(Ω_A,F₂[H/K])

respecting the displayed summands. These are bases of specified finite
Hom spaces, not bases being sought for V. Write p_K,J for the Plücker
coordinates of R_K(V,S) in k⊗U_K, and select a nonzero p_K,J0.
Let w_A(J) count coordinates from summand A in the exterior coordinate J.

Under normalization θ, restriction to Ω_θ, identified with Ω,
multiplies the coordinates from summand A by θ_A. Thus the transformed
Plücker coordinates are

    p_K,J ∏_A θ_A^{w_A(J)}.                                    (3.1)

For a finite candidate (X,p), all Plücker coordinates of R_K(p)
belong to F₂. Its nonzero coordinates are therefore all one, after
choosing any basis of that subspace. Equality (2.6) for Ω_θ is exactly:

    dim R_K(p)=dim R_K(V,S),
    supp Pl(R_K(p))=supp Pl(R_K(V,S)),                           (3.2)

and

    ∏_A θ_A^{w_A(J)−w_A(J0)}=p_K,J0/p_K,J
                         for every nonzero p_K,J.              (3.3)

Here support means the set of nonzero exterior coordinates in the fixed
ambient basis. Rank-zero spaces use their unique exterior coordinate one.
Condition (3.2) is a finite test on the orbit prescriptions, independent
of θ. Condition (3.3) is the same monomial rationality condition as in
the earlier extension-kernel theorem. It is independent of the particular
candidate once the support test has passed. Equality of projective
Plücker vectors implies equality of the subspaces, so these conditions
are also sufficient. This proves the separation of finite choices from
continuous scalar normalization.

## 4. Application to arbitrary-rank diagrams with generated images

Let P be any finite poset and M a finite-dimensional diagram over k,
with transports T_xy:V_x→V_y of arbitrary ranks. Set

    A(P,M)=[k M;0 I(P,k)].

Zero fibers are permitted. At each component C of the graph of positive
invertible transports choose a base fiber V_C and actual tree maps τ_x.
For an invertible edge put

    A_xy=τ_y⁻¹T_xyτ_x,
    λ_xy^{d_C}=det A_xy,
    h_xy=λ_xy⁻¹ A_xy,       d_C=dim V_C.

Take λ_xy=1 on tree edges. Let H_C be generated by the h_xy and all
scalar d_C-th roots of unity. The finite normalized-monodromy argument
in the [preceding note](2026-11-01-165413-projective-quotients-and-unobserved-mixed-transports.md),
§2, applies without a restriction on noninvertible ranks. Normedness
forces |H_C|≤d_C d_C! and supplies a character

    χ_C:H_C→μ_dC(k),       χ_C(ζI)=ζ⁻¹.                         (4.1)

Indeed, after making incidence scalars one on the trees, scaled
invertible maps are permutation matrices. Their determinants are one
in characteristic two. Normalized maps lie in a scalar multiple of a
permutation group, and the only scalar permutation matrix is the identity.
This proves the finite bound and the relation consistency for (4.1).

Close the seed incoming lines of the Boolean note under forward transport
by every map and inverse transport by invertible maps. The seeds are
rank-one noninvertible images and all one-dimensional fibers. Dependence
of distinct incoming lines obstructs normedness. The closure procedure
terminates either at a finite independent family or with this obstruction.
In tree coordinates write I_C for the resulting H_C-stable line family,
and W_x for the span at each vertex. The remaining scope hypothesis is

    Im T_xy⊆W_y for every noninvertible T_xy.                    (4.2)

Failure of (4.2) is outside scope, not a nonexistence conclusion.

For a character choice (4.1), use the twisted action h⋅v=χ_C(h)hv.
Require incoming line stabilizers to act trivially on their lines, the
sequence 0→W_C→V_C→Q_C→0 to split, and Q_C to be an actual
permutation module for this action. Choose equivariant nonzero vectors
w_Cl on the incoming lines. Every other equivariant choice is
β_C,o(l)w_Cl, with one nonzero scalar per line orbit.

By (4.2), every nonzero noninvertible map from C to D has unique rows

    τ_y⁻¹T_xyτ_x(v)=Σ_{l∈I_D} f_xy,l(v)w_Dl.                    (4.3)

Close the nonzero row lines at C under the contragredient H_C-action.
Require their matroid to be binary. Choose a binary normalization
r_e=d_e f_e, including a compatible d_e for each actual row occurrence.
Its F₂-span Ω_C is an F₂-form of the observed space S_C⊆V_C*.

Require some component rescaling of this normalization to be stable under
the twisted H_C-action. This is a finite monomial test. More explicitly,
if h takes the normalized representatives in matroid component a to
κ_ha times those in component σ_h(a), the equations are

    α_a κ_ha=α_σh(a).                                          (4.4)

Here κ is computed for the already twisted contragredient action, so
no separate character factor is suppressed. Binary projective uniqueness
makes κ constant on a matroid component. If a solution exists, absorb
one into Ω_C. The remaining stable normalizations are

    Ω_C,θ=⊕_A θ_CA Ω_CA,

where A ranges over H_C-orbits of matroid components. Each Ω_CA is
an F₂H_C-submodule. A stable binary form has a unique nonzero binary
representative on each observed line, so H_C permutes the r_e.

Define U_C=Hom_F₂(Ω_C,F₂). Its finite admissible subset is

    E_C={u∈U_C : u(h⋅r_xy,l)u(h⋅r_xy,m)=0
           for all h∈H_C and all distinct rows l,m of each map}. (4.5)

Including all translates makes E_C invariant. A point gives at most one
nonzero output in every row group and every translate. For the incoming
line set L_C=I_C, prescribe p_L(l) by

    p_L(l)(r_e)=1 if f_e(w_Cl)≠0, and 0 otherwise.               (4.6)

Check that these prescribed generator values define an element of U_C
and lie in E_C. If they do not, no scalar solution can produce a normed
basis. When they do, p_L is H_C-equivariant, since both line and row
families are equivariant. Neither E_C nor p_L depends on the remaining
θ and β variables. This verifies the hypothesis used in §3.

Keep the following equations in nonzero θ, β and incidence scalars s:

    θ_C,A(e) β_C,o(l) d_e f_e(w_Cl)=1
                              for all nonzero evaluations;    (4.7)
    s_xy=β_D,o(l) θ_C,A(e) d_e
                              for actual row e=(xy,l);        (4.8)
    s_xy λ_xy=χ_C(h_xy)        for invertible maps;              (4.9)
    s_xy s_yz=s_xz            for every strict triple.         (4.10)

Zero rows impose no equation (4.8); zero maps still participate in
(4.10). Add the Plücker equations (3.3) for the canonical kernels
R_K(V_C,S_C), using the twisted module and its observed dual inclusion.
All these equations form one finite monomial system. It has a solution
exactly when its constants multiply to one on every integer relation
among the exponent vectors, by divisibility of k×.

Finally, for each C enumerate the finite H_C-sets X=L_C⊔X' with
kX'≅Q_C and the maps p:X→E_C extending p_L. Require at least
one candidate to pass (3.2) for every subgroup K≤H_C. This finite
test uses only permutation-module multiplicities, the admissible finite
patterns, and restriction images in specified finite-field Hom spaces.

### Theorem 4.1

Over algebraically closed k of characteristic two, assume (4.2) after
the necessary incoming-line tests. Then A(P,M) has a normed
multiplicative basis if and only if the normalized groups pass the finite
bound and some character choices (4.1) pass all the splitting, permutation,
binary, stable-normalization, finite orbit and scalar tests in §4.

There is no restriction on noninvertible ranks or projective monodromy,
and no assumption that the observed forms span the dual fibers. No
projectivity of Q_C or vanishing of poset cohomology is required.

**Necessity.** Align the primitive idempotents of a normed basis. The
incidence vectors give a multiplicative scalar cocycle s and the fiber
bases give pointed scaled transports. Normalize s to one on invertible
trees. The group and character construction above now gives permutation
actions. Incoming lines are basis lines, their span splits, and the
remaining basis is a permutation basis of Q_C.

Normalize each observed row to its unique nonzero 0–1 representative in
that fiber basis. Its translates are also binary rows, so they give a
stable binary normalization of the prescribed kind. All scalar equations
follow by evaluation and by comparing actual map coefficients. The fiber
basis, as an H_C-set, supplies a candidate X with evaluations p in E_C
and the required incoming values. Theorem 2.1 gives equality (2.6).
Section 3 then gives the finite support test and the Plücker equations.

**Sufficiency.** Choose successful characters and candidates and solve
the monomial system. In each component let

    D_C={β_C,o(l)w_Cl:l∈I_C}.

It is an independent H_C-permuted set. Equations (4.7) give it the
prescribed Ω_C,θ-evaluations p_L. Section 3 converts the support test
and (3.3) into the exact equalities (2.6). Theorem 2.1 therefore gives
an H_C-permuted basis of V_C containing D_C with evaluations in E_C.

Transport these bases along the trees. Equation (4.9) makes every scaled
invertible map a permutation. For a noninvertible map, (4.2) puts its
image in the prescribed target span; (4.8) makes its coefficients the
normalized row evaluations. By (4.5) these coefficients are zero or one
with at most one nonzero entry per source basis vector. Thus all scaled
maps are pointed. Equation (4.10) makes the incidence vectors multiply
correctly, giving a multiplicative basis of A(P,M).

As in the Boolean note, every radical-power corner from the new vertex
is a sum of images of composites of transports, hence a coordinate
subspace. Incidence corners are already radical-adapted. The constructed
basis is normed. □

The two implications also prove independence of all temporary trees,
representatives, stable reference normalizations and finite Hom bases.
The tests are finite but no efficiency bound is asserted.

## 5. A realized obstruction to omitting the orbit test

Take the six-element crown Q with minimal vertices a_1,a_2,a_3 and
maximal vertices b_1,b_2,b_3. Its six comparisons are a_i<b_i and
a_i<b_{i+1}, with indices modulo three. Put k³ at every vertex and
use identity transports except on a_2<b_3, where the map is the cyclic
coordinate permutation g of order three. This local system has monodromy
C₃ acting on its regular three-dimensional permutation module.

Adjoin maximal vertices z_1,z_2 above b_1, with the forced comparisons
a_1,a_3<z_j, and adjoin minimal vertices u_1,u_2 below both z_j.
There are no further comparisons. Put k² at each z_j and k at each
u_i. Map u_i to the i-th coordinate vector of each target. At b_1
write x,y,z for the coordinate forms and L=x+y+z; take

    T_b1,z1=(L,x+y),       T_b1,z2=(L,y+z).                      (5.1)

The maps from a_1,a_3 to z_j are these composites. There is exactly
one intermediate b-vertex for each such comparable pair, so the diagram
relations hold. All these maps have rank two. Every noninvertible image
is contained in the span of the two forced coordinate lines at its target.
There are no incoming lines in the k³ local-system component.

The observed row lines in that component are represented by

    L, x+y, y+z, z+x.

They span the full dual and have a binary matroid. The standard F₂-form
is stable. Incoming splitting and permutation type hold, all scalar
equations admit the value one (with the prescribed inverse character on
the scalar kernel of the normalized group), and V*/S=0. Thus every
old connecting kernel is the whole ambient Hom space and is rational.

Nevertheless the admissible set is

    E={u : L(u)(x+y)(u)=L(u)(y+z)(u)=L(u)(z+x)(u)=0}
     ={000,110,101,011,111}.

It spans F₂³, so the Boolean linear-intersection test also passes.
Its nonzero C₃-orbits are the singleton {111} and the dependent triple
{110,101,011}. Hence it contains no permutation basis.

No other normalization or incidence character repairs this. The observed
line kL is fixed by actual g. In any stable binary normalization its
unique nonzero binary vector must be fixed by the twisted action, so
χ(g)=1. The row matroid has two components, {L} and the three pair
sums; their remaining independent scalar rescalings commute with g and
leave the abstract admissible set and its orbit structure unchanged.
Since S=V*, the evaluation map is an isomorphism. A normed basis
would therefore give a permutation basis inside this same E, impossible.
Theorem 4.1 proves nonnormedness, with precisely the finite orbit test failing.

The poset has ten vertices and sixteen strict comparisons: six in Q,
two from b_1 to z_j, four forced comparisons from a_1,a_3, and four
from u_i. Its incidence algebra has dimension 26. The module has
dimension 6·3+2·2+2=24, so A(P,M) has dimension 51.
This is a symbolic example, not a computational certificate or a
minimal-dimension claim. Replacing (5.1) by (x,y) and (y,z) gives a
normed diagram with the same poset, fiber dimensions and transport ranks:
the standard bases and the existing permutation g then work directly.

## 6. Relation to the preceding criteria and literature

The local result in §2 uses the classical permutation-generator category,
not a new functor category. After a local catalog search again returned
no G-functor item, Yoshida's original text was consulted at
<https://www.jstage.jst.go.jp/article/jmath1948/35/1/35_1_179/_pdf>:
Tomoyuki Yoshida, *On G-functors (II): Hecke operators and G-functors*,
J. Math. Soc. Japan 35 (1983), 179–190, Theorem 4.3, printed pp. 185–186.
It identifies cohomological G-functors with additive functors on the
permutation-module category. The proof above supplies the precise
Hom-dual injectivity and relative embedding-conjugacy argument used here.
This source does not assert the orbit-prescription or normed-basis theorem.
The original web-readable text was inspected; no new local derivative
or page-image verification was produced.

Binary normalization and the integer-character test retain the classical
precedents compared in the [rank-one note](2026-11-01-152421-binary-circuit-homology-and-rank-one-transports.md),
§8. Boolean equations retain the elementary finite-function algebra
identified in the preceding note. No exact published counterpart of the
entire criterion was established and no novelty is asserted.

When all noninvertible maps have rank at most one, E_C=U_C and
Theorem 2.1's finite orbit prescriptions always exist as soon as the
earlier rationality conditions hold: the [extension-kernel theorem](2026-11-01-171136-extension-kernels-and-mackey-descent.md),
§2, supplies the unconstrained permutation basis. Thus the new theorem
contains that entire mixed-transport theorem. Its cyclic 2-group flag
description of the old kernels remains available, although general
intermediate ranks additionally require the orbit-prescription test.

When projective monodromy is trivial, the Boolean spanning proof already
constructs the prescribed basis whenever E_C spans. The finite orbit
and kernel-comparison test can then be replaced by J_C∩Ω_C=0.
That explicit ideal criterion, its simpler extension mechanism and its
27-dimensional obstruction remain useful independently of the general test.

The main unresolved boundary is (4.2): without canonically generated
target images there is no observed family of individual rows from which
to build Ω_C and E_C. Other characteristics lack the special binary
normalization and Plücker-support separation. General algebras have
composition through higher-dimensional corners beyond this incidence
extension setting. These are outstanding parts of the original goal.

## Canonical implications

- Strengthen Claim 108 to the generated-image criterion with arbitrary
  ranks and arbitrary projective monodromy. Retain the local relative
  orbit-prescription theorem as part of its evidence and exact scope.
- Retain Claim 109 for its independent Boolean ideal criterion under
  trivial projective monodromy, eliminating the general finite orbit search.
- The finite orbit condition is genuinely needed beyond both the earlier
  rational-kernel test and Boolean spanning, as witnessed in §5.
- Keep the full characterization goal active and unresolved.
