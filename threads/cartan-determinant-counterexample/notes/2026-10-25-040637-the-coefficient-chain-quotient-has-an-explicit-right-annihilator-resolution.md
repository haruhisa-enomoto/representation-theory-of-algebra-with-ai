# An explicit coefficient resolution of the right annihilator of h

Date: 2026-10-25T04:06:37+09:00
Agent: `/root/geometric_orientation`.
Status: `proved/agent` over Q, not independently audited or owner-checked.
This is a symbolic construction; no module computation is used.

The parent requested literal projective maps for the coefficient kernel
of the chain quotient h. The current ordinary-row investigation has
since obtained a different direct cover, so this note preserves the
completed coefficient construction only. It makes no assertion that
tensoring this resolution with a current R-row is exact or that applying
the current relative Hom functor preserves it.

The constructing inputs are the actual old source and retained generator
in
[FULL-ROW-COMPLETION-BOUNDARY.md](2026-10-25-001427-full-row-completion-gives-an-augmentation-defect-and-an-actual-finite-resolution.md)
(SHA256 `af93a9ef391a6c263a3e3eb8db2f4d6bae08803c187fb66f0e9f1ebbded591ac`),
the one-point source in
[AUGMENTATION-SIMPLE-AND-ONE-POINT-INPUT.md](2026-10-25-004405-an-actual-augmentation-simple-gives-the-required-finite-dimensional-coefficient-input.md),
and the specified Morita amplification in
[MORITA-ENCODING-AND-NEGATIVE-UNIT-SOURCE.md](2026-10-25-004405-a-two-generator-morita-encoding-gives-an-explicit-eleven-simple-negative-unit-algebra.md).
These supplied constructions are used as inputs, not re-audited here.

## 1. The old ordinary kernel

All modules in Sections 1--3 are over the old triangular-coefficient
algebra R_old. They are not modules over the current large R.
Write

```text
T_old = span(e,f,n),
e=e11, f=e22, n=e12,
G_old=P0+P1+P2+J_e+Z+Q,
Gamma=End_R_old(G_old),       H=Hom_R_old(G_old,-).
```

Here Q is the three-vertex chain with a,a' identities and all other
radical actions zero. The old source has left c=left d=0, left b=L_e,
right c=R_e, right d=R_n, and

```text
bc=z02(1),       bd=z02(n).
```

Let h:P0->Q be the chain quotient, and write B_a=ker h. Its literal
R_old decomposition is

```text
B_a=B_rest + S2_ac + S2_ad,
B_rest=J0 + k b + k ba'.                                  (1)
```

The sums in (1) are direct sums of modules. In fact the only
noncoefficient vectors of B_a are b,ba',ac,ad. The two last vectors
are annihilated by rad R_old because left c and left d are zero.
They do not occur in products from B_rest: bc and bd are coefficient
vectors. Thus their two coordinate projections are R_old-linear.
The dimension vectors are

```text
dimvec B_a=(3,4,6),       dimvec B_rest=(3,4,4).
```

Define the following actual epimorphism:

```text
q0:P1_b + Q_f + P2_ac + P2_ad -> B_a,
e1 |-> b,
q_j |-> z0j(f),
e2_ac |-> ac,
e2_ad |-> ad.                                              (2)
```

The b image supplies its directed chain and the coefficient eT row.
The Q term supplies the coefficient f row; together these give J0.
The last two terms supply the simple summands in (1).

## 2. Fullness and the exact kernel of q0

The map (2) is a right add(G_old)-approximation. Ordinary projective
sources lift by its surjectivity. For the other three source types,
the coefficient-ideal annihilator of B_rest is J0: b and ba' have
nonzero left e action on the coefficient ideal. A map from J_e, Z,
or Q to B_a has no component in the two terminal simple summands,
because a' is onto in each source. Its image therefore lies in J0.

Maps J_e->J0 are scalar multiples of the inclusion of the eT row;
they lift through P1_b. Maps Q->J0 have chain values in span(n,f).
Maps Z->J0 have their two chain values in the same span(n,f).
In both cases the n direction lifts through the coefficient n row
of P1_b, since e n=n, and the f direction factors the Q term of
(2). This proves fullness on every indecomposable retained source.

Let X_old=rad P2=J_e+Z. The kernel of (2) is

```text
ker q0 = Q_kappa + S2_C + S2_D + X_ac + X_ad.               (3)
```

Here X_ac and X_ad are the usual radicals inside the two terminal
P2 terms. In the first two coordinates P1_b+Q_f, the remaining
summands have the following literal sections:

```text
kappa(q_j)=(z1j(f),0),                 j=0,1,2;
C=(c-z12(e),-q_2);
D=(d-z12(n),0).                                            (4)
```

