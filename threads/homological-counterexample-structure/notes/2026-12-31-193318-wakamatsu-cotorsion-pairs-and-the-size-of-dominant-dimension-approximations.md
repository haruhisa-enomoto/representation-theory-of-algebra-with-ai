# Wakamatsu cotorsion pairs and the size of dominant-dimension approximations

Date: 2026-12-31T19:33:18+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/literature for the specified source statements, proved/agent for the application, size bounds and finite-generation argument. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k with domdim A=∞.
Use left modules. Write D and C for the finite modules of infinite
dominant and codominant dimension respectively. Thus D requires
projective terms throughout a minimal injective resolution, C requires
injective terms throughout a minimal projective resolution. Write D_all
and C_all for the corresponding classes of arbitrary modules. Use
perpendiculars for vanishing of Ext in all positive degrees. Let W be
the basic sum of the projective-injectives.

## The finite and unrestricted pairs

Write P_f and I_f for the **finite** modules of finite projective and
finite injective dimension. There are two hereditary cotorsion pairs
in finite modules

    (P_f,C),     (D,I_f),

with common kernel add(W). When A is not self-injective neither is
complete. In fact neither left class is contravariantly finite and
neither right class is covariantly finite. In all modules the pairs

    (^perp C_all,C_all),     (D_all,D_all^perp)

are complete with kernel Add(W). The finite parts of the four classes
are precisely the four classes in the finite pairs.

