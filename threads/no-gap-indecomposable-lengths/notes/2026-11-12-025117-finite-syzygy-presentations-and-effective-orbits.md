# Finite syzygy presentations and effective orbit dimensions

Date: 2026-11-12T02:51:17+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## Scope

Let A be a finite-dimensional basic algebra over an algebraically closed
field k, in any characteristic. Put J=rad A. Suppose I is a nonzero
two-sided ideal with IJ=0 and B=A/I representation-finite. In particular
these hypotheses hold for a simple two-sided socle ideal of a minimal
representation-infinite algebra. Modules are finite-dimensional left modules.

Every module has a minimal presentation by an embedding of a B-module
into the radical of a projective A-module. This gives a linear matrix
problem with an open injectivity condition and a fixed, signed length
formula. Below we retain the full source action, remove the ineffective
target action, and account for additional nilpotent stabilizers in an
orbit-dimension criterion for indecomposable cokernels.

The presentation is equivalent in scope to the original module problem.
The dimension criterion is sufficient only. Neither assertion supplies
universal no-gap or universal length-one replacement.

## 1. The embedding category

Let D have objects monomorphisms

    φ:L → JP,

where P is projective over A and L is a B-module. A morphism from φ
to φ':L'→JP' is a pair (a,b), with a:L→L' B-linear and b:P→P'
A-linear, satisfying bφ=φ'a. The cokernel functor

    D → mod A,    (L,P,φ) ↦ P/φ(L)

is full and essentially surjective, with a nilpotent kernel ideal.
It preserves and reflects indecomposability and isomorphism classes.

Indeed, take a projective cover P→M. Its kernel L lies in JP, hence
IL⊂IJP=0. This proves essential surjectivity. Conversely φ(L)⊂JP
makes P→coker φ a projective cover. Given a module map between two
cokernels, projectivity lifts it to b:P→P'; restriction to the kernels
determines a uniquely, proving fullness.

A morphism killed by the cokernel functor has the unique form

    a=hφ,    b=φ'h,    h:P→L'.                    (1)

Its target component has image in JP'. A product of r such morphisms
has target image in J^r P'. Thus the kernel ideal is nilpotent, with
exponent at most the nilpotence index of J. The source component of
a product vanishes when its target component vanishes, because φ' is
injective. Locality of endomorphism rings is unchanged by this kernel.
An isomorphism of cokernels lifts to an isomorphism of projective
covers and then of their kernels. This proves the remaining assertions.

Choose representatives L₁,…,L_s of ind B and P₁,…,P_r of the
indecomposable projective A-modules. For multiplicity vectors x,y put

    L(x)=⊕ᵢ Lᵢ^(xᵢ),    P(y)=⊕ⱼ Pⱼ^(yⱼ).

The embeddings form a possibly empty open subset X_(x,y) of

    Hom_B(L(x), JP(y)).

Injectivity is an ordinary maximal-rank open condition on the underlying
vector-space map. On this entire open set the cokernel length is

    λ(x,y)=Σⱼ l(Pⱼ)yⱼ − Σᵢ l(Lᵢ)xᵢ.             (2)

In particular no varying matrix rank remains in (2). All actions and
dimensions in what follows are those of the actual modules.

