# Independent channels retain the old syzygies

Date: 2026-10-24T13:05:11+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording)

Status: `proved/agent` over arbitrary fields for the source constructions
and transfer argument; `verified-computationally` over GF(5) for the
specified first-kernel certificate. No independent audit. The derived
78-dimensional algebra has Cartan determinant `-1` and infinite global
dimension. Its infinite tail is proved structurally, not inferred from
a resolution bound or timeout.

## 1. A smaller actual host for the same compiler

The free bimodule host in the preceding compiler may be replaced by

```
M_i = D_i^vee ⊗_k I_i,       B=R⋉(⊕_i M_i),
```

where `vee` denotes vector-space duality, with its left `R`-action.
For `E_i=U_i⊕V_i`, the action is

```
(u,v)·(η⊗z) = (η(f_i(v))z,0)       on M_i,
E_i M_j=0                          for j≠i.           (1)
```

The balancing identity is
`η(f_i(va))=(aη)(f_i(v))`; the right action is on `z∈I_i`.
Thus (1) gives an actual square-zero extension module. It has exactly
the same full matrix-intertwining conditions as the earlier construction
using a basis of all `Hom_k(D_i,I_i)`: the latter host maps onto this
one, and the kernel acts as zero on every displayed module.

Assume henceforth that `f_i:V_i→D_i` is a projective cover, `U_i`
is projective, and `D_i,I_i` are nonzero. Let `P=R` be inflated and
`G=P⊕⊕_i E_i`. Remove repeated old projective summands when forming
the basic endomorphism algebra `Λ=End_B(G)`. Write

```
H(X)=Hom_B(G,X),       K_i=ker f_i,
A(X)=ann_M(X).
```

For an inflated `R`-module `X`,

```
H(X) has new components Hom_R(V_i⊕L_i,X),
A(E_i)=U_i⊕K_i.                                    (2)
```

## 2. The old-simple resolutions

Suppose there is one `D_i=S_i` for each simple right `R`-module, so
`V_i=P_i`, and suppose no `L_j` has a projective direct summand.
Then the canonical projection

```
β_i:E_i→P_i
```

is a radical right `add(G)`-approximation, with kernel `U_i`.
Consequently every old-vertex simple has projective dimension at most
two over `Λ`.

Here are the actual liftings. A radical map from an old projective to
`P_i` has image in `K_i`, and lifts through `K_i⊂E_i`.
A map `E_j→P_i` consists of a map `V_j→P_i` and a map `L_j→P_i`.
For `j≠i`, the first has image in `rad P_i`; for `j=i` it is a
scalar identity plus a radical map. Every map `L_j→P_i` has image
in `rad P_i`: otherwise it would be surjective by Nakayama, split by
projectivity, and give a projective summand of `L_j`.

Thus, for `j≠i`, use the lower-right and lower-left blocks of the
compiler map `E_j→E_i`, with image in `K_i`, to lift both pieces.
For `j=i`, lift the scalar identity by that scalar times `id E_i`
and lift the radical part in the same way. This is exactly compatible
with the source action equations, not only a dimension count.

The image of `Hom(G,β_i)` contains all radical maps and excludes the
identity of `P_i`, because its old-to-old image is `K_i`. Applying
Hom to the kernel sequence gives

```
0 → H(U_i) → H(E_i) → H(P_i) → S_old,i → 0.          (3)
```

This result does not depend on the Brauer-tree choice below. Removing
redundant old projective summands leaves the bound unchanged.

## 3. Why all minimal kernels become invisible off the annihilator

For independent action channels, every radical map between summands of
`G` has image in the target's `M`-annihilator. Old targets are already
annihilated by `M`. An old-to-new map lands in (2). A map between
different new objects lands there because the source is annihilated by
the target's own channel. Finally, the source equations show that every
non-scalar endomorphism of a new object has image there as well.
After basicization the scalar is precisely the residue-field action.

Let `q:S→X` be a minimal right `add(G)`-approximation, with kernel
`W`. The map `H(S)→H(X)` is a projective cover. Hence every component
of a map `G→W→S` is radical. The preceding paragraph forces every
such map into `A(S)`, and thus into `W∩A(S)=A(W)`. Therefore

