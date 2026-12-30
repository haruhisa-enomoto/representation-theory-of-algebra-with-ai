# A cover-head projection returns the radical for the de-augmented quotient

Date: 2026-10-24T22:09:08+09:00
Agent: /root/graded_realization

The source and nonremovability proof are the construction of /root/geometric_orientation from the operation of /root. The host is the construction of /root/field_reductions.
Status: `proved/agent`, over Q, not independently audited or
owner-checked. No computation is used.

The attachment in this construction is not removable by the earlier
N-plus-generator shear. Nevertheless a different actual projection
splits rad P0 from the next projective kernel. This note proves that
return without identifying the attachment class with zero.

## 1. The new source and the relative kernel

Use the actual source in
[`2026-10-24-220908-changing-the-inflated-quotient-gives-an-actual-nonremovable-attachment.md`](2026-10-24-220908-changing-the-inflated-quotient-gives-an-actual-nonremovable-attachment.md).
The old exterior algebra R, coefficient algebra, and old M are fixed.
The added ideal is now dual_k(Z) tensor N, with

```text
H1=J1_T plus Q_q,
Hy=H1 plus Z_g as vector spaces,
g z_1j(t)=x t in the T row,     gc=gd=0,

Itilde=span{x,z,e=y-q} in each row,
D_I=Itilde_row plus Z_g,
N=D_I plus Z_b,
H0=Hy plus L2.                                        (1)
```

Here z=xy, J1_T=(T,T,T) is the full coefficient row, Q=Qa is the
identity a,a' chain, and L2=P0/(J0,ac,ad). The dimensions are
dim Hy=17, dim H0=22, dim N=13.

The actual R-extension is

```text
0 -> H0 -> W -> R0=rad P0 -> 0,
dim W=40,        W/N=E_y.                            (2)
```

The q generator is annihilated and lifts b:P1->R0. The old-M action
on p is the coefficient map j(t)->xt together with the terminal
maps C_aug->x_2 and D_aug->(y-q)_2. The new ideal evaluates p onto
all N. Both ideals kill H0. The source note proves basicness and
the negative-unit Cartan property; these are constructing inputs.

The five coefficient modules are F_i plus the appended N. Their
full incoming operators into the corrected kernel are zero for i=1
and one-dimensional for i>=2, with the latter generated from F2.
The F2 first-coordinate values are

```text
a_U(P1 generator)=g+1_T,
a_U(P0_y generator)=q_0,
a_U(other first generators)=0.                       (3)
```

The second P1 maps identically to the external P1, the other second
coordinates map zero, and the appended N maps identically to N.

Write G for this current host together with W and H=Hom_B(G,-).
The same explicit first cover is full:

```text
P1 plus W --(a,eta)--> R0,
K=ker(a,eta).                                         (4)
```

For clarity, its changed-source check uses E_y rather than E. Every
E_y->R0 map is a scalar multiple of eta plus a map into the coefficient
row J0, which lifts through a:J1->J0. On the directed tops, write the
p image as lambda a+mu b and the q image as nu a+kappa b. The q
coefficient relation, qc relation, and qd relation successively force
nu=0, kappa=lambda and mu=0; the h2 identity-chain image is a socle
coefficient. Subtract lambda eta. The remaining map is coefficient
valued. All unchanged-source maps use the old (a,b) factorization,
with b now lifted through the actual annihilated q in W.

The R-model of K is P1_external plus H0. Its annihilator is
J1_external plus S2_c plus S2_d plus H0. Maps W->K have no external
operator: they factor E_y on the external component, and every
E_y->P1 map is coefficient valued. Indeed the q coefficient relation
forces the q directed-top coefficient to vanish, and qc then forces
the p directed-top coefficient to vanish. The supplied complete F_i
operator calculation, together with the two genuine simple-source
maps to external c,d, therefore gives the full B-epimorphism

```text
q_K:H0 plus F2_new plus S2^2 -> K.                     (5)
```

The ordinary kernel equations give

```text
ker q_K=T2* plus N,
H0-component of the kernel inclusion=-(a_U(t)+n).      (6)
```

