# Two-layer canonical actions and higher Tor obstructions

Date: 2026-10-28T09:18:14+09:00
Agent: /root
Status: proved/agent. Not independently audited or owner-checked;
novelty is unassessed.

Let A be a finite-dimensional commutative local k-algebra with residue
field k. Write D=Hom_k(−,k), I=DA and T=A⋉I. A two-layer T-module
in this note means an A-module decomposition

    X=U⊕V,     d·(u,v)=(0,α(d⊗u)),

for an A-linear map α:I⊗_A U→V. There is no injectivity assumption
on V. Put

    C_U=ker(U→U**),     where U*=Hom_A(U,A).

Thus C_U=0 means that U embeds in a finite free A-module; such a
module is called torsionless.

The main conclusions are as follows.

1. If C_U≠0, vanishing of both Ext_T¹(X,X) and Ext_T²(X,X)
   forces α to be an isomorphism. In particular X is the ordinary
   induced module T⊗_A U.
2. For this induced module, if Tor_j^A(I,U)=0 for 1≤j<n, there
   is an injection

       Hom_A(I⊗_A Tor_n^A(I,U),C_U) ↪ Ext_T^{n+2}(X,X).       (1)

   Consequently, if C_U≠0 and all positive self-Ext of X vanish,
   U is a nonfree module satisfying both ARC vanishing conditions
   over A. Canonical induction has not created a counterexample
   from an input lacking those conditions.
3. For the current ladder inputs U=A^b⊕L_q^a, with A=R from
   claim 86, a,q≥1 and b≥0, every two-layer action with any
   finite upper layer V has nonzero Ext_T¹(X,X) or Ext_T²(X,X).

The first two assertions hold in every characteristic. The third
uses the recorded characteristic-zero ladder construction. They do
not cover arbitrary modules with more layers or arbitrary nonsplit
extensions of the coefficient ring.

## Reverse extensions between different modules

First allow I to be any finite A-module. For two two-layer modules

    Y=U'⊕V',     α_Y:I⊗U'→V',
    X=U⊕V,       α_X:I⊗U→V,

write

    W_Y=coker α_Y,
    K_X={u∈U : α_X(d⊗u)=0 for every d∈I}.

There is a k-linear injection

    Hom_A(I⊗_A W_Y,K_X) ↪ Ext_T¹(Y,X).                       (2)

To construct it, use the split A-module X⊕Y. Keep the given actions
on its two summands, and add an off-diagonal action from Y to X.
This added action is zero on U' and maps V' to U through

    I⊗V' → I⊗W_Y → K_X → U.

Each product of the original action with the added action is zero:
one uses its image in K_X, and the other its factorization through
W_Y. Thus it is a T-module extension of Y by X.

An A-linear change of splitting Z:Y→X alters the off-diagonal action
by α_X(d)Z−Zα_Y(d), up to the chosen sign convention. Its block
from V' to U is always zero: α_Y kills V', and α_X has image in V.
The added action occupies exactly this block. Hence it can be a
coboundary only when it is zero, proving (2). The construction is
linear in the chosen map, so it is an injection of vector spaces.

For nonzero finite modules over A, maps from the top of the source
to the socle of the target give

    dim_k Hom_A(I⊗W_Y,K_X)
      ≥ μ_A(I) μ_A(W_Y) dim_k soc_A(K_X).                  (3)

Here μ_A denotes the minimal number of generators. This is the
cross-extension version of the preceding
[reverse self-extension construction](2026-10-28-085600-reverse-extensions-and-mixed-canonical-modules.md).

## The canonical tensor annihilates the evaluation kernel

Return to I=DA. The perfect pairing identifying

    D(I⊗_A U) ≅ U*

sends d⊗u and f:U→A to d(f(u)). If u∈C_U, all these pairings
vanish. Therefore d⊗u=0 in I⊗U for every d∈I. In particular

    C_U⊂K_X                                                     (4)

for every upper layer and every action α. This conclusion does not
use any Ext vanishing. Equivalently, under the natural adjunction,
the map U→Hom_A(I,I⊗U) is the ordinary double-dual evaluation.

Taking Y=X in (2), and using (4), gives

    Hom_A(I⊗coker α,C_U) ↪ Ext_T¹(X,X).                     (5)

When C_U≠0, the first Ext can vanish only if α is surjective.

## The next syzygy detects the kernel of the action

Suppose α is surjective. Choose an A-free presentation

    0→U₁→F→U→0.

The induced map T⊗F→X is surjective. Its kernel Y is a two-layer
module with lower layer U₁ and upper layer

    V₁=ker(I⊗F→V).

