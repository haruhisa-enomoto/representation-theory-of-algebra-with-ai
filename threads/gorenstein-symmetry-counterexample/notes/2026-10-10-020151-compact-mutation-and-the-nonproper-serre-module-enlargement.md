# A compact mutation adjunction and the obstruction to a full Serre-module enlargement

Date: 2026-10-10T02:01:51+09:00
Agent: /root/adjoint_construction; record assembled by /root
Status: proved/agent; construction, not an independent audit and not owner-checked.
No QPA computation, canonical edit, or GSC counterexample is claimed.

The input is the explicit coefficient constructed by
/root/cotilting_construction in
[the finite coefficient note](2026-10-10-015012-finite-forward-seeds-and-the-nonadmissible-coefficient.md), sections4–5.
This note develops two new consequences of that coefficient. First, it gives
an actual compact adjunction with a nonzero surviving68-dimensional local
coefficient. Both intrinsic adjunction tests hold, so this elementary return
is symmetric. Second, it proves that adjoining the next restricted Serre
module by its full derived module Hom spaces destroys properness. An actual
compact enlargement inside the ambient finite-dimensional derived category
must therefore supply different reverse Hom data.

## 1. Coefficient and conventions

Work over a field k and put s=67. The proofs below work for any s>1.
Let H be the formal two-object dg category with objects a,b and

    Hom(a,a)=Hom(b,b)=k,
    Hom(a,b)=k[-2],      Hom(b,a)=k[-2]^s.

All products of radical morphisms vanish. The radical is in cohomological
degree2. We use right dg modules and the shift convention
H^i(M[t])=H^(i+t)(M). Write P_a=Hom_H(-,a), P_b=Hom_H(-,b), and let
S_a,S_b be the augmentation simples. We identify a,b with their
representable modules when discussing Perf(H).

The augmentation sequences are

    0 → S_b[-2]^s → P_a → S_a → 0,
    0 → S_a[-2]   → P_b → S_b → 0.                 (1)

The co-representable dual modules are

    I_a=D Hom_H(a,-)=P_b[2],
    I_b=D Hom_H(b,-).

Put c=s²−1. The actual evaluation map gives the exact sequence

    0 → S_b^c → P_a[2]^s → I_b → 0.                (2)

At a its last map is the identity k^s→k^s in degree−2. At b it is
the pairing k^s⊗D(k^s)→k in degree0. These are the maps supplied
by the input construction; no generic replacement of the pairing is made.

In the motivating ambient category D=Db(A25-mod), a=N_F, b=F,
and I_b is the restricted coefficient of S_D F. Restriction here means
RHom_D(a⊕b,-). It is fully faithful on thick(a,b)=Perf(H).

## 2. An actual compact adjunction

For X∈Perf(H), define right and left mutation at the exceptional object a:

    R(X) → X → a⊗D RHom(X,a) → R(X)[1],
    a⊗RHom(a,X) → X → L(X) → a⊗RHom(a,X)[1].       (3)

The maps are the coevaluation and evaluation maps. Properness of H
makes the coefficient complexes finite, so R and L both take compact
objects to compact objects.

Here is the actual adjunction, without requiring a Serre functor on
Perf(H). Let j:Perf(k)→Perf(H) send k to a. Its adjoints are

    l(X)=D RHom(X,a),       r(X)=RHom(a,X),
    l ⊣ j ⊣ r.

Thus jl is left adjoint to jr. Taking the right adjoint of the first
functor triangle in(3) gives the second triangle, with its displayed
evaluation map. Therefore

    R ⊣ L.                                                 (4)

Both functors kill a. Applying R to the second triangle and L to the
first gives natural isomorphisms

    R L ≅ R,       L R ≅ L.                                (5)

They also satisfy R²≅R and L²≅L. The first is a consequence of
RHom(RX,a)=0; the second follows from RHom(a,LX)=0.