```
H(W)=H(A(W))                                       (4)
```

naturally as `Λ`-modules. This equality is the obstruction: the
additional part of the source pullback is invisible to the resolving
functor.

## 4. Exact stable syzygy transfer

For any inflated right `R`-module `X`, one has, modulo projective
`Λ`-summands,

```
Ω_Λ H(X)
 ≅ H(Ω_R X) ⊕ ⊕_i H(K_i)^(m_i(X)),
m_i(X)=dim_k underlineHom_R(L_i,X).                 (5)
```

To prove this, write the source of its minimal approximation as an old
projective part together with `m_i` copies of the new objects. The
number of copies is the displayed stable Hom dimension: the `V_i→X`
part factors through old projectives; among the `L_i→X` maps exactly
the projective-factor maps are removed. Precomposition with any radical
new-to-new map contributes only such old-factor maps, since its remaining
lower-left block lands in `K_j⊂V_j` and the chosen `L_j→X` map kills
that summand.

One may arrange that each new component of the approximation is zero
on `V_i`. Indeed its `V_i→X` component factors through the projection
`E_i→V_i`. Since the approximation is right universal, this component
lifts back to its source. Subtracting it is an invertible source
operation: the correction factors through a radical map from a new
object to an old projective. The condition that `f_i` is a projective
cover makes this projection radical on every old direct summand as
well.

The restriction of the resulting source map to the annihilator is a
surjection

```
Q ⊕ ⊕_i U_i^(m_i) ⊕ ⊕_i K_i^(m_i) → X,
```

which is zero on the last summand. The first two summands are
`R`-projective. Its kernel is consequently

```
Ω_R X ⊕ Q' ⊕ ⊕_i K_i^(m_i),        Q' projective.
```

Now use (4). If a new object originally contained an old projective
summand, stabilizing the approximation source by that summand gives
the same argument and adds only projective `Λ`-summands. This proves
the stable assertion (5).

Moreover, `H(X)` is projective over `Λ` only when `X` is projective
over `R`. A projective isomorphism `H(S)≅H(X)`, with `S∈add(G)`,
is induced by a map `S→X`. Since `X` is inflated, that map kills
`SM`. If `S` contains a new summand then `SM≠0` is an inflated
submodule of `A(S)` and is detected by `Hom_B(P,-)`, contradicting
injectivity of the isomorphism. Thus `S` is old projective, and
evaluation on `P=R` identifies `S→X` with an isomorphism of
`R`-modules.

Iterating (5) now shows that `H(Ω_R^n X)` remains a stable direct
summand of `Ω_Λ^n H(X)`. In particular,

```
pd_R X=∞  ⇒  pd_Λ H(X)=∞.                            (6)
```

Thus the independent-channel compiler cannot repair any singular old
algebra. This is a statement about this explicit operation, not about
all square-zero couplings.

## 5. The actual Brauer-tree input

Over any field take the symmetric algebra

```
x:1→1,   a:1→2,   b:2→1,
x³=ab,   xa=0,   bx=0.
```

A basis is `e1,e2,x,x²,x³,a,b,ba`. The functional equal to one on
`x³,ba` and zero on the other basis elements is a symmetric
nondegenerate trace. Its Cartan matrix is

```
C_R=[4 1],       det C_R=7.
    [1 2]
```

Choose

```
D1=S1,   L1=S2²,   U1=P2²,   V1=P1,
D2=S2,   L2=S1²,   U2=P1²,   V2=P2.
```

For a symmetric algebra,
`q_R(S_s,ΩS_t)=(C_R^(-1))_(s,t)`. Therefore the two-object Schur
matrix is

```
S=(1/7)[5 8],       det S=-1/7,
       [4 5]
```

and the derived endomorphism algebra has determinant `-1`.
The stable Hom spaces on the new diagonal vanish because the paired
simples are distinct. Each new object is indecomposable: the old
projective-cover kernels are essential, so no old projective summand
can split from it, and its quotient endomorphism ring is `k`.