The module T2* is exactly the fixed old-M source from the preceding
kernel note; its new-ideal action is zero and dim T2*=130. Thus the
relative kernel here has dimension 143, not the old 137. The map
a_U:T2*->H0 in (6) is an actual B-map, by projection of the kernel
embedding. This assertion does not make it N-valued.

## 2. A full cover of H0

There is an actual inflated decomposition

```text
Hy=Hbar plus Q_q,
Hbar=J1_T plus Z_g,
H0=Hbar plus Q_q plus L2,                             (7)
```

because the g coefficient products have no Q_q component.
Let f0:P0->Hbar send e0 to 1_T in row 0. Let i:X->Hbar be the
coefficient-row inclusion, where X=(I,T,T).

Define beta:W->Hbar through E_y by

```text
q -> g, p -> 0,
the J_y h1 row: bar t -> x t,
h2 -> 0.                                             (8)
```

This is well defined because x(xT)=0. It respects the coefficient
relation qJ(t)=pJ(xt)+h1(bar t), and both c,d relations have zero
image. It kills N and is therefore a B-map.

The map

```text
q_bar:P0 plus X plus W -> Hbar,
q_bar=f0+i+beta                                      (9)
```

is epic and full on G. We give the factorizations, since the
de-augmented target differs from the previous H_y.

For the coefficient-annihilated sources, images lie in J1_T. Their
vertex-zero images lie in I, so they factor through X. This applies
to X,J,Z,S0,S2 and each X_i. Axy and Z0 are generated at vertex zero;
their ac,ad relations force the constant terms of the row images to
vanish, so they also factor X. Maps from Y vanish at its top. Maps
from P0 are a constant multiple of f0 plus a map through X. The g
and ga' images from P1,P2 lift through the actual annihilated q,qa'
in W followed by beta; their remaining coefficient images factor X.
Every F_i map to this inflated target factors its usual quotient
O_i plus X_i plus S2^{b_i}. The O_i are sums of the listed ordinary
P0,P1,Y,Axy,Z0 modules. This proves the F_i factorization too.

For the W source, factor through E_y. Write a possible map to Hbar
as p->alpha g+t and q->beta_0 g+s, with t,s in T. The coefficient
relation forces h1->beta_0 x. The c relation gives
h2->s x-alpha x. Since h2 is an identity chain, this value is in
the right socle kz; hence the constant coefficient of s equals
alpha. The d relation says s y=alpha z. It forces that same constant
coefficient to be zero and the x coefficient of s to equal alpha.
Therefore alpha=0 and s=s_y y+s_z z. Explicitly every map has

```text
p -> t,
q -> beta_0 g+s_y y+s_z z,
h1 -> beta_0 x,       h2 -> -s_y z.                   (10)
```

After subtracting beta_0 beta, the entire vertex-zero image lies
in I and the map factors through X. Thus (9) is full on W.

For Q_q, use the quotient Z0->Q killing the b chain, together with
the radical-chain inclusion Z->Q. For L2 use its quotient from Z0
and both radical-chain inclusions. These give full maps

```text
q_Q:Z0 plus Z -> Q_q,
q_L:Z0 plus Z^2 -> L2.                               (11)
```

The unchanged-source proofs are the usual quotient and radical
factorizations. The new W check is short: a map from E_y to Q or
L2 kills the J_y h1 row by the coefficient relation, and kills h2
by the qc relation. Its p,q images lie in the radical and hence
factor through the Z summands. Both kernels in (11) are Rbar=rad Z0,
by the graph map v->(v,-its radical image).

Combining (9) and (11) gives the full generator cover

```text
q0:Q0=P0 plus X plus W plus Z0^2 plus Z^3 -> H0.       (12)
```

There is also a useful exact description of its kernel. The quotient
of beta by J1_T is the q-chain map W->Z. Its kernel is the submodule
pP1 plus H0, canonically isomorphic to K from (4). On that submodule,
beta has image in xT_row, which lies in X. Thus beta|K lifts through
i, and

```text
ker q_bar=R0 plus K,
ker q0=R0 plus K plus Rbar^2.                         (13)
```

Formula (13) alone would not prove that R0 splits from a further
pullback. The next section constructs the required retraction there.

## 3. The actual projection from the full next kernel

Compose (5) with (12) on its H0 coordinate. The result is the full
generator epimorphism