The maps in(5) identify the actual counit and unit of(4), not merely
their source and target objects. If v_X:X→LX is the evaluation-cone
map, then R(v_X):RX→RLX is invertible, and under this isomorphism
the counit RLX→X is the coevaluation-fiber map RX→X in(3).
This follows directly by taking mates of the evaluation map in(3).
Dually, under the isomorphism LRX→LX, the unit X→LRX is v_X.
Consequently

    R ε is an isomorphism,       L η is an isomorphism,      (6)

where ε:RL→Id and η:Id→LR are the actual adjunction maps.
Both intrinsic tests hold after one application. Every finite R- or
L-lifetime is at most one. These statements do not assert finite
regular injective dimensions for an unspecified ordinary realization.

There is also an explicit tensor-kernel formulation. For perfect right
modules, D RHom(X,P_a)≅X⊗_H^L D P_a. Hence R is represented by

    K_R=cone(H → D P_a⊗_k P_a)[−1],                         (7)

with the bimodule coevaluation map. L is represented by

    K_L=cone(P_a^∨⊗_k P_a → H),
    P_a^∨=RHom_H(P_a,H),                                   (8)

with evaluation. K_R is perfect as a right H-module, and its right
dual RHom_H(K_R,H) is K_L, again perfect as a right H-module.
Thus the tensor functor has a compact-preserving right adjoint.
This is a one-sided perfection statement with a compact dual. We do
not claim K_R is perfect over H^op⊗H: even the diagonal H is not
perfect over that enveloping dg algebra.

## 3. The surviving68-dimensional coefficient

Put E=R(b). Its actual triangle is

    E → b → a[2]^s → E[1].                                (9)

Applying RHom(-,a) shows RHom(E,a)=0, since the coevaluation induces
the identity on RHom(b,a)=k[-2]^s. Applying RHom(E,-) to(9) therefore
gives RHom(E,E)≅RHom(E,b). Finally, applying RHom(-,b) to(9) gives

    k[-4]^s → k → RHom(E,b) → k[-3]^s.

The first map vanishes by degree. Thus

    End*(E)=k⊕k[-3]^s.                                    (10)

Its radical-square-zero multiplication is forced by degree. A strictly
unital higher product of n≥3 radical inputs would have degree
3n+2−n=2n+2, absent from(10). Therefore its minimal dg model is the
formal68-dimensional local algebra

    Λ=k⊕k[-3]^67,          (rad Λ)²=0.                     (11)

In particular E≠0 and R(E)=E. Since a,b generate Perf(H), the image
of the idempotent R is exactly thick(E)=Perf(Λ). This is a concrete
nonzero compact return, with actual adjoint and counit, obtained from
the nonsmooth coefficient. Its surviving objects are fixed; it does
not provide growing finite lifetimes or an asymmetric adjunction test.

## 4. The reverse Hom spaces of the next Serre module

We now compute enough of RHom_H(I_b,P_a) to prove it unbounded below.
This is stronger than merely knowing I_b is nonperfect.

The bar complex for the augmentation has zero differential, since
all radical products vanish. The Yoneda algebra of S_b is

    A=RHom_H(S_b,S_b) ≃ T_k(V),
    dim V=s,          V concentrated in degree−2.           (12)

The multiplication in(12) is concatenation of alternating length-two
paths. A bar arrow has degree1; after dualizing, a length-two loop has
degree−2. This gives dim H^(−2n)(A)=s^n and no other degrees.
No completion issue occurs in a fixed degree: only one path length
contributes to that degree.

Since I_a=P_b[2], dg co-Yoneda duality gives

    RHom_H(S_b,P_b)=D(S_b(a))[−2]=0.                        (13)

The second triangle of(1) now gives

    RHom_H(S_b,S_a)≅A[1].                                 (14)

Apply RHom_H(S_b,-) to the first triangle of(1), and put
Y=RHom_H(S_b,P_a). Its resulting triangle is

    A[-2]^s → Y → A[1] --δ→ A[-1]^s.                       (15)

