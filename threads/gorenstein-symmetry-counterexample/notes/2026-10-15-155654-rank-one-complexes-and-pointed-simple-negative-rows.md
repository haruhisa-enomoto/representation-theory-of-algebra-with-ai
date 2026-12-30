# Rank-one complexes and pointed simple negative rows

Date: 2026-10-15T15:56:54+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: outer-product dg square-zero coefficients and a pointed crossed
family over a three-vertex base, over every field.

## 1. Outer-product coefficients have symmetric dual perfection

Let B be a finite-dimensional algebra of finite global dimension. Let L
be a finite perfect left B-complex and N a finite perfect right B-complex.
Choose a shift s such that the actual finite complex

    X=(L⊗_k N)[s]

is nonpositive, and form T=B⋉X with X²=0 and differential preserving X.
Put

    P=RHom_(B-left)(L,B),  Q=N[s],  V=RHom_B(P,Q).

An exceptional object means one with total self-Hom equal to k in degree
zero. Both duals of T are perfect exactly in the following cases:

    V=0; or P and Q are shifts of the same exceptional object.       (1)

If X=0, the first alternative applies. No numerical regular-dimension
value is asserted. The criterion extends claim54 beyond ordinary
projective right factors to arbitrary perfect complex factors.

### 1.1 The actual right counit

Write S_B=-⊗_B^L DB for the Serre functor on Perf(B). The tensor functor
associated to X is

    F(Z)=RHom_B(P,Z)⊗_k Q.

Its actual right adjoint, including the Serre factor, is

    R(Z)=RHom_B(Q,Z)⊗_k S_B P.                                  (2)

The dg square-zero criterion of
[claim2](2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md)
identifies right perfection of DT with invertibility of F^a ε for some
a≥0, where ε:FR→Id is the counit. It suffices to test its cone on DB,
which generates Perf(B); exactness then gives the natural-transformation
condition on every perfect input.

If V=0, then F²=0. The corresponding coefficient satisfies X⊗_B^L X=0,
so both evaluation-cone orbits vanish. Both duals are perfect.

Suppose V≠0. For every a≥1,

    F^a(Z)=RHom_B(P,Z)⊗_k V^(a-1)⊗_k Q.

Tensoring with a nonzero finite complex over k is conservative. Thus
eventual invertibility of F^a ε implies invertibility of Fε. This also
holds when a=0, by applying F to an already invertible ε.

Put H=RHom_B(P,P). Serre duality gives RHom_B(P,S_B P)=DH. Applying
F to the actual counit gives a map of the form

    [V⊗_k DH⊗_k RHom_B(Q,Z) → RHom_B(P,Z)] ⊗_k Q.                (3)

The bracketed map is the one induced by evaluation and the Serre
pairing. Since Q≠0, invertibility of (3) implies a natural isomorphism
of the two bracketed functors. Representability gives

    P ≅ D(V⊗_k DH)⊗_k Q.                                      (4)

Let p,q,v be the total cohomology dimensions of H, RHom_B(Q,Q), and V.
They are positive integers. The finite k-complex in front of Q in (4)
has total cohomology dimension vp. Computing the self-Hom dimension
of (4), with the Künneth formula over k, yields

    p=(vp)²q,  hence 1=v²pq.                                   (5)

Consequently p=q=v=1. Both objects are exceptional, and (4) identifies
them up to a shift. Conversely, for shifts of a common exceptional
object, F is a shift of its right projection. Evaluation and the
adjunction identities make Fε invertible. This proves the right criterion.

### 1.2 The opposite condition is identical

Apply the same argument to T^op. Its two factors are N and L, viewed
over B^op. The vanishing test is again N⊗_B^L L=0, up to the harmless
shift s; this is the first condition of (1). The nonzero alternative says
that RHom_(B-right)(N,B) and L are shifts of a common exceptional object.
Perfect duality RHom(-,B) identifies this with the second condition of
(1). Thus left and right dual perfection agree.

For an ordinary coefficient X_0⊗eB with eBe=k, the criterion reduces
to eX_0=0 or X_0≅Be. This retains the previous ordinary claim54 exactly.

## 2. A simple left negative factor over the shorter-pairing base

Fix m≥1 and use traversal-order paths. Put

    S=k(0 --a_0,...,a_(m-1)-->1 --b-->2 --c-->0)/(ca_i),
    a=a_(m-1),  B=S/(ab),  L=the left simple at vertex 2.

The ideal (ab) has basis ab,abc. Let N be any finite right B-module
and choose n∈Ne_2. Define an S-bimodule M with vector-space decomposition

    M=kx⊕ky⊕N,
    x∈e_0Me_2,  y∈e_0Me_0,  N=e_2N.

Its right primitive actions are xc=y and ya_i=0. Its left primitive
actions are cx=n and cy=nc. The left radical kills N; the right action
on N is its given B-action. All remaining compatible radical actions on
x,y are zero. Define h(x)=ab, h(y)=abc, h(N)=0.