For the source, see [Mantese–Reiten 2004](https://doi.org/10.1016/j.jalgebra.2004.03.023),
local PDF,
Proposition 3.1, p. 541 and Theorem 3.8, pp. 543–544. They take finite
Wakamatsu tilting modules over Artin algebras. For W as here this
hypothesis follows from the regular injective resolution, with exactness
after applying Hom(−,W) automatic. Their X_W uses proper W-resolutions
and Y_W uses proper W-coresolutions. Thus X_W=C and Y_W=D with their
notation. The perpendicular conditions on W and properness are automatic
as W is both projective and injective. The same description works in all
modules, since Prod(W)=Add(W) (Remark 3.5) and minimal resolutions split
off termwise. Over an Artin algebra every projective or injective is a
sum of finitely generated ones. Theorem 3.8 also supplies minimal right
D_all-approximations.

For Y of finite id and X∈D_all, dimension shift along the projective
coresolution of X gives Ext^{>0}(X,Y)=0. For Y finite the converse
already follows from Ext¹(D,Y)=0 by
[Martínez-Villa 1994](https://doi.org/10.1080/00927879408825085),
Proposition 1(ii), pp. 4521–4523. This identifies both finite right
classes for the second pair. Dually one has
Ext^{>0}(P_f,C_all)=0. Indeed, in
0→K→I→Y→0 with I injective and K the next syzygy of Y∈C_all, one
has Ext^i(X,Y)≅Ext^{i+1}(X,K) for i≥1. The converse for finite X is
the finite dual of the preceding Martínez-Villa assertion over A^op.
Here we use left-right equality of dominant dimension for Artin
algebras, as recalled in Huang, lines 91–99.

For a nonselfinjective A, D fails contravariant finiteness by Claim 1
and C fails covariant finiteness by duality over the opposite algebra.
Also W is not tilting since a finite W-coresolution of A by projectives
would split successively from the end and make A injective. In Claim 2
the finite-pd perpendicular for W is P_f, so it too fails contravariant
finiteness. Duality gives the remaining failure for I_f.

## A bound and an exact test at finite targets

Let R be the sum of the simples whose injective envelopes are not
projective, one of each type. Let X be finite. The minimal right
D_all-approximation p:Y→X has finite domain exactly when

    Ext^n_A(R,X)=0 for all sufficiently large n.                   (1)

In general Y and ker p are pure-injective and have dimension at most
|k|^ℵ₀. If (1) fails, both are infinite-dimensional and ker p has
infinite injective dimension despite belonging to D_all^perp.

To see the finite criterion, use the
[finite approximation criterion](2026-12-31-193038-stable-functor-torsion-and-explicit-failures-of-approximation.md#detecting-the-obstruction-on-modules-and-functors).
If p has finite domain its restriction tests all finite D-objects.
Conversely when X has a finite right D-approximation, it has one
with kernel of finite id by Martínez-Villa 1992, Proposition 12(i),
pp. 3533–3535. Alternatively take a minimal one, which is epic since
D contains the projectives. Its kernel is Ext¹-orthogonal on the right
to D by the usual pushout argument below, hence has finite id by the
1994 Proposition 1(ii). The dimension shift just proved then makes
this a D_all-approximation. Minimality shows Y splits off its domain.

Here is the kernel argument for either minimal approximation a:Z→X.
Given an extension of an object U in the approximating class by ker a,
push out along ker a→Z. This gives an extension of U by Z with middle
term in the class, since the class is closed under extensions. The map
a extends over that term using zero on the original extension. Factoring
through a and using minimality yields a retraction to Z over X. Its
restriction to the original extension lands in ker a and splits it.
For D_all this also gives all higher vanishing by closure under syzygies.
These closure properties follow from the Ext test against R in every
degree including zero, valid in all modules by the same socle argument
as for finite ones. Since p is epic, unbounded nonvanishing in (1)
shifts to ker p by the long exact sequence, proving its infinite id.

We give the size bound with a test against **all** source modules.
Write (−)ᵛ for k-duality. Over A^op use a left C_all-approximation
j:Xᵛ→M from the first complete pair. For a right A-module N one has

    N∈C_all(A^op)  ⇔  Tor_i^A(N,R)=0 for all i≥0  ⇔  Nᵛ∈D_all(A).

For the first equivalence use a minimal projective resolution of N.
Tensoring with R kills its differentials. A right indecomposable
projective Q has Q⊗R≠0 exactly when Qᵛ contains a simple summand of
R in its socle, exactly when Q is not injective. The second equivalence
is tensor-Hom duality. Also Zᵛ∈C_all(A^op) whenever Z∈D_all(A),
using a degreewise finite projective resolution P of R and the
isomorphism Zᵛ⊗_A P≅Hom_A(P,Z)ᵛ.

Shrink M to a countably dimensional submodule N containing im j and
still satisfying the Tor test. Start with im j. At each countable
stage of a sequence indexed by the natural numbers, for each degree
including zero take a k-basis of the cycles in the current subcomplex
of M⊗_A P. There are at most countably many vectors in these bases.
Each has a preimage under the next differential in M⊗_A P. Adjoin
the finitely many coefficients of one preimage per vector to the
current module, and take the union after all stages. Every cycle in
the union occurs at a finite stage, hence becomes a boundary. The
factorization Xᵛ→N remains a left approximation because any original
factorization restricts to N.

Dualizing gives a right D_all-approximation Nᵛ→X. Indeed for Z∈D_all
dualize Z→X, factor the dual through N, dualize again and precompose
with Z→Zᵛᵛ. Minimality of p now exhibits p as a summand of this map
over X, with the complementary summand mapping to zero. Thus Y and
ker p are summands of Nᵛ and of (coker(Xᵛ→N))ᵛ respectively. Field
duals are pure-injective by tensor-Hom duality. This proves the bound.
Compare Martínez-Villa 1992, Theorem 11, p. 3530, where the indicated
Hom surjections use the finite test categories.

For the [all-field quotient simple T](2026-12-31-193038-stable-functor-torsion-and-explicit-failures-of-approximation.md#a-named-simple-over-every-field)
condition (1) fails. This gives a fixed finite target with an infinite
pure-injective minimal approximating module and an infinite-id kernel
over every field.

## The Wakamatsu bimodule of the same example

Use the notation B=Γ_k=End_Σ(V), V=Σ⊕S, e from the
[explicit example](2026-12-31-193038-stable-functor-torsion-and-explicit-failures-of-approximation.md#a-named-simple-over-every-field).
Here the bimodule is U={}_Σ(eB)_B. The right module is the
projective-injective used above up to additive closure. On the left
U≅D_k V. Thus U is a faithfully balanced self-orthogonal bimodule.
Indeed End_B(eB)=eBe=Σ, End_Σ(D_k V)=B^op and self-orthogonality
follows from that of V. Since Σ is symmetric and S nonprojective,
the left module U has infinite pd and id, while the right module has
both dimensions zero.

[Huang, arXiv:math/0409150v2](https://arxiv.org/abs/math/0409150v2),
TeX lines 69–83, 121–146, 374–407,
Definition 1.2, Theorem I and Proposition 2.2, identifies the two
Wakamatsu structures and gives equality of the two U-dominant
dimensions of U. Both are infinite. Indeed the right module is
injective and on the left the injectives belong to add(U) since
D_k Σ is a summand. The strong-grade conclusion can also be read
directly. For every finite left Σ-module N and i>0, Ext^i_Σ(N,U)
as a right B-module is killed by e since Ue=Σ is injective. Hence
it and every submodule are sums of T, with zero Hom into eB and
zero higher Ext into eB. The positive Ext groups on the other side
with target U are already zero. This is the relative dimension of
Definition 1.2, without using Kato's alternative definition.

## Finite generation over arbitrary fields

For comparison, [Erdmann–Holloway–Snashall–Solberg–Taillefer](https://arxiv.org/abs/math/0311311v1),
TeX lines 236–245, 330–401
and [homological-implications:15](../../homological-implications/CLAIMS.md#15-fg-gives-gorensteinness-and-arc-in-the-audited-scope)
give the support-variety argument in their indecomposable,
algebraically closed setting. The following elementary part works
over any field.

Let Λ be any finite-dimensional k-algebra, L=Λ/rad Λ and H a
commutative Noetherian graded subalgebra of HH^*(Λ) acting on Ext
by the usual Hochschild action. If Ext^*(L,L) is finite as an
H-module, then for every finite X

    Ext^n(X,X)=0 for n≫0  ⇔  pd X<∞  ⇔  id X<∞.

In particular Λ is Iwanaga–Gorenstein and satisfies generalized ARC.
Here and below "finite as an H-module" means finitely generated.

Indeed Ext^*(X,Y) is finite over H for all finite X,Y by two
composition series and the long exact sequences, using Noetherianity
for submodules. One starts with simple pairs by taking summands of
Ext^*(L,L). The action is given by tensoring the corresponding
derived bimodule maps Λ→Λ[i] with modules, then composing on either
variable, with the usual shift sign. Thus when the self-Ext of X
vanishes in high degrees every homogeneous element of sufficiently
high degree acts by zero on Ext^*(X,L) and Ext^*(L,X). Both vanish
in high degrees by finite generation. Minimal resolutions give the
two finiteness conclusions, and the converses are immediate. Apply
this to Λ and its dual to get both regular dimensions finite. No
decomposition of simple bimodules into tensor factors is used.

Consequently ARC counterexamples, including the symmetric Tachikawa
examples, and all non-Iwanaga–Gorenstein algebras fail this joint
finite-generation hypothesis over their original fields. For a
**simple** X of infinite pd and eventually zero self-Ext, even
Noetherianity can be dropped from the obstruction. Ext^*(X,L) is a
direct summand of Ext^*(L,L), so finite generation of the latter
alone over any graded Hochschild subalgebra would give the same
contradiction. This applies in particular to the augmentation lines
over Δ_k and Σ_k of [hexagon:2612.03817v1](https://hexagonmath.org/2612.03817v1)
in the paper's right-module conventions. It does not by itself
assert non-Noetherianity of Hochschild cohomology.