Choose the s free loop generators x_1,...,x_s of A. Under the bar
identification, δ is the column of multiplication by these generators.
Indeed the connecting class of the first triangle of(1), composed
with the unique class giving(14), is exactly the s distinct
length-two loops. Depending on the choice of path-composition
convention these are all left multiplications or all right
multiplications. In either convention every component is injective
on the free path algebra. In particular δ is injective on cohomology.

Reading the cokernel of δ in(15) gives the full graded vector space

    H²(Y)=k^s,
    H^(−2n)(Y)=k^(c s^n),        n≥0,
    H^i(Y)=0 otherwise.                                    (16)

For example at degree−2n the relevant source has dimension s^n and
target has dimension s^(n+2), whose difference is c s^n. The
additional top cokernel is the s-dimensional term in degree2.

Now apply RHom_H(-,P_a) to(2). If Z=RHom_H(I_b,P_a), the triangle is

    Z → k[-2]^s → Y^c → Z[1].                              (17)

In every degree used below the middle term vanishes, so(16) gives

    H^(1−2n)(Z)=k^(c² s^n),        n≥0.                    (18)

Only the negative part n≥1 is needed for the conclusion. No claim
about the remaining positive-degree part of Z is needed. In particular
RHom_H(I_b,P_a) is unbounded below and has infinite total dimension.

## 5. What this obstructs, and what the next stage must retain

The full dg subcategory of D_fd(H) on P_a,P_b,I_b is not proper, by(18).
The same holds for the thick category they generate. Therefore one
cannot construct a finite proper coefficient for the next Serre
closure simply by taking the full derived endomorphism algebra

    RHom_H(P_a⊕P_b⊕I_b, P_a⊕P_b⊕I_b).                      (19)

This conclusion does not exclude the actual compact ambient object
S_DF. It pinpoints a failure of the restriction model after enlargement.
The coefficient functor sends S_DF to I_b, but the map

    RHom_D(S_DF,a) → RHom_H(I_b,P_a)

cannot be a quasi-isomorphism: its source has bounded finite total
cohomology and its target has the infinite negative groups in(18).
Restriction is consequently not fully faithful on
thick(a,b,S_DF), even though it is fully faithful on thick(a,b).

Thus H and the restricted module I_b determine the old-to-new Hom
spaces but do not determine a usable full compact extension. A finite
ambient extension must retain additional reverse morphisms and their
composition/higher-product data. These data make the ambient Hom spaces
different from the full derived H-module Hom spaces in(19).

For comparison, an upper triangular dg gluing can formally adjoin an
exceptional object c_0 with Hom(old,c_0)=I_b and Hom(c_0,old)=0.
This is proper and makes c_0 compact. But restriction along the old
subcategory sends it to the nonperfect I_b, so that restriction does
not preserve compact objects. It also fails to retain the already
known Serre identity S_Da=b[2]: that identity and the desired old-to-new
Hom spaces would require

    Hom(c_0,b[2])=D Hom(a,c_0)=k[-2]^s,

whereas the triangular gluing sets this space to zero. A one-sided
compactification therefore cannot stand in for a Serre-compatible
enlargement with the required adjunctions.

The established boundary is precise. Finite cones inside Perf(H) do
not make I_b compact, and adjoining it by full derived module Hom
spaces destroys properness. We have not proved that every finite
ambient extension remains non-Serre-stable, nor that a further finite
Serre-stable nonadmissible category is impossible. The positive input
for a later enlargement is the actual compact adjunction(4)–(8) and
its surviving coefficient(11); the missing input for the Serre route
is a finite proper extension with the correct reverse Hom and
composition data and with compact-preserving adjoints.

## Canonical implications

Claim40 records the general unbounded reverse-Hom obstruction. The
70-dimensional coefficient also has the explicit compact mutation return
with surviving68-dimensional coefficient, but its two intrinsic tests
are symmetric. A finite ambient Serre closure remains open and must
retain reverse maps not captured by full derived coefficient modules.
