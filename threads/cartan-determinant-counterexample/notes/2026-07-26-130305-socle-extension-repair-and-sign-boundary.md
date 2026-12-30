# Socle-extension repair and the radical-square-zero sign boundary

Date: 2026-07-26T13:03:05+09:00
Agent: codex, with independent development and audits by internal agents
`socle_transgression`, `socle_construction`, and
`hochschild_repair_image`
Status: proved/agent

## Result

The singular top-radical quotient in Claim 186 can be studied in reverse.
Let

```text
0 -> T -> A_eta -> B -> 0
```

be a square-zero extension, with

```text
J(B)T=TJ(B)=0,
```

represented by a normalized Hochschild cocycle
`eta in HH^2(B,T)`.  For a suitable simple `S`, the cocycle induces a
terminal repair map

```text
kappa_(eta,S):Omega_B^3(S) -> T P_1(S).            (1)
```

The first three terms of the minimal `B`-resolution lift to an exact
length-two `A_eta`-resolution precisely when (1) is an isomorphism.
Its entries are linear in `eta`; although a displayed matrix depends on
bases and a cocycle representative, its rank and invertibility depend only
on the extension class.

There is also a global converse.  Suppose

```text
D_sg(B)=thick(R)
```

for a finite collection of `B`-modules `R`, all left modules `Te_i` belong
to `thick(R)`, and every member of `R` has finite projective dimension after
restriction to `A_eta`.  Then

```text
gldim(A_eta)<infinity.                              (2)
```

For the quotient `B=A/J^(LL(A)-1)` in Claim 186, take

```text
R={S_r:r in M_R}.
```

Consequently, invertibility of the repair maps for all right-peak simples
alone is sufficient for finite global dimension of a reverse extension.
The opposite-side maps are needed only to recover the original exact
two-sided global-dimension-three pattern.

Thus a fixed pair `(B,T)` from the negative-sign geometry has an exact
counterexample test:

```text
Delta(eta)=product of the nonzero isotypic determinants of kappa_(eta,S).
```

If `Delta` is nonzero at one Hochschild class, the corresponding extension
has finite global dimension.  Since its Cartan matrix depends only on
`B` and `T`, not on `eta`, a pair with the Claim 186 Cartan update would
then be a counterexample.  Conversely, proving `Delta` identically zero
excludes all such extensions at once.

Two sign-boundary results prevent false shortcuts:

1. finite global dimension does not force `B` to have a Hom-finite
   singularity category, and does not force the replication factor to be
   one;
2. nevertheless, no negative top quotient in Claim 186 can have radical
   square zero.

## The local repair map

All modules in this note are left modules.  Let the beginning of the
minimal `B`-resolution of a simple `S` be

```text
bar P_2 --bar d_2--> bar P_1 --bar d_1-->
bar P_0 -> S -> 0,
K=ker(bar d_2)=Omega_B^3(S).                       (3)
```

Assume

```text
T P_0=T P_2=0,
```

and that `K` and `T P_1` are semisimple with the same constituents and
multiplicities.  Lift the radical matrices in (3) to `A_eta`.  Since
`T P_0=0`, the lifted matrices still compose to zero.  Since `T P_2=0`,
reduction identifies `P_2` with `bar P_2` as a vector space.  For `x in K`,
the lift satisfies

```text
d_2(x) in T P_1.
```

This defines (1).

The lifted sequence

```text
0 -> P_2 -> P_1 -> P_0 -> S -> 0                  (4)
```

is exact if and only if `kappa_(eta,S)` is an isomorphism.  Indeed,
`ker d_2=ker kappa`.  Reduction of (4) is exact at `bar P_1`, while
`T P_1` is killed by the radical map `d_1`; hence the only possible deficit
in `image d_2=ker d_1` is

```text
T P_1/image(kappa).
```

This proves both directions.

