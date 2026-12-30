# Common square-zero channels and coefficient obstructions

Date: 2026-10-24T13:30:42+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording)

Status: `proved/agent` for Sections 1–7. Section 8 separates the exact
first coefficient kernel from the unresolved general finite-pd question.
Constructing agent: `/root/geometric_orientation`, 2026-10-24. The common
coefficient-channel design and the dual-number and Kronecker tests were
proposed by `/root`; the maps and proofs below were developed here. No
independent audit, owner check, or new computation is claimed. This file is
separate from the frozen independent-channel result, now counterexample
Claim 96. All results below hold over every field under the stated splitness
hypotheses.

The construction really admits new radical maps on the action top. It is
therefore more general than the independent-channel construction. However,
representability of the coefficient dual-fiber functor forces an explicit
old-syzygy summand to persist. A finite-global-dimension regular coefficient
algebra also fails, by a tilting comparison with the representable case.
The latter statement is not asserted for arbitrary coefficient families.

## 1. Actual common-channel modules

Use right modules throughout. Let R be a finite-dimensional split basic
k-algebra and choose exact sequences

```
0 → K → V --f→ D → 0,
0 → I → U --π→ L → 0,
```

where U,V are projective, D and I are nonzero, and f is a projective cover.
Let T be a finite-dimensional k-algebra. Write D^vee=Hom_k(D,k), with its
left R-action. Form the R-bimodule and square-zero extension

```
M=(D^vee⊗_k I)⊗_k T,       B=R⋉M.
```

The coefficient T is only a vector-space factor of the R-bimodule; its
multiplication enters the following module actions. For a right T-module Z,
let E_Z=(U⊕V)⊗_k Z, with diagonal R-action and

```
((u,v)⊗z)(η⊗i⊗t)=η(f(v)) (i,0)⊗(zt).             (1)
```

The left R-balancing follows from f(vr)=f(v)r and
(rη)(d)=η(dr); right balancing follows from the action on I. Two factors
from M act by zero, since the first image lies in U⊗Z. Thus (1) is an
actual B-module action. The assignment Z↦E_Z is an exact additive functor
on right T-modules. The unit of T gives

```
E_Z M=I⊗Z,       ann_M E_Z=(U⊕K)⊗Z.                 (2)
```

Inflate P=R to B, with zero M-action. For an inflated R-module X,

```
Hom_B(P,E_Z)=Hom_R(P,U⊕K)⊗Z,
Hom_B(E_Z,P)=Hom_R(V⊕L,P)⊗DZ,
Hom_B(E_Z,X)=Hom_R(V⊕L,X)⊗DZ.                       (3)
```

Here DZ=Hom_k(Z,k); the displayed tensor formulas are natural vector-space
identifications. Their module actions are always given by precomposition
or postcomposition, as appropriate.

## 2. Intertwiners, including their multiplication

Write a map E_Z→E_Y in four R-linear blocks a,b,c,d with respect to
U⊕V. Commuting with the t=1 actions in (1) first gives

```
c(I⊗Z)=0,       im(c)⊂K⊗Y,
a(I⊗Z)⊂I⊗Y,   d(K⊗Z)⊂K⊗Y.
```

On the induced I- and D-blocks, commutation with every rank-one map
D→I says

```
a_I=id_I⊗g,       d_D=id_D⊗g
```

for one k-linear g:Z→Y. To see this, choose bases of the two nonzero
vector spaces D and I and apply the equation a_I(θ⊗1)=(θ⊗1)d_D to
each matrix unit θ; the diagonal coefficient maps must coincide and all
off-diagonal coefficients vanish. The remaining t-actions say precisely
g(zt)=g(z)t. Hence g belongs to Hom_T(Z,Y).

Subtracting the canonical map id_(U⊕V)⊗g leaves the four independent
blocks

```
Hom_R(L,U)⊗Hom_k(Z,Y),   Hom_R(V,K)⊗Hom_k(Z,Y),
Hom_R(V,U)⊗Hom_k(Z,Y),   Hom_R(L,K)⊗Hom_k(Z,Y).       (4)
```

This is a natural direct-sum decomposition of Hom spaces. In particular,
with b the sum of the four R-Hom dimensions in (4),

```
dim Hom_B(E_Z,E_Y)=dim Hom_T(Z,Y)+b(dim Z)(dim Y).    (5)
```

Let [P] denote maps factoring through inflated R-projectives. The first
three spaces in (4) factor through add(P). A lower-left block from the
fourth space does so exactly when its L→K component factors through an
R-projective. Consequently the quotient category has