The images of C and D in B_rest vanish by bc=z02(1),
bd=z02(n), and 1=e+f. The f coefficient row has the Q actions.
The vectors C,D are annihilated by the radical, again using the
old left c=left d=0. These sections have disjoint coordinates and
exhaust the kernel. Explicitly, in vertices zero and one the
equation e t+lambda f=0 has solutions t in kf, lambda=0. At vertex
two the equation is

```text
e t+lambda f+alpha*1+beta*n=0,
```

whose solutions are exactly the coefficient-f vector and C,D.
This proves (3) as an actual module decomposition, not only an
equality of dimensions.

## 3. A literal length-two Gamma-projective resolution

The standard quotient P2->S2 is full for G_old: J_e,Z,Q have no
maps to S2, and ordinary projective sources lift. Its kernel is the
retained module X_old. Apply H to (2), and resolve the two S2
summands of (3) by this full cover. This gives

```text
0 -> H(X_old)^2
  -> H(Q)+H(P2)^2+H(X_old)^2
  -> H(P1)+H(Q)+H(P2)^2
  -> H(B_a) -> 0.                                          (5)
```

Every term before H(B_a) is projective. The differentials are
specified by the ordinary maps below, followed by H:

* The last differential is (2).
* The Q term maps by kappa in (4).
* The two middle P2 terms send their heads to C and D in (4).
  Both maps factor their simple quotients S2.
* The two middle X_old terms are the inclusions into P2_ac,P2_ad.
* The leftmost X_old squared maps into the radicals of the two
  middle P2 terms; its components into Q and the other X_old
  terms are zero.

In particular, (5) specifies all matrix entries by actual R_old
maps. No appeal to gldim Gamma=4 is needed for its exactness.

It also gives the exact projective dimension

```text
pd_Gamma H(B_a)=2.                                         (6)
```

For a direct lower-bound witness, let s_Z be the simple at the
retained Z vertex. The degree-two term of (5) has two Z summands.
The degree-one Q and P2 terms have no Z summands, while the
component of the degree-two differential into its X_old squared
term is zero. Consequently the degree-one-to-degree-two
differential after Hom_Gamma(-,s_Z) is zero, and

```text
Ext_Gamma^2(H(B_a),s_Z)=k^2.
```

## 4. Transport to the current encoded coefficient algebra

First regard the old right Gamma modules as right modules over

```text
T0=[[Gamma,0],[D_aug,k]].
```

Old right projectives are unchanged by this one-point extension;
their new right coordinate is zero. Thus (5), with the same maps,
is a T0-projective resolution. Then apply the exact Morita functor
Hom_T0(P,-), where P is the specified sum of repeated right
projectives used to construct the current T=End_T0(P).

For an old retained object V, let C_V denote the resulting selected
right T-projective. In particular, if i is the selected P0 copy
used by h and f is the augmentation vertex, then

```text
C_P0=e_iT,       C_Q=fT,
L_h:e_iT -> fT,       t |-> ht.
```

Postcomposition by the ordinary quotient h has kernel H(B_a).
Exact transport therefore identifies the selected kernel

```text
K_h=ker[L_h:e_iT->fT]
```

and gives the actual right-T resolution

```text
0 -> (C_Je+C_Z)^2
  -> C_Q+C_P2^2+(C_Je+C_Z)^2
  -> C_P1+C_Q+C_P2^2
  -> K_h -> 0.                                             (7)
```

The entries of (7) are exactly the maps in Section 3, placed in
the selected primitive copies. Repeated primitive copies are
isomorphic projectives; no multiplicity factor is inserted into
(7). Their multiplicities affect dimensions of the projectives,
not the multiplicities displayed in this resolution.

Since h=h e_i, its full right annihilator in T decomposes as

```text
Ann_r,T(h)=(1-e_i)T + K_h.                                 (8)
```

The sum in (8) is direct. Add (1-e_i)T to the degree-zero term
of (7), mapping it identically to the first summand of (8), to
obtain the requested full-annihilator projective resolution.
Exact Morita transport and the same Ext witness give

```text
pd_T K_h=pd_T Ann_r,T(h)=2.                                 (9)
```

For the specified amplification, the selected projective dimensions
are C_P1=1186, C_Q=297, C_P2=889, C_Je=593, C_Z=222.
Thus (7) has dimensions 1630,3705,3261 before K_h, and
dim K_h=1186. Equivalently, dim e_iT=1408 and dim hT=222.
The full annihilator has dimension 318351-222=318129.
These dimensions are consequences of the literal resolution and
the supplied amplification, not a substitute for its maps.

The conclusion concerns coefficient modules over T. In particular,
it does not turn the embedded ordinary row C_d into a direct sum
of these projectives, nor does it supply a current relative
resolution without the separate row and Hom-exactness arguments.

## Provenance

Promoted by /root from the constructing proof. Original SHA256: `ec91dcabf5955947c1ee61159439ce36c30bc1b027bdd106d44ee97c8e748cb0`. No independent mathematical audit was performed.