In normalized cocycle coordinates, write an element of `K` as
`x=(x_nu)` and the relevant entries of `bar d_2` as `a_(nu,mu)`.  Up to
the fixed matrix convention,

```text
kappa_(eta,S)(x)_mu
  =sum_nu eta(x_nu,a_(nu,mu)).                     (5)
```

The ordinary products sum to zero because `x in K`; corrections to the
lifts lie in `T` and disappear because the radical annihilates `T`.
Formula (5) proves linearity in the cocycle.  Replacing `eta` by a
coboundary gives an equivalent extension and an isomorphic repair diagram,
so invertibility descends to `HH^2(B,T)`.

For a right peak `s` in Claim 186,

```text
K=Omega_B^3(S_s)
 =direct sum_(r in M_R) S_r^(D_(s,r))
 =T P_1(S_s).
```

Thus the repair test is a product of ordinary square-matrix determinants.

## Hochschild classes are endpoint maps on minimal relations

Put

```text
E=B/J(B),   J=J(B),
K_B=ker[J tensor_B J -> J^2].
```

The split semisimple algebra `E` is separable over `k`, so the normalized
`E`-relative Hochschild complex computes ordinary Hochschild cohomology.
Since `JT=TJ=0`, a normalized two-cocycle is an `E`-bimodule map on
`J tensor_E J` satisfying

```text
eta(xy,z)=eta(x,yz).
```

It therefore factors through `J tensor_B J`.  A coboundary factors through
the multiplication map to `J^2`; conversely every `E`-bimodule map
`J^2->T` extends to `J->T`, because `E^e` is semisimple.  Restriction to
the kernel of multiplication consequently gives

```text
HH^2(B,T) isomorphic to Hom_(E^e)(K_B,T).          (HH)
```

The reduced relative bar complex also identifies

```text
K_B isomorphic to Tor_2^B(E,E),
dim e_i K_B e_j=dim Ext_B^2(S_j,S_i).
```

Thus a repair class is exactly an independent collection of endpoint maps

```text
phi_(i,j):e_i K_B e_j -> e_i T e_j;
```

there are no additional associativity equations coupling different
endpoint pairs.

This description detects when the extension introduces no new arrows.  In
the relative splitting write `rad(A_phi)=J direct sum T`.  Products
involving `T` vanish, and products of two elements of `J` have `T`-part
given by the cocycle.  Hence

```text
T intersect rad(A_phi)^2=image(phi).               (RS)
```

In particular, `T subset rad(A_phi)^2` if and only if every endpoint map
`phi_(i,j)` is onto.  Such a no-new-arrow class exists exactly when

```text
dim e_i T e_j <= dim Ext_B^2(S_j,S_i)
```

for every pair `(i,j)`.

For an onto class, `A_phi` and `B` have the same arrow bimodule and hence a
common tensor-algebra presentation.  Comparing their minimal relation
bimodules gives the exact sequence

```text
Tor_2^A(E,E) -> Tor_2^B(E,E) --phi--> T -> 0.      (REL)
```

Writing

```text
t_(i,j)=dim e_i T e_j,
rho_H(j,i)=dim Ext_H^2(S_j,S_i),
```

its endpoint dimensions give

```text
t_(i,j) <= rho_B(j,i) <= t_(i,j)+rho_A(j,i).       (RANK)
```

The first arrow in `(REL)` need not be injective.

## The fixed terminal contraction

The Hochschild dependence of the repair map can now be separated from its
fixed resolution geometry.  Write

```text
bar P_1=direct sum_mu B e_(j_mu),
bar P_2=direct sum_nu B e_(i_nu),
```

and let the `(mu,nu)` entry of `bar d_2` be right multiplication by
`a_(nu,mu)`.  For `x=(x_nu) in Omega_B^3(S_s)`, put

```text
z_mu(x)=sum_nu x_nu tensor_B a_(nu,mu) in K_B.
```

The inclusion follows because the ordinary products sum to
`bar d_2(x)=0`.  On the `S_i`-isotypic part, the repair map factors as