```
Hom(E_Z,E_Y)/[P]
  = Hom_T(Z,Y) ⊕ underlineHom_R(L,K)⊗Hom_k(Z,Y).     (6)
```

The second summand is a square-zero ideal. The first acts by ordinary
composition on the coefficient maps. Formula (6) is an assertion about
composition, not only dimensions. In particular, a nonzero radical map
Z→Y may act nontrivially on D⊗Z, the M-action top of E_Z. The old
independent-channel invisibility argument therefore does not apply to
arbitrary common-channel approximations.

Take W=⊕_(i=1)^r W_i with pairwise nonisomorphic indecomposable right
T-modules having residue endomorphism field k. Modulo [P], End(E_Wi) is
a local ring with residue field k by (6). Thus E_Wi is one new split
indecomposable, with multiplicity one, plus old projective summands.
Distinct W_i give distinct new summands: an isomorphism in the quotient
would induce an isomorphism W_i≅W_j. Basicization therefore removes only
old projective summands and performs integral elementary shears on the
Hom matrix. No unknown decomposition multiplicity enters the determinant.

## 3. Exact Cartan Schur factor

Use source rows and target columns for all Hom matrices. Let H be the
Hom matrix of the indecomposable right R-projectives, and suppose det H≠0.
Let u,v be the multiplicity columns of U,V. Set

```
k_i=dim Hom_R(P_i,K),       ell_j=dim Hom_R(L,P_j),
q=dim Hom_R(L,K)−ell H^(-1) k,
C_W=(dim Hom_T(W_i,W_j))_ij,       w_i=dim W_i.
```

For G=P⊕E_W, the old-to-new block is (Hu+k)w^tr and the new-to-old
block is w(v^tr H+ell). The new block is C_W+bww^tr. Subtraction gives

```
Schur_H Hom_B(G,G)=C_W+qww^tr.                      (7)
```

Hence, for the basic endomorphism algebra Λ associated with G,

```
det C(Λ)=det C(R) det(C_W+qww^tr)
 =det C(R)[det C_W+q w^tr adj(C_W)w].               (8)
```

This remains valid when C_W is singular. If C_W is invertible the last
factor is det C_W(1+qκ), where κ=w^tr C_W^(-1)w. Transposing every
Hom matrix to the opposite projective-Cartan convention leaves these
determinants unchanged.

When W=T is the regular right module of a split basic T, with its
indecomposable projectives listed once, w^tr=1^tr C_W: the j-th column
sum is dim Hom_T(T,P_j)=dim P_j. It follows that

```
w^tr C_W^(-1)w=dim T,
det C(Λ)=det C(R) det C(T)(1+q dim T).              (9)
```

Indeed w^tr C_W^(-1)w=1^tr w=dim T. This uses column sums in the
stated Hom convention; a row-sum substitution would generally be wrong.

## 4. The coefficient dual-fiber functor

Put C=End_T(W), with endomorphisms acting on right functors by
precomposition, and

```
F=DW=Hom_k(W,k) ≅ Hom_T(W,D(_T T)).                 (10)
```

The isomorphism sends g:W→DT to the functional z↦g(z)(1); its inverse
sends a functional λ to the map g_λ(z)(t)=λ(zt). Thus (10) is canonical
as a right C-module. Below DT always means D(_T T), a right T-module.

For inflated X, quotienting maps E_W→X by maps through old projectives
gives exactly

```
Hom_B(E_W,X)/[P]
   ≅ underlineHom_R(L,X)⊗F.                        (11)
```

The square-zero ideal in (6) acts as zero on (11). This follows either
by the four-block formula or directly: choose representatives E_W→X
zero on V⊗W; lower-left blocks then vanish, and every other correction
to the coefficient block factors through an R-projective.

## 5. Representable dual fiber forces the old tail to persist

Assume DT∈add(W). Let H_G=Hom_B(G,-), a right End_B(G)-module functor.
For every inflated R-module X, put h_X=dim underlineHom_R(L,X).
There is a stable isomorphism of End_B(G)-modules

```
Ω H_G(X) ≅ H_G(Ω_R X) ⊕ H_G(K)^(h_X dim T),        (12)
```

where stable means after adding or removing projective summands.

Here is a direct construction and proof. Choose stable-Hom representatives
a_1,...,a_h:L→X. Let Q→X be an R-projective cover. Set λ:DT→k,
λ(φ)=φ(1). Define

```
q: Q⊕E_DT^h → X
```

by the cover on Q, by a_jπ⊗λ on the U⊗DT part of its j-th new
summand, and by zero on its V⊗DT part. Formula (10) and the choice of
the a_j show that every map E_W→X agrees modulo [P] with one factoring
through q. The remainder lifts through Q→X. The same is true for maps
from P, so q is a right add(G)-approximation. It need not be minimal.

