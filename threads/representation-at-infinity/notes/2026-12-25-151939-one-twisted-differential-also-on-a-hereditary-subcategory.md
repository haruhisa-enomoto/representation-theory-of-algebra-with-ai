# One twisted differential, also on a hereditary subcategory

Date: 2026-12-25T15:19:39+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The shortest way to use the moving representations is to
ask for **one extra map**. Let C be a finite-dimensional
algebra over k and σ an exact k-linear symmetry of its
category of finite left modules. A representation of the
new algebra is

    Y in C-mod,      d : σY → Y,       d σ(d)=0.                          (1)

In particular for σ the identity we have the ordinary
differential modules, or modules over C tensored with the
dual numbers. Let MZ mean Z with zero differential.
For C hereditary the complete rule for all resolutions is

    H(Y,d) = ker(σ⁻¹d) / im d,
    Ωⁿ(Y,d) ≃ Ω M(σ^{n−1} H(Y,d))        stably for every n≥1.            (2)

Here stably means up to projective summands. After the
first syzygy each new syzygy performs the symmetry.
Both Hom and Ext¹ occur in the same degree, at adjacent
times. One can read off **exactly** when the algebra
violates generalized ARC. Every such violation with C=kQ
supplies the input for an ordinary ARC counterexample
over a further algebra. The only calculation needed in
the reverse direction on the resolution is the **same
two-term Hom and Ext¹ test** on the original C-modules.

Suppose instead C-mod sits inside a hereditary module
category H-mod by a k-linear exact fully faithful functor
with extension-closed image. Use the Bongartz completion
in §4. It exhibits C as a corner eAe of a tilted algebra.
One can now take **any A-module Y** and require (1) just
on eY. This applies also to Kronecker inside a tree, with
a symmetry which need not extend to H. In (2) use the
homology at e, and n≥3.