These actions satisfy the S-relations and the crossed identity
mh(m')=h(m)m'. In particular (ab) kills N on both sides, and
abn=0. Hence E=(M→S), in degrees -1,0 with M²=0, is an actual finite
dg algebra. Its cohomology is B in degree zero and L⊗N in degree -1.
The ordinary context A=[[S,S],[M,S]] has dimension

    dim A=9m+20+dim N.                                          (6)

Here gl.dim S=2, so claim88 transfers both dg dual tests to A.
The negative left factor is simple and generally nonprojective; this
family is outside the projective-column hypothesis of claim138.

## 3. The precise formality parameter

The dg algebra E is formal if and only if

    n∈(Ne_1)b.                                                 (7)

More generally, its minimal A-infinity model depends on the indicated
point through its class in Ne_2/(Ne_1)b, with the B-bimodule L⊗N retained.

To see this directly, choose the monomial section B→S, and contract
the two acyclic pairs x→ab and y→abc. Products of negative elements
are zero. Homotopy transfer has no operations of arity at least four:
each such tree would apply the contracting homotopy to a negative term
or multiply two negative terms. Both operations vanish.

Up to the common transfer-sign convention, the only nonzero ternary
values on radical basis elements are

    m_3(c,a,b)=n,  m_3(c,a,bc)=nc.                              (8)

All operations with a negative input, except the ordinary bimodule
actions, vanish. If n=ub with u∈Ne_1, a binary change of A-infinity
coordinates supported on (c,a), with value u and the appropriate sign,
removes both values in (8). It introduces no higher operations: products
of its values are zero, and neither it nor m_3 accepts a negative input.
The same change replaces n by n+ub in general.

Conversely, the Hochschild coboundary of any normalized degree-minus-one
binary change, evaluated on (c,a,b), belongs to (Ne_1)b. Indeed ca=ab=0
in B, and the left radical action on L⊗N is zero. Only its value on
(c,a), followed by right multiplication by b, can contribute. Thus a
nonzero class of n cannot be removed. A formality isomorphism may first
be normalized to have identity linear term by its induced cohomology
automorphism; its arity-three equation then gives this same necessary
condition. This proves (7).

## 4. The whole formal branch has an exact finite-side test

The left simple L has the minimal projective resolution

    0→Be_2 --c--> Be_0 --a--> Be_1 --b--> Be_2→L→0.             (9)

The maps are right multiplication by the displayed paths. The kernel
of multiplication by b is k a; the kernel of multiplication by a is
Be_2 c, and that last multiplication by c is injective. The other left
simples have projective dimensions one and two. Thus gl.dim B=3.
Applying Hom_B(-,L) to (9) gives

    Ext_B^*(L,L)=k in degrees 0 and 3, and zero otherwise.       (10)

In particular P=RHom_(B-left)(L,B) is not exceptional. Under (7),
Section 3 gives E≃B⋉(L⊗N)[1]. Section 1 therefore makes both duals
perfect exactly when N⊗_B^L L=0. By (9), this is the exactness of

    0→Ne_2 --c--> Ne_0 --a--> Ne_1 --b--> Ne_2→0.              (11)

Equivalently c is injective, b is surjective, and the two middle kernels
are the corresponding images. Every other formal input has two
nonperfect duals and hence two infinite ordinary regular dimensions.

For example N∈add(e_0B⊕e_1B) satisfies (11), and every point n lies
in (Ne_1)b. All these inputs have both ordinary regular dimensions
finite over every field. The two m=2 projective examples have completed
GF(5) resolutions of dimensions 6/6 in the accompanying
[computation](../../../results/gorenstein-symmetry-counterexample/simple-left-negative-rows.md).
Those exact numerical values are asserted only over GF(5).

## 5. A nonformal point has only two essential module types

Suppose [n]≠0 in Ne_2/(Ne_1)b. After an allowed binary coordinate change
from Section 3 and a right-module direct-sum decomposition, the point is
the top generator of one of

    N=S_2⊕N',  or N=e_2B⊕N',                                 (12)

where S_2 is the right simple at 2. The point has zero N' component.
This does not assert that E splits as a product, nor does it remove N'
from either dual-perfection test.

If nc lies in (Ne_1)bc, choose u∈Ne_1 with ubc=nc and replace n by
n-ub. It is still outside (Ne_1)b and is now killed by c. It generates
S_2. A functional on Ne_2 which takes n to 1 and kills (Ne_1)b,
zero at the other vertices, gives a retraction onto that simple.

Otherwise choose a functional ℓ_0 on Ne_0 that vanishes on (Ne_1)bc
and takes nc to 1. The module generated by n is e_2B, with basis n,nc.
Define a map N→e_2B by ℓ_0 at 0, zero at 1, and ℓ_2=ℓ_0 c at 2.
It respects b because ℓ_0 bc=0, respects c by construction, and
respects every a_i because their target in e_2B is zero. Its composite
with the inclusion generated by n is the identity. This proves (12).

The simple-core m=2,3 examples now have both regular dimensions infinite
in characteristic five, by the actual seven-step simple returns and
fourth-injective attachments in the accompanying computation. This does
not classify (12) for arbitrary N', fields, or numbers of arrows.
The trial mixed rows and the semisimple replacement have no finite
regular side in their bounded scratch prefixes; those prefixes do not
prove infinity.

## Canonical implications

Strengthen claim54 to arbitrary outer-product complex coefficients.
Add the formality, exact formal finite-side test, and pointed decomposition
as claim139. The finite nonprojective-left examples are explained by
derived tensor nilpotence; they do not provide asymmetric dual perfection.
Further work in this specified family must use a nonzero formality class
and keep the full additional module N' in (12), or change the left factor
or base. The GSC counterexample goal remains unresolved.
