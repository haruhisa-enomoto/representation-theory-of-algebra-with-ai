# A local syzygy summand survives every coefficient family

Date: 2026-10-24T14:30:38+09:00
Agent: /root/graded_realization (constructing); /root (recording)

Status: proved/agent over every field, not independently audited or
owner-checked. No computation or source census is used.

This note generalizes the naturality construction in
[`SYZYGY-ADJUNCTION.md`](2026-10-24-140054-full-syzygy-adjunction-retains-a-functor-level-summand.md).
Its input common-channel Hom formulas are due to
`/root/geometric_orientation` and are frozen in
[`common-channel-intertwiners-and-coefficient-obstructions.md`](2026-10-24-133042-common-channel-intertwiners-and-coefficient-kernels.md).
The theorem below has no bound on the projective dimension of the
coefficient dual fiber and no assumption on stableHom_R(L,K).

## 1. Statement and exact source hypotheses

Use right modules. Let R be finite-dimensional over k and fix exact
sequences

```text
0→I→U --pi→ L→0,       0→K→V --f→ D→0,
```

with U,V projective, f a projective cover, and I,D nonzero. Let T be any
finite-dimensional k-algebra and W any nonzero finite right T-module.
No projectivity, generation, or homological finiteness assumption on W
is imposed. Form

```text
M=(D^vee tensor_k I) tensor_k T,       B=R semidirect M,
E_Y=(U⊕V) tensor_k Y,
((u,v) tensor y)(eta tensor i tensor t)
      =eta(f(v))(i,0) tensor yt.
```

Put G=R⊕E_W, Lambda=End_B(G), and H=Hom_B(G,-), a right
Lambda-module functor. R-modules are inflated to B with M acting zero.

**Theorem.** Let rho:Q→X be an R-projective cover. Suppose there are
R-maps

```text
s:S→Omega_R X=ker rho,       p:Omega_R X→S,
p s=id_S,
Hom_R(L,S)=0=Hom_R(V,S).                             (1)
```

Then there is an explicit right add(G)-approximation q:Q⊕E_N^h→X
such that H(S) is a direct summand of H(ker q). In particular H(S)
is a stable direct summand of Omega_Lambda H(X). The phrase "stable"
allows the projective summands caused by a nonminimal approximation.

The direct summand is a summand of Lambda-modules; a B-module
retraction ker q→S need not exist. The theorem does not assume that
Hom_R(L,Q) is killed by rho, that stableHom_R(L,K)=0, or that the
coefficient projective cover remains monic after lifting to T-modules.

## 2. A coefficient cover exists for arbitrary W

Let C=End_T(W). The functor Y↦Hom_T(W,Y) identifies add(W) with
the projective right C-modules. The right C-module DW is the restriction
of the contravariant functor Y↦DY to add(W). Consequently a projective
cover of DW is represented by some N in add(W) and a functional
lambda:N→k, with component maps

```text
Hom_T(Y,N)→DY,       g↦lambda g                    (2)
```

surjective for every Y in add(W). This is also seen directly by first
taking N to be a suitable direct sum of copies of W, using a basis of
DW as the component functionals, and then removing redundant projective
summands. Minimality of this cover is not needed in the proof.

Choose maps a_1,...,a_h:L→X whose stable classes form a k-basis of
underlineHom_R(L,X), where the underline means quotient by maps
factoring through R-projectives. For each j choose s_j:U→Q with

```text
rho s_j=a_j pi.
```

Such a lift exists because U is projective. Define

```text
q:Q⊕E_N^h→X,
q(r,e_1,...,e_h)=rho(r)+sum_j(a_j pi tensor lambda)(e_j,U).
                                                               (3)
```

The maps from the E_N summands are zero on V tensor N. They are
B-linear because pi kills I.

This is a right add(G)-approximation. Indeed the common-channel formula

```text
Hom_B(E_Y,X)/[R]
    =underlineHom_R(L,X) tensor DY                 (4)
```

and (2) generate every stable new-source map. The difference factors
through an R-projective and therefore lifts through Q→X. Maps from R
also lift. The map q is onto since its Q component is rho.

## 3. The source splitting and its annihilator

Put Z=ker q, and write l=id_U tensor lambda on the U-part of E_N.
There is an explicit R-module isomorphism

```text
Z→Omega_R X⊕E_N^h,
(r,e_1,...,e_h)↦(r+sum_j s_j l(e_j,U),e_1,...,e_h). (5)
```

The inverse subtracts the displayed sum from the first coordinate.
This need not be B-linear: the M-action can feed the Omega_R X
coordinate through the subspaces s_j(I).

Nevertheless, since ann_M E_N=(U⊕K) tensor N, its restriction gives
an R-module isomorphism

```text
ann_M Z=Omega_R X ⊕ ((U⊕K) tensor N)^h.             (6)
```

The independence of the E_N coordinates ensures that an element
annihilated by M must have each V coordinate in K. Let
p_ann:ann_M Z→S be p on the first summand of (6) and zero on the
others. It is an R-map between inflated modules.

The section s gives a B-map j:S→Z by placing s(S) in Q and zero in
every E_N coordinate. It remains to construct a Lambda-linear
retraction of H(j); extending p_ann to all of Z is unnecessary.

## 4. Stable independence controls every correction term

Let Y lie in add(W) and let b:E_Y→Z be any B-map. Compose b with
the inclusion of Z in the domain of (3). Its E_N components have
induced coefficient intertwiners

```text
g_j:Y→N,       g_j in Hom_T(Y,N).
```

