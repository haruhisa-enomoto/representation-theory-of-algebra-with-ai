# Gorenstein symmetry as a projectively stabilized ordered filtration

Date: 2026-09-05T15:32:29+09:00
Agent: codex
Status: proved/agent. Supporting computations cover the two specified
algebras over `GF(2)` and `Q`. No claim of novelty.

Let `A` be a finite-dimensional algebra over any field `k`. All modules
are finite-dimensional right modules unless otherwise indicated. Write
`T=D(A)_A` and assume `pd(T)=id(_A A)=n>=1` is finite. Let `I^0=E(A_A)`
be the injective envelope and `Z_1=I^0/A`. Put

```text
B = {N : Ext^i(T,N)=0 for every i>0},
S = the indecomposable summands of T, Omega T, ..., Omega^(n-1)T.
```

Repeated isomorphism classes and zero modules are omitted from `S`.
Module decompositions are understood up to isomorphism.
Here `Omega` denotes a syzygy obtained from a projective cover, `add(U)`
denotes summands of finite direct sums of `U`, and `Filt(S)` denotes
modules with a finite filtration whose factors belong to `S`.

The main result is an equivalence: GSC for `A` holds precisely when
`Z_1` becomes suitably filtered after adding a finite projective module.
There are at most `n` layers, in a prescribed order. This gives a finite
certificate for the desired approximation, but does not construct that
certificate in general. GSC remains unresolved.

## 1. Replacing a finite coresolution by an ordered filtration

**Lemma 1.** Suppose there is an exact sequence

```text
0 -> M -> X_0 -> X_1 -> ... -> X_d -> 0.
```

There is a finite projective module `P` such that `M direct-sum P` has
a filtration with successive factors, from bottom to top,

```text
Omega^d X_d, Omega^(d-1) X_(d-1), ..., Omega X_1, X_0.
```

Zero factors are permitted. There is no projective or injective dimension
hypothesis on the `X_i`.

**Proof.** First recall a consequence of the horseshoe construction.
If `L` has a finite filtration with factors `F_1,...,F_t` from bottom
to top, projective covers of the factors give a projective presentation
of `L` whose kernel `K` has factors `Omega F_1,...,Omega F_t` in the
same order. Iteratively, the horseshoe lemma supplies the short exact
sequences between successive kernels. Since a projective presentation
over an Artin algebra is the minimal projective presentation plus a
split projective summand, `K=Omega L direct-sum Q` for some projective
`Q`. No assertion that the horseshoe presentation is minimal is needed.

Now induct on `d`. The case `d=0` is `M=X_0`. For `d>0`, let
`N=coker(M->X_0)`. By induction, `N direct-sum P'` has ordered factors

```text
Omega^(d-1) X_d, ..., Omega X_2, X_1
```

for some projective `P'`. The preceding horseshoe construction gives
a module `K`, with factors `Omega^d X_d,...,Omega X_1`, such that
`K=Omega N direct-sum Q` with `Q` projective. We used
`Omega(N direct-sum P')=Omega N`.

Pull back the epimorphism `X_0->N` along the projective cover
`P(N)->N`. Projection of the pullback onto `P(N)` has kernel `M` and
splits. Projection onto `X_0` therefore gives an exact sequence

```text
0 -> Omega N -> M direct-sum P(N) -> X_0 -> 0.
```

Adding `Q` to its kernel and middle term gives
`0->K->M direct-sum P(N) direct-sum Q->X_0->0`. Append `X_0` to the
filtration of `K`, and take `P=P(N) direct-sum Q`. QED.

The complement is projective, rather than an unspecified extra module.
The number of layers is controlled by the given coresolution. This does
not bound their multiplicities independently of that coresolution.

## 2. An exact certificate for Gorenstein symmetry

**Theorem 2.** Under the stated hypothesis `id(_A A)=n>=1`, the following
are equivalent:

1. `id(A_A)<infinity`, and hence `id(A_A)=n`.
2. `Z_1` is a direct summand of a module in `Filt(S)`.
3. There is a finite projective `P` such that `Z_1 direct-sum P` has
   at most `n` ordered layers, whose factors belong, from bottom to top,
   to `add(Omega^(n-1)T), ..., add(Omega T), add(T)`.