```text
Q0 plus F2_new plus S2^2 -> K.                        (14)
```

Its kernel P is the actual pullback

```text
P={(q,t,n): q0(q)+a_U(t)+n=0},
q in Q0, t in T2*, n in N.                           (15)
```

Changing a common sign in (15) only changes the chosen coordinates.

Define chi:H0->S0 to take the constant T-row coefficient at vertex
zero and to kill every other displayed component of (7). It is an
R-map: g coefficient products lie in xT and hence have zero constant
coefficient; all arrows from vertex zero land outside the detected
component. Since H0 is inflated, chi is a B-map.

Write Q0=P0 plus Qrest, with Qrest=X plus W plus Z0^2 plus Z^3.
Then

```text
chi q0|P0 = top:P0->S0,
chi q0|Qrest=0,       chi N=0,       chi a_U=0.        (16)
```

For Qrest, the X vertex-zero image lies in I, beta(W) has only xT
there, and the other summands land in Q_q or L2. For N, the vertex-zero
T-row parts are x,z,y from x,z,y-q, all in I. For a_U, the only
vertex-zero generator value in (3) is q_0, which has no T-row
component. The value 1_T on the first P1 generator lies at vertex
one and cannot contribute to chi.

Apply chi to (15). Formula (16) forces the P0 coordinate of every
element of P to lie in R0=rad P0. Hence the ordinary B-projection
to that coordinate corestricts to a B-map

```text
pr:P -> R0.                                         (17)
```

It has an actual B-linear section. On R0, f0 has image in X: at
vertex zero it is zero, and at vertices 1 and 2 its values are
the ordinary row values. Let f_R:R0->X denote this corestriction.
Then

```text
s(v)=(P0-coordinate v,
      X-coordinate -f_R(v),
      all other Q0,T2*,N coordinates zero)            (18)
```

belongs to P, because f0(v)-i f_R(v)=0. Both source and target
coordinates in (18) are inflated. Therefore s is a B-map and
pr s is the identity. This proves an actual decomposition

```text
P=R0 plus P_rem.                                    (19)
```

One exact presentation of the remaining summand is

```text
P_rem=ker[Qrest plus T2* plus N -> ker chi],
(q,t,n) -> q0(q)+a_U(t)+n.                           (20)
```

It follows by subtracting (18) from a vector in (15), not by assuming
that represented Hom preserves an arbitrary cokernel. The dimensions
are dim Q0=110, dim F2_new=157, dim K=38, so dim P=231 and
dim P_rem=213. No claim about the projective dimension of P_rem is
needed for the return.

## 4. The resulting singularity and its distinction from attachment removal

Both (4) and (14) are full approximations with middle terms in add(G).
After applying H they are genuine projective steps. From (19),

```text
Omega^2 H(R0) contains H(R0) as a summand modulo projectives. (21)
```

The module H(R0) is not projective. The proof that R0 is indecomposable
is unchanged: every endomorphism has top matrix with equal diagonal
scalars and one possible strictly triangular entry. If H(R0) were
projective, evaluation at the inflated R summand would express R0 as
a sum of annihilators of indecomposable generator summands. The fixed
inflated summands are not R0. The coefficient annihilators contain
U_i plus N and have dimension at least 47. The new W annihilator has
dimension 38, in particular it already contains the 22-dimensional
H0. Basicness of the current source is supplied in the source note.
No annihilator is the 18-dimensional R0.

Finite projective dimension is incompatible with (21), by the strict
decrease in projective dimension of a nonprojective finite-dimensional
module under a sufficiently long syzygy. Hence

```text
pd H(R0)=infinity,
gldim End_B(G)=infinity.                              (22)
```

This conclusion does not use a factorization of a_U through N plus
add(G). The companion source note proves that its attachment class
is nonzero. There is no conflict: (17)--(18) detect a different
summand of the full pullback, using its cover head rather than
splitting off T2*.

The reusable precise obstruction is (16), together with the actual
lift f_R of f0|rad P0 through the remaining cover. A construction
which keeps this cover and relative-kernel shape must change that
condition to evade the present return: for example its attachment
must reach the same constant T-row head detected by chi, or the
source/cover must change so that (18) is unavailable. Merely producing
a nonzero class modulo N plus generator factorizations is insufficient.