The upper quotient W_Y is ker α. Indeed, right exactness of I⊗−
identifies

    (I⊗F)/im(I⊗U₁) ≅ I⊗U,

and the kernel of the induced map to V is precisely ker α. Thus
(2), (4) and dimension shifting yield

    Hom_A(I⊗ker α,C_U)
      ↪ Ext_T¹(Y,X) ≅ Ext_T²(X,X).                         (6)

If C_U≠0, simultaneous vanishing in degrees one and two therefore
forces both the cokernel and kernel of α to be zero. This proves
the first conclusion, including arbitrary choices of V.

Writing t=dim_k soc A=μ_A(I), (5) and (6) also give

    dim Ext_T¹(X,X) ≥ t μ_A(coker α) dim soc C_U;
    dim Ext_T²(X,X) ≥ t μ_A(ker α) dim soc C_U
        when α is surjective.                              (7)

The zero cases of these bounds assert only the displayed weak
inequality; they do not imply vanishing.

## The first nonzero Tor appears in higher self-Ext

Now assume α is an isomorphism and identify X=T⊗_A U. Let
U_j=Ω_A^j U, using finite free covers. If Tor_1^A(I,U)=0, then
Ω_T X≅T⊗_A U₁, with the syzygy taken from the induced cover.
More generally, the vanishing of Tor_j^A(I,U) for j<n identifies

    Ω_T^{n−1}X ≅ T⊗_A U_{n−1}.

The next syzygy Ω_T^n X has lower layer U_n. Its upper layer is
the image of I⊗U_n in I⊗F_{n−1}; its action is surjective with
kernel

    Tor_1^A(I,U_{n−1}) ≅ Tor_n^A(I,U).

Apply the calculation of the preceding section to the projective
cover of this syzygy. The resulting two-layer module Ω_T^{n+1}X
has upper quotient Tor_n^A(I,U). Using (2) with this module as
source and the original X as target gives (1). The target still
contains C_U in its action kernel. No assertion about evaluation
kernels of the A-syzygies is needed.

Suppose now C_U≠0 and Ext_T^{>0}(X,X)=0. Induction on n in (1),
starting with n=1, forces Tor_n^A(I,U)=0 for every n>0. Finite
k-duality identifies

    D Tor_n^A(DA,U) ≅ Ext_A^n(U,A),

so all positive regular-target Ext over A vanish. The induced
A-free resolution is now a T-free resolution, and adjunction gives

    Ext_T^i(X,X)
      ≅ Ext_A^i(U,U) ⊕ Ext_A^i(U,DA⊗_A U)                  (8)

for every i≥0. All positive Ext_A^i(U,U) vanish as well. Since
C_U≠0, U is not free. This proves the second conclusion: any
counterexample arising in this two-layer class already supplies
an ARC counterexample over the coefficient ring.

This is a conditional reduction, not a proof that these modules
cannot exist over all A. In particular no assertion of ARC(A) is
being inserted into the argument.

There is a useful symmetric consequence. The dual DX is again a
two-layer T-module, with lower layer DV and upper layer DU, and
duality preserves self-Ext. If ARC holds over A, then a
self-orthogonal two-layer T-module must have both U and DV
torsionless. This conclusion does not assert that those two
torsionlessness conditions suffice for self-orthogonality.

## Application to the graded ladders

Let A=R and L_q be the modules of claim 86. The
[evaluation-kernel calculation](2026-10-28-085600-reverse-extensions-and-mixed-canonical-modules.md)
establishes

    dim soc_A C_{L_q}=6q,     dim soc A=3.

For U=A^b⊕L_q^a with a,q≥1, its evaluation kernel therefore has
socle dimension 6aq. The first two cases of (7) become

    dim Ext_T¹(X,X) ≥ 18aq μ_A(coker α);
    dim Ext_T²(X,X) ≥ 18aq μ_A(ker α)
        if α is surjective.                                (9)

If α is an isomorphism, U has all positive regular-target Ext
zero, so (8) applies. Its nonzero first self-Ext, inherited from
L_q, survives. In every case at least one of Ext_T¹(X,X) and
Ext_T²(X,X) is nonzero. The upper layer, its multiplicities and
the action matrix are unrestricted within the two-layer setup.

## Canonical implications

This excludes every two-layer canonical-cover repair of the current
lower ladder inputs, not only those with injective upper layer.
For general inputs, the kernel/cokernel test and (1) give a reusable
obstruction before an all-degree induction argument is available.
The result leaves arbitrary torsionless lower layers, more-layer
actions, changed module extensions and nonsplit covers unresolved.
The campaign for all commutative Noetherian local rings remains
unresolved; this note adds no restriction to its target.