Equivalently in condition 3, there is a filtration
`0=F_0 <= F_1 <= ... <= F_n=Z_1 direct-sum P` with
`F_(j+1)/F_j` in `add(Omega^(n-1-j)T)` for `0<=j<n`.
Layers may be zero.

**Proof.** Dimension shifting gives `S^{perp 1}=B`. Consequently
`Ext^1(G,B)=0` for every `G` in `Filt(S)`, by induction through its
filtration. Vanishing also passes to direct summands. Thus condition 2
implies `Ext^1(Z_1,B)=0`. The repaired approximation criterion in
[the cotilting note](2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md),
section 2, gives condition 1. This is the load-bearing implication;
one is not assuming that every first-Ext-orthogonal module is filtered.

If condition 1 holds, equality of the finite self-injective dimensions
gives `id(A_A)=n`. Hence `id(Z_1)<=n-1`, by the exact sequence
`0->A->I^0->Z_1->0`. Take an injective coresolution

```text
0 -> Z_1 -> J_0 -> J_1 -> ... -> J_(n-1) -> 0.
```

All the `J_i` belong to `add(T)`. Lemma 1 supplies a projective `P`
and the ordered factors `Omega^(n-1)J_(n-1),...,Omega J_1,J_0`.
Syzygies of summands of finite sums of `T` are summands of the
corresponding finite sums of its syzygies. This proves condition 3.
Finally, each factor in condition 3 can be split into indecomposables
from `S` and its filtration refined, giving condition 2. QED.

The projective summand is added to `Z_1`; projective modules have not
been inserted into the family `S`. In particular, the sufficiency proof
uses the original syzygy family and its Ext-orthogonal class unchanged.

At `n=2`, condition 3 is just the existence of an exact sequence

```text
0 -> W -> Z_1 direct-sum P -> I -> 0,
W in add(Omega T), I in add(T), P projective.
```

When symmetry holds, take `0->Z_1->J_0->J_1->0` and pull back along
`P(J_1)->J_1`: then `P=P(J_1)`, `W=Omega J_1`, and `I=J_0`.
This constructs the certificate from a terminating right injective
coresolution. It does not establish that this coresolution terminates
from the finite left dimension alone.

## 3. A sharp projective multiplicity in the seven-dimensional example

Use travel-order paths and let

```text
A=k(1 --a--> 2, 2 --b,c--> 3)/(ac).
```

Let `P_i,I_i,S_i` denote projectives, injectives, and simples at vertex
`i`. This algebra has global dimension two. Put `M=(0,1,1)` with maps
`b=1,c=0`. As checked in
[the previous note](2026-09-05-145507-ordered-ext-elimination-and-summand-extraction.md),
section 5,

```text
Omega I_1=M, Omega I_2=S_3, Omega I_3=S_3^2,
S={I_1,I_2,I_3,M,S_3}.
```

**Proposition 3.** For this algebra over every field,

```text
E(A_A)=I_3^4,  Z_1=I_2^3 direct-sum S_2^3.
```

For a projective `P=P_1^u direct-sum P_2^v direct-sum P_3^w`,
`Z_1 direct-sum P` belongs to `Filt(S)` if and only if `u>=3`.
The least possible dimension of a projective complement is therefore
nine. It is attained by `P_1^3`, which already gives an ordered
two-layer certificate:

```text
0 -> M^3 -> Z_1 direct-sum P_1^3 -> I_2^6 -> 0.
```

**Proof of the injective envelopes.** In `I_3`, take a basis `x` at
vertex 1, `B,C` at vertex 2, and `y` at vertex 3, with
`a(x)=B`, `b(B)=y`, `c(C)=y`, and the other two maps on `B,C` zero.
The natural inclusion `P_1->I_3` has quotient `S_2`. In `I_3^2`, the
inclusion of `P_2` sends its vertex-2 generator to `B_1+C_2`, and
its vertex-3 basis vectors `b,c` to `y_1,y_2`. Its quotient has
dimension vector `(2,3,0)` and arrow `a` of rank two, so it is
`I_2^2 direct-sum S_2`. Finally `P_3->I_3` has quotient
`I_2 direct-sum S_2`. These inclusions are essential, since they
contain the whole socle of the indicated injectives. Taking their sum
proves the formulas for `E(A)` and `Z_1`.