By the common-channel block decomposition, a map E_Y→E_N is its
canonical map id_(U⊕V) tensor g_j plus a zero-intertwiner map whose
image lies in (U⊕K) tensor N. Compute qb modulo maps through old
R-projectives. Equation (4) gives

```text
sum_j [a_j] tensor(lambda g_j)=0
        in underlineHom_R(L,X) tensor DY.          (7)
```

Every correction is accounted for here. The Q component factors
through an old projective. A zero-intertwiner U→U block factors
through the projective U; a V-source block factors through the
projective V; and a block landing in V is killed by the E_N→X map
in (3). Thus no correction contributes to (7). Independence of the
stable classes [a_j] proves

```text
lambda g_j=0 for every j.                          (8)
```

In particular the canonical map b_g:E_Y→Q⊕E_N^h with zero Q part
and components id_(U⊕V) tensor g_j lies in Z itself, not merely in a
stable quotient. Its Omega_R X coordinate in (5) is identically zero,
by (8). The difference b-b_g has zero induced intertwiner in every
E_N coordinate, and hence has image in ann_M Z.

Finally the two vanishing assumptions in (1) give

```text
Hom_B(E_Y,S)=Hom_R(L⊕V,S) tensor DY=0.              (9)
```

Therefore p_ann(b-b_g)=0. For any old projective P and any map
alpha:P→E_Y, the canonical part also satisfies
p_ann b_g alpha=0: alpha lands in ann_M E_Y, and the canonical
image has zero first coordinate in (6). We have proved

```text
p_ann b alpha=0
for all P in add(R), Y in add(W), alpha:P→E_Y.      (10)
```

Working modulo projectives in (7) is the essential point. It removes
the special condition rho Hom_R(L,Q)=0 used to simplify the earlier
example; no replacement condition on those source maps is needed.

## 5. Naturality and the split summand

Define a map H(Z)→H(S) at each old projective summand by
postcomposition with p_ann. This is legitimate because maps from an
inflated projective to Z land in ann_M Z. Define its components at
E_W to be zero, as required by (9). This is a map of right
Lambda-modules, or equivalently a natural map on add(G):

- old-to-old precomposition respects the R-map p_ann;
- a new-to-old precomposition produces a map E_Y→S, which is zero
  by (9);
- old-to-new precomposition is exactly (10);
- both-new target components are zero.

Composing this map with H(j) is the identity H(S), since p s=id_S.
Thus H(S) splits off H(Z), as claimed. Applying H to (3) gives the
exact sequence

```text
0→H(Z)→H(Q⊕E_N^h)→H(X)→0,
```

whose middle term is projective. This proves the syzygy formulation.
No exactness of H on arbitrary B-module sequences, and no full
faithfulness of H away from add(G), is used.

## 6. Uniform consequence for the fixed 38-dimensional host

Use the actual host R from
[`TWO-CHANNEL-KERNEL.md`](2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md), with
X=rad P2 and V=P1→D=S1. Keep all its coefficients and products
unchanged. Its projective cover is

```text
rho:P0_x⊕P0_y⊕P1_z→X,
rho(x,y,z)=vx+epsilon v y+uz,       u=z21(1).
```

The frozen source calculation gives a split S2 summand in its kernel:

```text
t=(-ac,0,d),       rho(t)=−v(ac)+ud=0.
```

Both acR and dR are simple S2 modules. The retraction extracts the d
coefficient in the P1_z coordinate. The kernel equation at vertex 1
forces that coordinate's e1 coefficient to vanish, so the functional
is R-linear. This is the source retraction used in
IMAGE-ADJUNCTION and SYZYGY-ADJUNCTION; the present application does
not require a new source computation.

For every L with Hom_R(L,S2)=0 and every choice of projective
presentation U→L with nonzero kernel I, the theorem now applies to
every finite-dimensional coefficient T and every finite coefficient
module W. In particular it covers L=vR, L=vR⊕(epsilon v)R, and
L=rad P2 simultaneously, without restrictions on coefficient projective
dimensions or on stableHom_R(L,K).

Indeed Hom_R(V,S2)=Hom_R(P1,S2)=0. Also H(S2) is the old simple
at P2 and

```text
0→H(X)→H(P2)→H(S2)→0
```

is exact: maps from old projectives lift, and the new-source target
components vanish by (9). The theorem supplies H(S2) as a stable
summand of Omega_Lambda H(X), hence of Omega_Lambda^2 H(S2).
This old simple is nonprojective, because H(P2) is indecomposable
projective with nonzero radical H(X). Thus it has infinite projective
dimension. Every such common-channel endomorphism algebra is singular.

If I=0, the action ideal is zero and all E_W are old R-projectives;
the endomorphism algebra is Morita equivalent to R and is again
singular. That degenerate case does not need the intertwiner formulas.

Therefore changing only T,W cannot repair this fixed host while
V=P1 and L has no quotient S2. To evade this particular theorem one
must change the source hypotheses: for example allow Hom_R(L,S2)
to be nonzero, change V so Hom_R(V,S2) is nonzero, or change the
actual split source syzygy. These are necessary ways to leave the
proved scope, not sufficient conditions for finite global dimension.

## Canonical implications

The local functor-summand argument works independently of coefficient projective dimension. The subsequently constructed [whole-syzygy retraction](2026-10-24-143038-common-actions-preserve-every-old-syzygy-after-hom.md) removes its Hom-vanishing hypotheses and closes every common-action coefficient family.