Write Z=ker q. For any map E_W→Z, compose into Q⊕E_DT^h and extract
its induced coefficient intertwiners g_j:W→DT. Since the composite to
X is zero, (11) gives Σ_j a_j⊗(λg_j)=0. Linear independence of the
stable classes a_j and (10) imply g_j=0 for every j. The composite
therefore lands in the M-annihilator of the source by the block equations
of Section 2. Maps P→Z also land there. It follows that

```
H_G(Z)=H_G(ann_M Z).                                (13)
```

The annihilator is the direct sum of K⊗(DT)^h and the kernel of the
surjection Q⊕U⊗(DT)^h→X. This latter source is R-projective, so its
kernel is Ω_R X plus an R-projective summand. Applying H_G proves
(12) by the usual comparison with a minimal projective cover. Any old
projective summands inside E_DT are harmless in this argument.

For completeness, H_G(X) is projective only if X is R-projective. A
projective H_G(X) is isomorphic to H_G(S) for S∈add(G); the isomorphism
is induced by a map S→X, because its source lies in add(G). Its
restriction on Hom_B(P,-) identifies ann_M S with X. But S→X kills
SM, which is contained in ann_M S. Thus SM=0. Every new summand has
nonzero M-action, so S∈add(P), and S→X is an R-isomorphism.

If X has infinite R-projective dimension, all its syzygies are
nonprojective. Iterating (12) leaves H_G(Ω_R^n X) as a nonprojective
stable direct summand of Ω^n H_G(X), for every n. Therefore

```
gldim R=∞ and DT∈add(W)  ⇒  gldim End_B(G)=∞.       (14)
```

This is an obstruction for any singular R, not only when D itself has
infinite projective dimension. It also includes the dual-number choice
T=k[ε]/ε², W=k⊕T, since DT≅T.

## 6. A tilting closure for finite-global-dimension regular coefficients

Assume now that T has finite global dimension and take W=T. On the
same B, compare G_T=P⊕E_T and G_DT=P⊕E_DT. Put

```
Λ_T=End_B(G_T),       H=Hom_B(G_T,-),       Z=H(G_DT).
```

Then Z is a classical tilting right Λ_T-module and

```
End_(Λ_T)(Z) ≅ End_B(G_DT).                          (15)
```

To prove finite projective dimension, take a finite T-projective
resolution of DT. Applying E and then H preserves its exactness.
Indeed the old P component is exact over k, and the new component is
the natural direct sum

```
Hom_T(T,-) ⊕ B_0⊗Hom_k(T,-),
```

where B_0 is the fixed vector space of the four R-Hom blocks (4).
Every resulting term belongs to add H(E_T). Adding H(P) gives a finite
projective resolution of Z.

Applying Hom_(Λ_T)(-,Z) to this resolution is the same as applying
Hom_B(-,G_DT) to the corresponding E-resolution: its source terms
belong to add(G_T), so restricted Yoneda applies. On these terms the
Hom functor is a sum of Hom_T(-,DT), ordinary vector-space duals, and
fixed vector-space tensor factors. It is exact, since DT is injective
over T. Hence Ext_(Λ_T)^i(Z,Z)=0 for all i>0.

There is also a finite injective coresolution of T by objects in
add(DT), because gldim T is finite. Applying E and H preserves exactness
as above. Together with the identity on H(P), it gives a finite
coresolution of the regular module Λ_T by add(Z). These are the three
classical tilting conditions.

Finally, E_DT has an actual add(G_T)-presentation that remains exact
under H, obtained from its T-projective presentation. A module map
H(E_DT)→H(Y), for Y∈add(G_DT), lifts uniquely to a map from the
presentation's first source to Y, vanishes on the preceding image, and
therefore factors uniquely through E_DT. This proves full faithfulness
on add(G_DT) and (15).

The standard classical-tilting derived adjunction works over arbitrary
fields here. For an explicit local all-field argument, the template is
the final subsection of
`threads/cartan-determinant-proof/notes/2026-10-24-091819-projective-exchanges-preserve-positive-cartan-words.md`.
Its finite coresolution argument applies with the finite length above:
applying Hom(-,Z) to that coresolution gives finite left
End_(Λ_T)(Z)-projective dimension of Z, and the tensor/Hom adjunction
identifies bounded finite-module derived categories and their perfect
subcategories. In particular, finite global dimension is preserved.
No algebraic-closure assumption is required.

Combining (15) with (14) yields the exact closure

```
gldim R=∞, W=T, gldim T<∞  ⇒  gldim Λ_T=∞.         (16)
```