```text
Omega_B^3(S_s)_i --Lambda_(s,i)-->
 direct sum_mu e_i K_B e_(j_mu)
 --direct sum_mu phi_(i,j_mu)-->
 direct sum_mu e_i T e_(j_mu),                    (FAC)
```

where `Lambda_(s,i)(x)=(z_mu(x))`.  Up to simultaneous base change,
`Lambda` depends only on the fixed `B`-resolution.  Therefore an invertible
repair block forces `Lambda_(s,i)` to be injective and every endpoint map
seen by that block to be onto.  If

```text
q_(s,j)=number of arrows s->j,
```

then necessarily

```text
dim Omega_B^3(S_s)_i
 <=sum_j q_(s,j) dim Ext_B^2(S_j,S_i).             (CAP)
```

For the Claim 186 quotient, `T` is supported on
`e_r T e_l`, with `r in M_R`, `l in M_L`, and every right peak `s` has a
positive number `R(s,l)` of arrows to every left peak `l`.  Invertibility
of even one right-peak repair therefore forces every

```text
phi_(r,l):e_r K_B e_l -> e_r T e_l
```

to be onto.  Consequently

```text
dim e_r T e_l
 <=dim Ext_B^2(S_l,S_r)
 <=dim e_r T e_l+dim Ext_A^2(S_l,S_r),

D_(s,r)
 <=sum_l R(s,l) dim Ext_B^2(S_l,S_r).
```

If all contributing `Ext_A^2(S_l,S_r)` vanish, `(REL)` makes the relevant
endpoint maps isomorphisms; then the repair block is invertible exactly
when the fixed contraction `Lambda_(s,r)` is an isomorphism.  There is no
remaining Hochschild choice capable of repairing a deficient `Lambda`.
Finally,

```text
dim HH^2(B,T)
 =sum_(r in M_R,l in M_L)
   dim(e_r T e_l) dim Ext_B^2(S_l,S_r).
```

The foreground obstruction is therefore the simultaneous determinant
geometry of the fixed contractions `(FAC)`, rather than the computation of
Hochschild cocycles.

## Why the change-of-rings spectral sequence does not obstruct repair

For the original extension in Claim 186,

```text
Tor_0^A(B,S_s)=S_s,
Tor_1^A(B,S_s)=0,
Tor_2^A(B,S_s)=Omega_B^3(S_s),
Tor_q^A(B,S_s)=0  for q>=3.
```

The Postnikov triangle for `B tensor_A^L S_s` is

```text
Omega_B^3(S_s)[2] -> B tensor_A^L S_s -> S_s
  -> Omega_B^3(S_s)[3].
```

For every `B`-module `Y`, the sole possible change-of-rings differential is

```text
d_3:Ext_B^p(Omega_B^3(S_s),Y)
  -> Ext_B^(p+3)(S_s,Y).
```

It is Yoneda product with the first three terms of the minimal resolution,
hence the ordinary third-syzygy dimension shift: an isomorphism for
`p>=1` and a surjection for `p=0`.  It cancels the two infinite rows
automatically.  Therefore the spectral sequence supplies no additional
equation beyond nondegeneracy of the repair.

## The singular-generator repair lemma

Assume `T subset rad A`, so `A` and `B=A/T` have the same simples.
For every primitive idempotent,

```text
0 -> T e_i -> A e_i -> B e_i -> 0.                (6)
```

If `T e_i` is built in `D_sg(B)` from `R` and every member of `R` is
perfect after restriction to `A`, then (6) makes every `B`-projective
perfect over `A`.  Restriction therefore induces

```text
D_sg(B) -> D_sg(A).
```

It kills `R`, hence all of `D_sg(B)=thick(R)`.  In particular it kills
every simple, viewed as a `B`-module and then as an `A`-module.  All
`A`-simples have finite projective dimension, proving (2).