The finiteness of the possible indecomposable syzygy summands is
classical. Ringel, *On the representation dimension of artin algebras*,
[arXiv:1107.1861v1](https://arxiv.org/abs/1107.1861v1), Sections 5.3–5.6,
gives the broader torsionless-finiteness observation. Local source:
`references/items/arxiv/1107.1861v1/source/arxiv-source.tex`, lines
1135–1192. The argument above supplies directly the presentation and
the kernel statement needed here; it uses no covering theorem.

## 2. Remove target automorphisms invisible on the radical

For the dimension criterion omit simple projectives from the list Pⱼ.
They supply their own length-one indecomposables. An indecomposable
cokernel which is not a simple projective cannot have a simple
projective summand in its cover: the embedding has zero component
there, so that summand would survive in the cokernel.

Define

    R_y=im[End_A(P(y)) → End_B(JP(y))].

The kernel of this restriction is contained in rad End_A(P(y)). To
see this, every entry between copies of the same indecomposable Pⱼ
that annihilates JPⱼ is a nonunit, since JPⱼ≠0. Hence the kernel has zero image in
the semisimple quotient of the endomorphism algebra. It is therefore
nilpotent, and units in R_y lift to automorphisms of P(y).

We can consequently use the effective group

    G_(x,y)=Aut_B(L(x)) × R_y^×

acting by (a,b)·φ=bφa^(-1). Its orbits are the same as the orbits
using Aut_A(P(y)). Passing from the original diagram endomorphisms
to effective ones has nilpotent kernel: if b|_(JP)=0 and bφ=φa,
then a=0. Thus it does not alter the indecomposability test.

Write

    D_L(x)=dim End_B(L(x)),
    D_P(y)=dim R_y,
    H(x,y)=dim Hom_B(L(x), JP(y)).

These are homogeneous quadratic or bilinear functions of the displayed
multiplicities. For D_P, its coefficients are the dimensions of the
images of Hom_A(P_j,P_i) on their radicals. It is not legitimate to
replace D_P by dim End_B(JP(y)); the latter generally permits extra
transformations which do not lift.

## 3. Additional stabilizers supplied by the cokernel kernel

There is a second correction to a naive orbit estimate. For an embedding
φ, (1) gives a nilpotent ideal in its original diagram endomorphism
algebra, parameterized by Hom_A(P(y),L(x)). Its image in the effective
diagram algebra has dimension

    K(x,y)=dim Hom_A(P(y),L(x))
             −dim Hom_A(P(y)/JP(y),L(x)).         (3)

Indeed its image vanishes precisely when h|_(JP(y))=0: injectivity
of φ shows this from (φh)|_(JP(y))=0, and this condition also gives
hφ=0. Such h factor uniquely through P(y)/JP(y).

The units 1 plus this effective nilpotent ideal form a unipotent
subgroup U_φ of the stabilizer, of dimension K(x,y). Its dimension
does not depend on the chosen embedding. Formula (3) is nonnegative
and bilinear in x,y.

Set

    q(x,y)=D_L(x)+D_P(y)−H(x,y)−K(x,y).           (4)

The last term is necessary for the following bound. It accounts for
stabilizers coming from maps killed on the cokernel, after the first
ineffective-action correction has already been made.

## 4. A sufficient indecomposability criterion

Write v=(x,y), and define the polar expression

    B_q(v₁,v₂)=q(v₁+v₂)−q(v₁)−q(v₂).

Suppose X_v is nonempty. If

    B_q(v₁,v₂)<0                                 (5)

for every nontrivial integral splitting v=v₁+v₂ for which both
embedding spaces X_(v₁),X_(v₂) are nonempty and both projective
parts are nonzero, then a nonempty open subset of X_v has
indecomposable cokernel of length λ(v).

Here is the dimension argument. Put D(v)=D_L(x)+D_P(y). Fix a
splitting type and parameterize its decomposable diagrams by

    G_v × X_(v₁) × X_(v₂) → X_v,
    (g,φ₁,φ₂) ↦ g·(φ₁⊕φ₂).

Changing block bases contributes D(v₁)+D(v₂) dimensions to each
fiber. For a split embedding φ=φ₁⊕φ₂, its stabilizer also contains
U_φ. The intersection of U_φ with the block-diagonal group has
dimension K(v₁)+K(v₂): its source-target matrices are block diagonal
exactly when the effective off-diagonal components vanish. Thus each
fiber has dimension at least

    D(v₁)+D(v₂)+K(v)−K(v₁)−K(v₂).

For example this lower bound follows by taking the product of the
block-change action and U_φ; their intersection is exactly the
block-diagonal unipotent subgroup just described. Consequently the
image dimension is at most

    D(v)−D(v₁)−D(v₂)+H(v₁)+H(v₂)
      −K(v)+K(v₁)+K(v₂).

Since dim X_v=H(v), subtracting this bound from dim X_v gives
−B_q(v₁,v₂). Under (5) each image has smaller-dimensional closure.
There are finitely many splitting types. Their closures cannot cover
the irreducible open variety X_v.

Every decomposable cokernel belongs to one of these images: its
projective cover and kernel split accordingly. Conversely, a split
diagram has split cokernel. A nonzero diagram cannot have zero
projective part, and its cokernel is nonzero because the image lies
in the projective radical. This verifies the splitting conditions and
proves the criterion.

## 5. Two checks on the effective form and the length

For the Kronecker algebra x⇉y take L=S_y^a and P=P_x^b. Then

    D_L=a²,  D_P=b²,  H=2ab,  K=0,
    q=(a−b)²,    λ=3b−a.

Embeddings exist precisely for a≤2b. An embedding k^a→k^b⊕k^b
is a jointly injective Kronecker pair. The pairs (I,J_b), the two
overlapping coordinate inclusions, and the two overlapping coordinate
projections have respective dimensions a=b,b−1,b+1 and are
indecomposable. Their endomorphism rings are k[J_b], k and k,
respectively, by the usual overlap equations. They give cokernel
lengths 2b,2b+1,2b−1.
The effective model therefore retains every length. The strict
criterion (5), however, does not produce the isotropic family
a=b>1: splitting into proportional vectors gives polar value zero.

For A=k⟨α,β⟩/(α,β)² take L=S^a and P=A^b. Although
dim End_A(P)=3b², its action on JP=S^(2b) has image dimension b²:
radical endomorphisms act trivially on JP. Also

    dim Hom_A(P,L)=ab=dim Hom_A(P/JP,L),

so again K=0, q=(a−b)² and λ=3b−a. The effective embedding problem
is the same jointly injective Kronecker pair problem. Keeping the
ineffective 2b² target transformations would give a misleading
positive form even at the critical slope. These are symbolic checks,
not finite-field extrapolations or new assertions of no-gap scope.

## Canonical implications

The campaign has a finite syzygy presentation model in which the
original length is fixed on each open embedding space. The corrected
orbit bound (4)–(5) is available for constructions using full, ungraded
maps between the finite quotient types and projective radicals.

The remaining universal step is unchanged: representation infinity
does not by itself establish (5), and critical matrix families already
fall outside it. Replacing L through an exact sequence over B must
preserve the embedding and yield a local diagram endomorphism ring;
neither condition follows merely from length additivity. No universal
length-one replacement or finite-prefix completion is proved here.

No computation or data file was produced. The result is constructing-
agent evidence, not independently audited or owner-checked.