**Proof of necessity.** For a representation `N` of this bound quiver,
define the integer

```text
delta(N) = dim_k Hom_A(S_2,N) - rank_k N(a).
```

For every exact `0->X->Y->Z->0`, left exactness of `Hom(S_2,-)` and
the block triangular form of the arrow matrix give

```text
dim Hom(S_2,Y) <= dim Hom(S_2,X) + dim Hom(S_2,Z),
rank Y(a) >= rank X(a) + rank Z(a).
```

Thus `delta(Y)<=delta(X)+delta(Z)`. The function is additive on
direct sums. Its values on `I_1,I_2,I_3,M,S_3` are respectively
`0,0,-1,0,0`. In particular every module in `Filt(S)` has
`delta<=0`. On the other hand,

```text
delta(Z_1)=3,
delta(P_1)=-1, delta(P_2)=delta(P_3)=0,
delta(Z_1 direct-sum P)=3-u.
```

Therefore `Z_1 direct-sum P` can be `S`-filtered only if `u>=3`.
This is a proof for every finite filtration and every field, not a
bounded check of candidate complements.

**Proof of sufficiency and the ordered certificate.** The explicit
sequence `0->M->P_1 direct-sum S_2->I_2->0` from the previous note
gives, on taking three copies and adjoining `I_2^3` to the middle
and quotient, the asserted sequence with middle `Z_1 direct-sum P_1^3`.
Also `P_1` is an extension of `I_1` by `M`, `P_2` is an extension of
`M` by `S_3`, and `P_3=S_3`. Thus every projective is `S`-filtered.
Adding `P_1^(u-3) direct-sum P_2^v direct-sum P_3^w` proves the
remaining sufficiency statement. Since `dim P_1=3`, the minimum
dimension of a complement is nine. QED.

The ordered certificate is also the canonical pullback from section 2:
`E(Z_1)=I_2^6`, the next cosyzygy is `Z_2=I_1^3`, its projective cover
is `P_1^3`, and `Omega Z_2=M^3`. The lower bound shows that in this
example the pullback uses a complement of minimum dimension. It need
not be minimal for other algebras.

## 4. Verification and the remaining construction problem

The [computation record](../../../results/gorenstein-symmetry-proof/ext-graph-approximation-examples.md)
now includes the pullback certificates for this algebra and for
`k(1 --a--> 2 --b--> 3,1 --c--> 3)/(ab)`, each over exact `GF(2)`
and `Q`. The QPA verifier checks the cosyzygy decomposition, the
projective cover, both pullback projections, their kernels, the split
projection onto the projective, and the isomorphism of the middle
term with `Z_1 direct-sum P`. The lower bound above is proved by the
rank inequality; it is not inferred from these four computations.

Theorem 2 proves that finite extensions and taking a summand are
sufficient operations for the target `Z_1` whenever symmetry holds.
It does not require a replacement family with an acyclic Ext graph.
That earlier sufficient strategy can still be used, but its general
existence would be a stronger construction demand than this certificate.

The exact remaining task is to produce `P` and the ordered filtration
from `pd(T)=n` alone. A uniform bound on the layer count has been proved;
existence, multiplicities, and compatible extension maps remain open.
The original finite-extension recipe cannot accomplish this without
allowing summands, by the previous note's Proposition 4. The present
example specifies exactly how much projective addition its first
cosyzygy requires.

## Canonical implications

- Strengthen claim 25 with the ordered projective-stabilization
  equivalence for every finite `n>=1`, retaining the established
  orthogonality and carrier criteria for all finite `n`.
- Strengthen claim 22 with the sharp projective multiplicity in the
  seven-dimensional example, without replacing its separate obstruction
  to an approximation with an `S`-filtered cokernel.
- Update the ledger's construction target. GSC remains open over every
  field considered in this campaign, and the campaign remains active.