For the untwisted path algebra compare Ringel–Zhang,
[Representations of quivers over the algebra of dual
numbers](https://arxiv.org/abs/1112.1924v2),
arxiv-source.tex lines 107–115, 192–197, on homology
and the stable indecomposables. The [twisted square-zero
extension](../../auslander-reiten-counterexample/notes/2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md#3-a-twisted-square-zero-extension)
was used earlier for one moving module. Here we include
the construction at a corner, a calculation of all the
high syzygies, and the exactness needed to use the
single inclusion.

## 1. Putting the differential at a corner

Let e be an idempotent of A, C=eAe, and suppose Ae is
projective as a right C-module. The case e=1 gives (1).
Use the exact functors

    rY=eY,             jZ=Ae⊗_C Z,           F=jσr.

Here j is left adjoint to r, rj=1 and j preserves
projectives. Define

    R=A⋉F(A),              B=eRe=C⋉σ(C).

The bimodule structure uses right multiplication in
the argument, and the ideal has square zero. By free
presentations F(Y)=F(A)⊗_A Y. Thus an R-module on Y
is an A-map F(Y)→Y with zero composite from F²(Y).
By adjunction this says exactly

    d : σ(eY) → eY,            d σ(d)=0.

Morphisms are the A-maps commuting with d at e. This
also proves the assertion on B. The module MZ has
underlying module jZ and zero differential. Write M₀Z
for the same construction over B with e=1.

Write JY=R⊗_A Y. As F is exact, so is J. It preserves
projectives. Underlying JY is Y⊕F(Y), with structure
map the identity from F(Y) onto the second summand
and zero on F²(Y). At e this reads

    eY ⊕ σ(eY),       (u,v) ↦ (0,u) on σ(eY) ⊕ σ²(eY).

We call such a differential contractible. Its homology
is zero. The induction L from B to R, given by Re⊗_B−,
is just applying j to the underlying module with the
given differential at e. Indeed this operation is left
adjoint to restriction to e by adjunction on the
underlying modules. Thus L is exact and preserves
projectives, eL=1, and M=L M₀. In particular

    Extⁱ_R(LU,W)=Extⁱ_B(U,eW).

## 2. Both tests from one projective resolution

Take a C-projective resolution P of Z. An R-projective
resolution of MZ has terms

    ⨁_{m+i=n} J j σ^m P_i                             in degree n≥0.

The differential in i is that of P with sign (−1)^m.
The differential from m to m−1 is the map from the
first summand of an induction to the second summand of
the next, by the identity on j σ^m P_i. All other
components are zero. These are R-maps by the formula
for J. The differential squares to zero. At each i
the successive identities leave only j P_i in position
m=0, giving exactness with the indicated augmentation.
Equivalently the underlying A-complex splits into jP
and contractible pairs of complexes.

Mapping to MW kills the differential in m. Thus in
any global dimension

    Extⁿ_R(MZ,MW) = ⨁_{m+i=n} Extⁱ_C(σ^m Z,W).                          (3)

Mapping to JY leaves just the contribution from the
second summand of JY at m=0. More precisely the
subcomplex there computes RHom_C(Z,σ eY). In the
quotient, the contributions from the first summand
at m map isomorphically to those from the second at
m+1, by applying σ. Hence for all i

    Extⁱ_R(MZ,JY) = Extⁱ_C(Z,σ eY).                                   (4)

Every map between inductions taking the first summand
into the second and killing the second therefore acts
by zero in (4). A map induced from A acts by the
indicated functor. In particular the regular Ext is
zero above pd_C Z by taking Y=A.

### The reverse test for hereditary C

Apply Extⁱ_R(MZ,−) to the displayed resolution of MW,
without an augmentation. By (4) the differentials
changing m disappear. At time m only this row remains,
where P now resolves W in length at most one,

    Extⁱ_C(Z,σ^{m+1}P₁) → Extⁱ_C(Z,σ^{m+1}P₀).                         (5)

Both maps, at i=0 and i=1, are isomorphisms for every
m≥0 **if and only if**

    Hom_C(Z,σ^{m+1} W)=Ext¹_C(Z,σ^{m+1} W)=0             (m≥0).

This is precisely the long exact sequence for P.
It proves exactness of all the required rows.
Equivalently all the groups Tor_l^R(Extⁱ_R(MZ,R),MW)
vanish, since (4) on projectives is tensor with the
value at the regular module by sums and summands.

For clarity, if Z has arbitrary finite projective
dimension there is still the combined test

    RHom_R(MZ,R) ⊗ᴸ_R MW ≃ ⨁_{m≥0} RHom_C(Z,σ^{m+1} W)[m].             (6)

Here [m] moves degree i to degree i−m. Indeed in (4)
for Y=A the surviving subcomplex is a right R-module
complex by right multiplication. The ideal kills it.
Tensoring with the above resolution for MW therefore
leaves the terms in m separate. Termwise evaluation
on the finite projective resolution of Z identifies
each resulting complex with the one on the right.
This argument does not assert separate row exactness
for general C.

## 3. Every high syzygy in the hereditary case

First work over B with C hereditary. Take U=(Y,d) and
a projective surjection onto it, with kernel K, giving
0→K→P→U→0. Then K has projective
underlying module, being a submodule of a C-projective.
The usual connecting isomorphism on the complexes

    ⋯ → σY → Y → σ⁻¹Y → ⋯

gives H(K)≃σH(U) since H(P)=0. For any K with projective
underlying module, put D=im d_K and Z=ker(σ⁻¹d_K).
These are both projective by heredity. Split the
surjection of the underlying module onto σ⁻¹D.
Thus K consists of Z⊕σ⁻¹D with differential given
by the inclusion D→Z. It just encodes the projective
presentation

    0 → D → Z → H(K) → 0.

Two such presentations of the same module differ by
contractible summands by splitting off the projective
cover. These summands correspond exactly to induced
projectives over B. Taking also a syzygy of M₀H(U)
gives the same presentation up to these summands.
Iterating proves (2) for B.

In particular finite pd over B is equivalent to H=0.
The regular injective dimensions of B are at most one.
For example, for any module with differential there
is an adjunction

    Hom_B((Y,d),B) ≃ Hom_C(Y,σC).

Given the second component of a map into the induction
of C, its first component is forced by commuting with
the differential. In fact for a map b:Y→σC the first
component is σ⁻¹(b d), and the remaining equation is
zero by d σ(d)=0. The same works with any induced
target. Restriction is exact and preserves projectives,
so the assertion follows for Ext. For the right side
use the opposite algebra. The opposite of the invertible
bimodule σ(C) again induces an equivalence, since its
inverse is obtained from the inverse bimodule.

### The rule at a corner

Let gl.dim A≤g with g≥1, and C hereditary. For an
R-module U on Y multiply out the free induction,

    0 → K → JY → U → 0.

In A-mod the kernel is F(Y), included by v↦(−f(v),v)
for f:F(Y)→Y the structure map of U. At e the new
differential is −σd. Thus K=L(σ eY,−σd). Now JY has
projective dimension at most g. For n≥g+1 we obtain
stably

    Ωⁿ U ≃ Ω^{n−1} K ≃ Ω M(σ^{n−1} H(eU)).                             (7)

For the first equality take the g-th syzygies in the
short exact sequence by the horseshoe lemma, so the
middle term is projective. The second follows from
(2) over B and exact projective-preserving induction L.
In particular U has finite pd if H(eU)=0. The converse
follows as well, since restriction to e takes the
regular module to the B-induction of eA, of pd≤1.
The case e=1 had the sharper range in (2).

For use with regular tests, eR is an induced B-module,
so the adjunction just proved over B gives Ext^{>1}_R(K,R)=0.
The short exact sequence gives id_R R≤max(g,2).
Also apply it to U the k-dual of the right regular
module of R. Then eU is B-injective since Re is
projective as a right B-module. Applying σ and negating
the differential gives an equivalence on B-mod, hence
still an injective, of projective dimension ≤1 over B.
This follows from the right regular bound on B by
duality. Thus K now has pd≤1 over R. The same sequence
gives pd U≤max(g,2), proving the other regular injective
bound.

### ARC and generalized ARC

For Z,W over C the natural shift from Extⁱ_R(MZ,MW) to
Extⁱ_R(Ω MZ,Ω MW) is an isomorphism for i>0. Indeed
shift first at the source of the latter group and
then use the projective sequence ending in MW. At i=1
the potential kernel comes from Ext¹_R(MZ,JjP₀) for
P₀ covering W. This maps to zero by (4), since the
augmentation kills the second summand. Higher degrees
are immediate from (4). The subsequent syzygies have
zero positive regular Ext. Consequently the whole
positive self-Ext list of Ω MZ is

    Hom_C(σⁱ Z,Z) ⊕ Ext¹_C(σ^{i−1} Z,Z)                   (i≥1).         (8)

It cannot be empty for Z≠0. If Ext¹_C(Z,Z)=0 the
Euler pairing of Z with itself is positive. The same
holds from σⁱZ to Z for multiples of the permutation
order of σ on the simples, forcing nonzero maps.

If U had both positive Ext lists zero, the same
would hold on its syzygies by dimension shifting in
both arguments. By (7) and (8), H(eU)=0, so U has
finite pd and must be projective by the last term
of a minimal resolution. Thus R satisfies ARC.
For eventual vanishing the same shifting applies
after any fixed number of steps, since regular Ext
is bounded. We obtain

    R violates generalized ARC
      ⇔  ∃ Z≠0 with σⁿZ ⟂ Z for all sufficiently large n,               (9)

where ⟂ means zero Hom and Ext¹ in the given direction.
Indeed if Z exists, MZ itself works by (3),(4) and
its nonzero homology.

## 4. How to expose a corner in any hereditary ambient category

Suppose j₀:C-mod→H-mod is as in the introduction.
Set P=j₀(C). Thus Ext¹_H(P,P)=0. Take the classical
Bongartz completion by a universal extension

    0 → H → T₀ → P^m → 0,                  T=P⊕T₀,

taking any basis of Ext¹_H(P,H) for its components.
For background on this completion see [Enomoto,
arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2),
arxiv-source.tex lines 572–592. We give the elementary
proof of all the properties used here.

Applying Hom_H(P,−) gives Ext¹(P,T₀)=0 since the
connecting map hits the chosen basis. Applying
Hom_H(−,T) now gives Ext¹(T,T)=0. Let

    A=End_H(T)ᵒᵖ,            e the projection onto P.

Then eAe=C by full faithfulness. Since j₀ Z is a
quotient of a sum of copies of P and H is hereditary,
Ext¹(T,j₀Z)=0. Thus Hom_H(T,j₀−) is exact. On C it
is Ae. Free presentations show

    Hom_H(T,j₀Z) ≃ Ae⊗_C Z.

In particular Ae is right projective over C. Any line
of Z at an idempotent of C survives at that same
idempotent in the corner.

For completeness gl.dim A≤2. Present any A-module
using two projectives Hom_H(T,T_i), with T_i in add T.
By full faithfulness on add T the presentation map
comes from T₁→T₂. For its kernel K in H-mod the
kernel over A is Hom_H(T,K). Let K′ be the sum of
all images from T to K. Take an epimorphism T^l→K′
using a basis of Hom_H(T,K). Its kernel W satisfies
Ext¹(T,W)=0 by the chosen surjectivity. But K′ is a
submodule of T₁, so Ext¹(K′,W)=0 by heredity. Thus
K′ lies in add T, and Hom_H(T,K)=Hom_H(T,K′) is
projective. This proves the bound and so (7) applies
for n≥3.

In particular use the [extending-leaf embedding](2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md#the-input-from-a-tree)
of Kronecker in any non-Dynkin tree. A change of two
arrows now supplies the entire differential, with no
action required on the ambient category.

## 5. The transfer to an ordinary ARC counterexample

For C=kQ, whenever (9) holds take the scalar brick X
over k given by [the wide subcategory and the finite
test](2026-12-25-150237-recovering-the-moving-bricks-from-a-hereditary-category.md#3-split-hereditary-algebras-and-descent-to-the-original-field).
It has one first self-extension, and distinct translates
are perpendicular in both directions. Thus M=MX has

    End_R(M)=k,       Ext¹_R(M,M)=k,        Ext^{>1}_R(M,M⊕R)=0,

by (3)–(4). Its rows over its projective resolution are
exact by (5). When X has a line, [delete a corner and
take one inclusion](../../auslander-reiten-counterexample/notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#4-the-inclusion-from-three-copies-of-m)
with h=1. The syzygy indices there are 6 and 8. This
last operation produces a violation of ARC over a new
ordinary algebra. Without a line use [the determinant
construction](../../auslander-reiten-counterexample/notes/2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md),
since (6) vanishes as well.

More generally for any finite-dimensional C and e=1,
a finite-pd scalar brick with one first self-extension,
no higher ones and infinite orbit under a symmetry
works after [taking a power](../../auslander-reiten-counterexample/notes/2026-12-25-141935-one-infinite-orbit-of-a-brick-suffices-in-every-characteristic.md).
Equations (3),(4),(6) give the hypotheses for [the
comparison using the cone of evaluation](../../auslander-reiten-counterexample/notes/2026-12-25-131557-the-last-comparison-from-one-marked-sphere-over-any-field.md)
with the same option of taking the determinant.
Over an algebraic extension of a finite field the
data of a module and a twisting automorphism descend
to some common finite field. The orbit is then finite,
also for a general symmetry since some power is a twist
by an automorphism.

All repository results used for these applications
have status proved/agent.