The canonical host from (1) has dimension 20. Besides `x,a,b`, it has
arrows `u_0,u_1:1→1`, `v_0,v_1:2→1`, `w_0,w_1:2→2` and relations

```
x³=ab, xa=bx=0,
xu_j=bu_j=u_jx=0,
av_j=aw_j=v_ja=0,     w_jb=v_jx²,
u_ju_k=v_ju_k=w_jv_k=w_jw_k=0       (j,k∈{0,1}).
```

Its basis consists of the eight old basis elements, the four elements
`u_j,u_ja`, and the eight elements `v_j,v_jx,v_jx²,w_j`.
These identify the square-zero ideal with `D1^vee⊗I1 ⊕ D2^vee⊗I2`.

The four indecomposable modules are `P1,P2,E1,E2`, with dimension
vectors

```
(4,1), (1,2), (6,5), (9,4).
```

Their Hom matrix is

```
[4 1  5  9]
[1 2  5  3]
[4 3 10 11]
[3 2  7  8].
```

It has total dimension 78 and determinant `-1`. The source formulas
hold over every field. Equation (3) gives actual projective dimension
two for both old simples.

## 6. The new-simple pullbacks and infinite tail

Put `K_i=rad P_i`. Their ordinary projective covers are

```
Q1=P1⊕P2 → K1       by x and a,
Q2=P1 → K2          by b.
```

The two stable maps `L_j=S_i²→K_i`, for `j≠i`, are its two socle
maps. They yield the minimal relative covers

```
Q_i ⊕ E_j² → K_i.
```

Let `W_i` be the kernel. These are actual pullbacks with source
sequences

```
0 → Ω_R² S_i → W_i → E_j² → 0.                     (7)
```

They split after restriction to `R`, since `E_j` is `R`-projective,
but their `B`-actions need not split. The dimensions are
`dimvec W1=(20,10)` and `dimvec W2=(15,10)`.

Formula (5) specializes to

```
Ω_Λ H(K1) ≅ H(Ω_R²S1) ⊕ H(K2)²  modulo projectives,
Ω_Λ H(K2) ≅ H(Ω_R²S2) ⊕ H(K1)²  modulo projectives.
```

Thus a nonzero doubled pair persists. Alternatively, (6) already
applies because `R` is nonsemisimple selfinjective and its simples
have infinite projective dimension.

Every radical map into `E_i` lands in `A(E_i)=U_i⊕K_i`, so
`rad H(E_i)=H(U_i)⊕H(K_i)`. Both new simples therefore have infinite
projective dimension. This is the structural verdict for the exact
78-dimensional algebra.

## 7. Finite computation scope

The reproducible program is
`experiments/cartan-determinant-counterexample/brauer-tree-coupled-kernel-gf5.py`.
It uses qpa-rust 0.2.1 over GF(5), right modules, and traversal-order paths.
QPA constructs the algebras, module actions, decompositions, Hom spaces,
and the first relative kernel with its actual maps. The worker has a 2 GiB
address-space bound. The successful first-kernel check took about 0.046 seconds.
Exact invocations, output paths, hashes, and the finite scope are in
[the computation record](../../../results/cartan-determinant-counterexample/2026-10-24-brauer-coupled-kernel-gf5.md).

An earlier call to the packaged simple-resolution routine, at length
six for new simple 3, hit its 45-second guard and returned no resolution
output. It was not lengthened or used as evidence of infinite global
dimension. The exact map check and the structural transfer proof above
replace that bounded diagnostic.

## 8. What the next operation must change

The obstruction is the independent-channel condition, not the size of
the construction. A meaningful successor must allow radical maps
between new objects to act nontrivially on their quotient by the
`M`-annihilator. Shared action channels can do this, since their top
intertwiners need not be scalar identities or zero. They invalidate the
step giving (4), while retaining actual module actions that can be
used to calculate the Cartan Schur matrix. Such a successor is separate
from this completed boundary.

## Canonical implications

Claim 96 closes repair of a singular old algebra by the independent-channel construction of Claim 94. It also records the general old-simple projective-dimension bound. The Brauer-tree instance is a derived illustration and map certificate, not a candidate search. A shared-channel successor must change the annihilator argument itself.
