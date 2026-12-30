# Every equal-first-row kernel in the specified exterior compiler is singular

Date: 2026-10-24T18:06:50+09:00
Agent: /root and /root/graded_realization

Constructing proof: `/root` and
`/root/graded_realization`, using the source-core and regular-return
construction of `/root/field_reductions` and the Hom compiler of
`/root/geometric_orientation`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No module-family search is used.

This theorem allows every ambient multiplicity m>=1 and every vector
subspace L of T^m. It concerns the specified exterior relative-evaluation
construction, with the same five coefficient objects and inflated image
Z. It does not concern arbitrary relative evaluation algebras or arbitrary
three-row submodules of J1^m.

The actual Hom/basicness formula is the constructing input in
[`2026-10-24-180650-evaluation-through-an-actual-quotient-of-p1.md`](2026-10-24-180650-evaluation-through-an-actual-quotient-of-p1.md)
and its simultaneous-source extension in
[`2026-10-24-180650-source-returns-extension-ranks-and-the-full-row-coupling-boundary.md`](2026-10-24-180650-source-returns-extension-ranks-and-the-full-row-coupling-boundary.md).
The core Hom counts, ambient splitting, and regular-core return are
proved by `/root/field_reductions` in
[`2026-10-24-180650-equal-first-rows-the-coefficient-core-and-the-regular-core-return.md`](2026-10-24-180650-equal-first-rows-the-coefficient-core-and-the-regular-core-return.md).
Those supplied results are used with their provenance rather than
independently audited here. The single-socle-core dichotomy below is
the joint root/graded construction.

## 1. The unrestricted equal-row family and its conclusion

Let

```text
k=Q,       T=k<x,y>/(x^2,y^2,xy+yx),
m>=1,      L<=T^m a k-vector subspace,
C=L+Lx+Ly.
```

Inside the coefficient rows J1^m of the fixed ordinary source R=R_(T,y),
define K by

```text
K e0=K e1=L,       K e2=C,
a:identity,       b:zero,       a':inclusion,
c:right multiplication by x,    d:right multiplication by y.
```

The coefficient ideal of R annihilates K. This is an actual submodule
of J1^m and hence of rad(P1^m).