This proves that increasing the finite global dimension of a regular
coefficient algebra cannot repair the singular R in this operation.
It does not assert (16) merely from pd_C DW<∞ for an arbitrary W.

## 7. Two concrete determinant-negative inputs closed by these theorems

Use the all-field symmetric Brauer-type R from the independent-channel
note, with arrows x:1→1, a:1→2, b:2→1 and relations

```
x³=ab,       xa=bx=0.
```

Its Cartan matrix is [[4,1],[1,2]], determinant 7. Take D=S_1 and
L=mS_2, with their projective covers. Its computed source pairing is
q_R(L,ΩD)=−m/7; the same follows directly from the projective bases and
the inverse of this symmetric Cartan matrix, as in the frozen source
note.

For T=k[ε]/ε² and W=k⊕T, one has

```
C_W=[[1,1],[1,2]],       w=(1,2),       κ=2.
```

Taking m=4 gives determinant 7(1−8/7)=−1. This is an actual common-
channel construction. It has infinite global dimension by (14).

For T the two-arrow Kronecker algebra and W=T, dim T=4 and det C(T)=1.
Taking m=2 gives determinant 7(1−8/7)=−1 again. Here DT is not in
add(T), and DW has projective dimension one over C=End_T(T). The
first coefficient kernel is genuinely nonzero. Nevertheless (16) proves
infinite global dimension without a bounded resolution calculation.

## 8. Exact first coefficient kernel and the unresolved wider gate

The following identifies the first interaction even when DT∉add(W).
Let F_X=underlineHom_R(L,X)⊗F, for inflated X. Choose a projective
cover p:Hom_T(W,W_X)→F_X over C, with W_X∈add(W). Lift its finitely
many coefficient maps to actual maps E_WX→X using representatives of
stable Hom and formula (3). Adjoin Q→X, an R-projective cover, to form
a right add(G)-approximation

```
q:Q⊕E_WX→X,       Z=ker q.
```

The coefficient map of any G→Z lies in ker p. Conversely, an element
of ker p is represented by a T-intertwiner W→W_X. Lift it to E_W→E_WX
using id_(U⊕V)⊗g. Its composite to X is zero modulo [P], so it can
be cancelled by a map into Q: every old-projective factor lifts through
the R-projective cover Q→X. This supplies an actual map E_W→Z with
the prescribed coefficient. A coefficient is zero exactly when the map
lands in ann_M Z, by Section 2. Thus there is an exact sequence of
right End_B(G)-modules

```
0 → H_G(ann_M Z) → H_G(Z) → Ω_C F_X → 0,           (17)
```

where the final C-module is inflated through the quotient killing old
vertices and the square-zero lower-left ideal in (6). This is an actual
kernel description, not a numerical syzygy recurrence.

The R-module ann_M Z itself has an exact decomposition, up to an
R-projective summand,

```
ann_M Z ≅ Ω_R X ⊕ K^(dim W_X).                      (18)
```

Indeed the map on the K⊗W_X part is zero, and the other annihilator
part Q⊕U⊗W_X is projective and surjects onto X.

Formula (17) explains both the opportunity and the current gap. If F
is projective, its last term vanishes and the direct reset (12) follows.
If F is nonprojective, it records actual maps on the M-action top of
the kernel. If pd_C F is finite but positive, that number alone does
not make (17) split or make an iterated End_B(G)-syzygy coincide with
an iterated C-syzygy. Subsequent approximations involve extensions in
(17), and no such comparison has been established for arbitrary W.
Therefore the general assertion that every finite-pd coefficient functor
only delays the reset is **open here**. The regular finite-global-
dimension coefficient case is closed by the separate tilting proof of
Section 6, not by assuming this iteration.

An infinite-pd coefficient functor is a concrete way to escape both
proved closures, but is not claimed necessary for every arbitrary W.
The loopless radical-square-zero coefficient with two arrows 0→1 and
one arrow 1→0, W=T, is being analyzed separately by the graded agent.
The shared action (1), the first kernel (17), and the Schur factor (8)
are the exact data passed to that construction. No finite-global-
dimension verdict for it is asserted in this note.

## Canonical implications

Claim 98 records the actual common-channel construction, its determinant formula and its first coefficient-kernel extension. Representable dual fibers and finite-global-dimension regular coefficient families cannot repair a singular R. The subsequent [regular-coefficient transfer theorem](2026-10-24-133042-regular-coefficients-preserve-projective-dimensions.md) closes singular regular coefficients as well (Claim 99). Arbitrary partial families remain open; the extension in (17) must be analyzed without assuming it splits.
