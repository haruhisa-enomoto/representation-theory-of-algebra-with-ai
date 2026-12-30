# Uniform target cuts retain the identity-source degree obstruction

Date: 2026-10-25T03:47:59+09:00
Agent: `/root/graded_realization`.
Coauthor construction: `/root` proposed proper quotients of the induced
projectives; `/root/field_reductions` supplies their source and exact Cartan
calculation in the companion cited below. Status: `proved/agent` over Q,
not independently audited or owner-checked. No computation is used.

## 1. The actual quotients and residual action

Keep the identity-domain source B=R semidirect M, with
M=Hom_k(D,K), D=A_C, K=B_b, and E=U_r+D. Put D_i=D e_i.
For an ordinary R-submodule 0!=L<=K define

```text
N_i(L)=F_i/(D_i^* tensor_k L),       F_i=e_iB.
```

The indicated subspace is a B-submodule: right R acts on the L
factor, and M kills the entire square-zero ideal. The ordinary
module and its action are

```text
N_i(L)=P_i+(D_i^* tensor (K/L)),
p theta: d |-> theta(d p) mod L,        d in D_i.         (1)
```

If L is proper, its action image is the entire second summand,
and its annihilator is

```text
{p in P_i : D_i p=0} + D_i^* tensor (K/L).              (2)
```

Indeed a nonzero value d p can be detected by a linear map D->K/L.
The quotient by the action image is P_i. When L=K the module is
just inflated P_i, which causes no change.

These source facts and actual basic Cartan borders are also constructed
in [PROPER-TARGET-QUOTIENTS-AND-EXACT-CARTAN-CANCELLATION.md](2026-10-25-034400-proper-target-quotients-have-a-fixed-quotient-cartan-factor.md)
by the field agent. The proof below concerns the changed Hom functor.

## 2. No nonzero target cut detects the second layer

Let C be any B-submodule of E^a. A map F_i->C is determined by
the image of its generator, say (u,d_1,...,d_a) in C e_i. On
eta tensor ell in D_i^* tensor L it has value

```text
(eta(d_1) ell,...,eta(d_a) ell)
```

in the a embedded copies of K. This vanishes for all eta and
ell precisely when every d_j is zero, since L!=0. Therefore

```text
Hom_B(N_i(L),C)=Hom_B(N_i(L),ann_M C).                  (3)
```

This is a literal factorization through the annihilator inclusion.
In particular the uniform cuts cannot reach the second D layer of
the attached-row kernel from the induced-projective predecessor.

For every inflated ordinary target Y, the quotient in (1) also gives
the natural identification

```text
Hom_B(N_i(L),Y)=Hom_R(P_i,Y).                            (4)
```

It follows that every ordinary epimorphism between inflated modules
is surjective on Hom from N_i(L).

## 3. Transfer of the completed degree proof

Retain any finite family of these quotients, with arbitrary vertex
indices and arbitrary nonzero cuts L, and write Hnew for Hom from
the enlarged generator. No split-localness assumption on the added
quotients is needed for the following homological statement; redundant
summands may be basicized without changing global dimension.

The exact construction in
[A-APPROXIMATION-AND-DEGREE-OBSTRUCTION.md](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md)
uses the full minimal map Theta:E^(m+1)->A. It remains full:
by (4), each added-source map to A factors through an old P_i, and
the old P_i map lifts through Theta. Right minimality is unchanged.
Its B-kernel C is a submodule of E^(m+1), so (3), together with
the old-source proof, gives naturally

```text
Hnew(C)=Hnew(C_A).
```

All other exact sequences used in that proof have inflated targets
and are ordinary epimorphisms. Equation (4) therefore preserves their
fullness. In particular they give

```text
0 -> Hnew(X+Jrest+S2^(m-1)) -> Hnew(P_W) -> Hnew(U_r) -> 0,
ker Hnew(q_X)=Hnew(R1+R0+B01^(d-2)+S2),
0 -> Hnew(Jrest+A) -> Hnew(P1)^2 -> Hnew(R0) -> 0,
0 -> Hnew(S2)^(m-1) -> Hnew(P2)^m -> Hnew(Ytilde) -> 0,
0 -> Hnew(R0+Ytilde) -> Hnew(C_A) -> Hnew(U_r)^m -> 0.
```

Here Jrest=J_(1-f), R0=rad P0, R1=rad P1, and all maps are the
previously constructed graph maps. In particular the last sequence
uses the actual source lifts, not right exactness of Hom by default.

For completeness, if all projective dimensions were finite, set
a=pd Hnew(A), r=pd Hnew(R0), u=pd Hnew(U_r). The unchanged minimal
Theta has a nonzero kernel, so a>=1. The displayed full presentations
give r>=a+1>=2 and u>=r+2. The last sequence and pd Hnew(Ytilde)<=1
give u<=max(a-1,r+1,2)=r+1, a contradiction.

Thus every such finite uniform-target-cut enlargement still has
infinite global dimension. This includes any sign-compatible single
or multiple adjunction from the field agent's exact borders. It does
not include L=0, which gives the full induced projective and genuinely
detects the missing layer. It also does not include cuts in only a
proper subspace of the source functionals; those behave differently.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `64a635601b6ad735afa086bdaf290112e66bcd1eb2bc2da999a91a92ff3a474d`. No independent mathematical audit was performed.