Use V=S tensor_k P1^m, D=S tensor_k(P1^m/K), the fixed target
K'<=U', and the full evaluation bimodule Hom_S(D,K'). Use exactly
the coefficient modules S/J, S/J^2, S/J^3, S, T and the inflated
image Z=rad(P0/aP1). The resulting generator is

```text
G_K=R_inflated direct_sum E1 direct_sum ... direct_sum E5
    direct_sum Z,
Lambda_K=End_B(G_K),       H=Hom_B(G_K,-).
```

The Hom compiler proves that this is an actual basic nine-object
list for every L,m, including L=0. The conclusion is

```text
gldim Lambda_K=infinity for every m>=1 and every L<=T^m.        (1)
```

The proof first restricts the only possible Cartan-unit cases, then
constructs their returned-module cycles.

## 2. The only possible unit cases

Let N_c be the largest right-T submodule of T^m contained in L:

```text
N_c={v in L : vT<=L}.
```

Write h=dim N_c, s=dim soc N_c, and let a be the rank of its
augmentation image in k^m. The core note proves the actual Hom
counts

```text
q(K)=(s,h-a,h,h,h)^tr,       gamma(K)=s.            (2)
```

Here delta(K)=dim K e1-dim K e0=0, so q and gamma are the
ordinary Hom dimensions from X_i and Z. The exact determinant
functional in the compatibility note gives

```text
det Cartan Lambda_K=2-Phi(K),
Phi(K)=7h-21a-4s.                                 (3)
```

The core note also constructs an ambient T-basis change splitting

```text
N_c=T^a direct_sum N0,       N0<=rad(T)^(m-a).
```

Set n0=dim N0 and t0=dim soc N0. Then h=4a+n0 and s=a+t0,
so

```text
Phi(K)=3(a+t0)+7(n0-t0).                          (4)
```

All terms on the right are nonnegative integers. In particular
Phi cannot equal 1. Thus determinant +1 never occurs. The only
remaining Cartan-unit case has Phi=3, which forces precisely
one of

```text
N_c is one ambient copy of T;                     (5a)
N_c is one simple socle k xi.                     (5b)
```

Every other case has nonunit Cartan determinant and therefore
infinite global dimension. This includes L=0, whose determinant
is 2. It remains to prove singularity in (5a) and (5b).

## 3. The common first returned module

For every member of the family, put S_old=H(S2). Each coefficient
source has quotient

```text
E_i/E_iM=X_i direct_sum P1^(m n_i).
```

Neither this quotient nor Z maps to S2. Thus S_old is the
nonprojective old vertex-2 simple, and H(P2)->S_old is its
projective cover, with kernel H(X).

The full approximation E_T direct_sum Z->X is unchanged at
the source-quotient level. The single coefficient intertwiner
in its kernel is restricted to kxy. Its three remaining V
coordinates give the natural splitting proved in the source-return
note:

```text
Omega^2 S_old contains H(K)^3 stably.              (6)
```

All subsequent assertions use actual approximations to H(K) or
one of its direct summands. No right exactness of H is assumed
without the corresponding sourcewise lifting proof.

## 4. The regular-core case

In case (5a), the ambient T-linear splitting from the core note
gives an actual R-decomposition

```text
K=J1 direct_sum K_rest.                           (7)
```

The same note proves that

```text
E_T direct_sum P0 direct_sum Z -> J1,
(e,p,z) |-> a' rho_T(e_U)+u p+a'j(z)
```

is a full right-add(G_K) approximation. Its scalar intertwiner
again lies in kxy, and the three complementary V coordinates
in its kernel give H(K)^3 as an actual direct summand after H.
Consequently

```text
Omega H(J1) contains H(K)^3 stably.                (8)
```

The module H(J1) is nonprojective. One precise way to see this
is to restrict a hypothetical projective decomposition to the old
inflated R summand. H(E_i) restricts to ann_M(E_i), which contains
U_i and has dimension at least 34, whereas J1 has dimension 12.
Thus no coefficient projective can occur. The dimensions and
dimension vectors of the old projectives and Z then exclude a
sum equal to J1=(4,4,4). This uses the annihilator, not the whole
underlying R-module of E_i.

By (7), H(J1) is a direct summand of H(K). If H(J1) had finite
positive projective dimension, (8) would give H(K) smaller
projective dimension, contradicting that direct summand. Hence
H(J1), and therefore Lambda_K, has infinite projective dimension.

## 5. The simple-core maps and the full approximation of K

Now assume (5b), so the largest right-T submodule of L is kxi,
where xi is a nonzero ambient socle vector. In particular

```text
xi x=xi y=0.
```

Let A_xi denote the R-submodule with kxi at each of the three
vertices, a and a' identities, and b,c,d zero. Let

```text
j_xi:Z->K
```

send its basis at vertices 1 and 2 to xi. Every map X_i->K
factors through this map. Indeed a' is an identity in X_i;
commutation with a',c,d makes its vertex-1 image a right-T
submodule contained in L, hence contained in kxi. The source
coefficient module is cyclic, so the remaining map is the
augmentation functional. Its vertex-0 component is zero, because
a is injective in K and augmentation kills the image of X_i e0.
Similarly Hom_R(Z,K)=k j_xi.

Choose a k-basis l_1,...,l_d of L, where d=dim L. The actual map

```text
f:P0^d direct_sum Z -> K,
e0_j |-> l_j,       Z |-> j_xi(Z)                 (9)
```

is epic: the P0 components generate L at vertices 0 and 1 and
L+Lx+Ly at vertex 2. It is a full right-add(G_K) approximation.
Old projective maps lift through its first summand. The X_i
parts of coefficient-source maps factor through Z as just proved;
the P1^(m n_i) parts lift by projectivity. The remaining source
Z is represented by j_xi itself. Thus H applied to the ordinary
kernel of (9) gives the first projective kernel of H(K), up to
projective summands.

The following two cases exhaust the simple-core situation.

## 6. A nonsplit socle chain gives a direct simple return

Assume xi belongs to Lx+Ly. In the directed terminal-path space

```text
F_term=L tensor_k span{ac,ad} <= (P0^d)e2
```

choose w whose image under f is xi. Such w exists because
f(l tensor ac)=lx and f(l tensor ad)=ly. Then

```text
sigma=(w,-bar ba') in ker f                      (10)
```

is killed by rad R: both ac and ad, and the terminal vector of
Z, are killed by all radical actions.

The vertex-1 directed part of ker f is

```text
(L tensor kb) direct_sum k(-xi tensor a,bar b).
```

Its products have terminal ac/ad projection contained in

```text
F0=xi tensor span{ac,ad}.                         (11)
```

Indeed b times a' produces ba', and b times c,d produces
coefficient-row vectors. The other displayed kernel vector
produces -xi tensor ac and -xi tensor ad. Coefficient-row
products remain coefficient-valued, and all other directed
products lie in the distinct aa' or ba' coordinates. The
vertex-0 kernel is coefficient-valued as well.

Since xi x=xi y=0, the entire space F0 maps to zero under f.
But w maps to the nonzero vector xi, so w is not in F0. Choose
a functional on F_term which vanishes on F0 and takes w to 1.
Composing it with terminal-coordinate projection on ker f,
and setting it to zero at vertices 0 and 1, defines an R-map

```text
p:ker f -> S2.
```

The preceding radical-product calculation proves R-linearity,
and p(sigma)=1. Therefore S2 is an actual direct summand of
ker f. All modules in (9) are inflated, so this splitting
remains literal after applying H. We obtain

```text
Omega H(K) contains S_old stably.                 (12)
```

Together with (6), this yields Omega^3 S_old containing
S_old^3 stably and proves infinite projective dimension.

## 7. A split socle chain gives a two-step return

Assume instead xi is not in Lx+Ly. Choose a linear functional
p2:C->k with p2(xi)=1 and p2(Lx+Ly)=0. Its restriction to L
at vertices 0 and 1 defines an R-map K->A_xi: it commutes
with a and a', and annihilates the c,d images. It retracts
the actual inclusion A_xi->K. Hence

```text
K=A_xi direct_sum K_rest.                         (13)
```

The full approximation of A_xi is

```text
f_A:P0 direct_sum Z -> A_xi,
e0 |-> xi at vertex0,
bar b |-> xi at vertex1,
bar ba' |-> xi at vertex2.                        (14)
```

The same sourcewise argument as for (9) proves fullness: every
X_i map factors through Z, and projective source parts lift
through P0. Its ordinary kernel is rad P0. Explicitly let
delta:rad P0->Z send a to bar b, aa' to bar ba', and b and
the coefficient rows to zero. The map

```text
p |-> (-p,delta(p))
```

identifies rad P0 with ker f_A. The next ordinary map
(a,b):P1^2->rad P0 is also a full G_K approximation. Maps
from X_i and Z into rad P0 have coefficient-row image and
lift through a; the remaining source P1 parts are projective.
Its actual kernel is J1 direct_sum S2^2, as in the supplied
source calculation. Thus

```text
Omega^2 H(A_xi) contains S_old^2 stably.            (15)
```

Equations (6), (13), and (15) give Omega^4 S_old containing
S_old^6 stably. Again the simple has infinite projective
dimension.

## 8. Scope of the conclusion

The regular-core case and both simple-core cases exhaust the
possible Cartan-unit cases identified by (4). Every remaining
L has a nonunit determinant. This proves (1) for all m and L
in the stated equal-first-row family.

The proof is not a claim that every proper coefficient-row
kernel splits, or that the first returned H(K) alone forces
singularity. The simple-core case can be nonsplit, as the
explicit two-copy example shows. Its new return occurs in
the actual P0^dimL direct_sum Z approximation, through the
socle-chain dichotomy constructed above.