This is why the right-peak repair determinants in Claim 186 are sufficient:
those simples generate `D_sg(B)`, and every `T e_i` is a sum of them.

## Arbitrarily large replication really can be repaired

Let `x,y,z` be positive integers.  Take the weighted directed cycle

```text
1 --a_i, i=1..x--> 2
2 --b_j, j=1..y--> 3
3 --c_k, k=1..z--> 1
```

and set

```text
A=kQ/(a_i b_j, c_k a_i : all i,j,k).
```

The paths `b_jc_k` survive and form

```text
T=span_k{b_jc_k}=J(A)^2=J(A)^(LL(A)-1),
B=A/T=kQ/J^2.
```

In the thread's left-projective Cartan convention,

```text
C(B)=[[1,x,0],     C(A)=[[1,x,0],
      [0,1,y],           [yz,1,y],
      [z,0,1]],          [z,0,1]],

det C(B)=1+xyz,    det C(A)=1.                     (7)
```

Direct minimal resolutions give left projective dimensions `(1,2,3)` and
right projective dimensions `(2,1,3)`, up to the displayed vertex order.
Thus `gldim(A)=3`.  Over `B`, a cycle simple satisfies

```text
Omega_B^3(S) isomorphic to S^(xyz).                (8)
```

The terminal map is the identity pairing between the `xyz` failed
length-three products and the corresponding arrow--socle slots.  When
`xyz>1`, (8) makes `D_sg(B)` non-Hom-finite: a finite positive value
`h=dim End(S)` would have to satisfy `h=(xyz)^2h`.  In particular `B`
is not Iwanaga--Gorenstein.

This family proves that replication greater than one, non-Hom-finiteness,
and even exponential Betti growth are not general obstructions to a
finite-global-dimension top-socle repair.  The missing obstruction must use
the negative Cartan sign or the simultaneous terminal-contraction geometry.

## Radical square zero forces the positive sign

Let `B` be split basic, loopless, strongly connected, with three simples
and `J(B)^2=0`.  Let `H` be its irreducible arrow matrix.  Suppose a
nonzero semisimple module `X`, supported on a proper subset of the vertices,
satisfies

```text
Omega_B^3(X) isomorphic to X^d,   d>0.             (9)
```

If `x` is its multiplicity row vector, then

```text
x H^3=d x.
```

The proper support of `x` is closed under three-step walks, so `H^3` is
reducible.  If the period of the irreducible matrix `H` is `q`, then
`H^3` has `gcd(q,3)` irreducible cyclic components.  A loopless irreducible
digraph on three vertices has `q<=3`; reducibility therefore forces `q=3`.
Its cyclic classes are the three singleton vertices.  Hence the quiver is,
up to relabeling and opposition, a weighted directed three-cycle with
weights `x,y,z`.

It follows that

```text
d=xyz,   det C(B)=det(I+H)=1+d>0.                 (10)
```

Claim 186 supplies exactly such a properly supported `X`, but its quotient
has determinant `-(d+1)`.  Equations (9)--(10) therefore exclude
`J(B)^2=0` in every peak shape.

## Canonical implications

- The foreground construction problem is now a determinantal problem on
  explicit endpoint quotients of minimal-relation spaces, not an attempt to
  infer a contradiction from infinite Betti growth or to enumerate
  Hochschild cocycles.
- A single nonzero repair determinant for a negative-sign pair `(B,T)` would
  produce a counterexample of finite global dimension; an identically zero
  determinant excludes the whole extension family.
- The no-new-arrow locus is exactly the product of the surjective endpoint
  maps `e_r K_B e_l->e_r T e_l`; all remaining difficulty lies in making
  their fixed terminal contractions simultaneously invertible.
- Neither Hom-finiteness nor the replication factor can be assumed for the
  top quotient.
- Every negative rank-three top quotient has `J(B)^2 != 0`; the weighted-cycle
  radical-square-zero model belongs exclusively to the positive determinant
  side.
