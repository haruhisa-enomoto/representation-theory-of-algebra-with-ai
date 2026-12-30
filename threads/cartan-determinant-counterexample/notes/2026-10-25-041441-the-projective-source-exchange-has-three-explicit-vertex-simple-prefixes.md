# Three vertex-simple prefixes after deleting the inflated P0

Date: 2026-10-25T04:14:41+09:00
Agent: `/root/geometric_orientation`.
The parent selected the deletion of the inflated P0. The full B_a and
B_b approximations are constructing inputs of `/root/field_reductions`.
Status: `proved/agent` over Q, not independently audited or owner-checked.
All maps are symbolic; no computation is used.

This note constructs the actual minimal prefixes at the retained P1,
retained P2, and cyclic object N0. It excludes loops at those three
vertices. It neither resolves all eight vertex simples nor asserts a
global-dimension verdict for this exchanged generator.

## 1. The eight-object source and the input covers

Use the current identity-domain source and the cyclic triple:

```text
0 -> K=B_b -> U --q--> W_m -> 0,
D=A_C,       M=Hom_k(D,K),       B=R semidirect M,
E=U(first)+D(second),       (u,d)theta=(theta(d),0),
N0=N(f at vertex 0),       Nc=N(c),       Nd=N(d),
G8=P1+P2+Z+S2+E+N0+Nc+Nd,
H8=Hom_B(G8,-),       Lambda8=End_B(G8).
```

The parent’s determinant construction selects m=d-3=318348. The
prefixes below hold for every positive m. In particular, they do not
depend on a global-dimension inference from that determinant.

For a chosen nonzero v in D_i, retain the actual presentation

```text
N(v)=P_i+K,
(p,k)theta=(0,theta(vp)),
C_v=ker[P_i->D, p|->vp],
ann_M N(v)=C_v+K,
q_v:N(v)->P_i,       q_v(p,k)=p.                         (1)
```

The source, scalar-localness, and all mutual map constraints are the
constructing inputs in
[CYCLIC-DOMAIN-CUTS-AND-EXACT-MULTI-BORDER.md](2026-10-25-034759-cyclic-domain-cuts-have-an-exact-incidence-corrected-cartan-factor.md).
In particular every E->N(v) map is annihilator-valued, and every map
N(v) to an inflated target factors q_v.

Put Jrest=J_(1-f), R1=rad P1, and X=rad P2. We use

```text
C_c=Jrest+S2_z,
C_d=(I intersect ker L_h, ker L_h, ker L_h),
C_(f,0)=B_a=ker(P0->Qa),
hf=0,
X=Jrest+fX.                                             (2)
```

The last sum is the actual decomposition by left coefficient
idempotents. It implies

```text
Jrest subset C_c,       fX subset C_d.                   (3)
```

Let n=m+1, and denote by

```text
Theta_A:E^n -> A,
C=ker_B Theta_A                                          (4)
```

the supplied full minimal attached-row cover. The symbol C in this
note always means this actual B-kernel. If C_A denotes the kernel
of its restriction U^n->A, then

```text
C|R = C_A(first)+D^n(second),
```

with the inherited evaluation action. It is not replaced by C_A.

The field agent’s full B_a cover is

```text
F_a=(b,iota Theta_A):P1+E^n -> B_a,
ker_B F_a = C+A.                                       (5)
```

Its exact overlap, lift, and direct-sum maps are supplied in
[FULL-BA-COVER-AND-SPLIT-KERNEL.md](2026-10-25-040637-the-path-chain-kernel-has-a-full-cover-with-a-literal-split-kernel.md).
It remains full after deleting P0 because its source remains retained;
right minimality is a property of this same source map.

The other input is

```text
F_b=(a_N,b_N,s):P1^2+S2 -> K,
ker F_b=Jrest+A.                                        (6)
```

The graph embedding of this kernel is constructed in
[FULL-BB-COVER-AND-ATTACHED-ROW-KERNEL.md](2026-10-25-032359-the-current-first-action-kernel-has-a-full-attached-row-cover.md).
It is full also on the three cyclic sources: their maps into inflated
K factor their ordinary P_i quotients, and the ordinary epimorphism
in (6) lifts every P_i map. Thus (6) is still full for G8. Its right
minimality is unchanged.

## 2. The retained P1 vertex

The complete directed maps W_m->R1 are

```text
ell_i: tower head i |-> a'-c,       1<=i<=m,
d_i:   tower head i |-> d,          1<=i<=m,
j_A:   W_m -> A -> R1.
```

Each ell_i and d_i is the actual zero-Q_A extension along the tower
pushout. Composing with q on first U and putting zero on second D
gives the full minimal map

```text
Theta_1:E^t -> R1,       t=2m+1.                         (7)
```

Its construction for the identity-domain source is in
[IDENTITY-DOMAIN-RADICAL-COVER-AND-KERNEL-PRESENTATION.md](2026-10-25-032359-the-identity-domain-radical-has-an-explicit-coupled-kernel.md).
We use that completed map, not the older 2m+3 map whose second
source contained an additional T_z.

Map (7) is full for G8. The old retained sources were already
covered. A map N(v)->R1 factors q_v and an ordinary map P_i->R1.
The supplied ordinary-projective lifting property of (7) lifts this
last map into E^t, so its composition with q_v is the required
cyclic-source lift. This argument works for i=0 even though P0
is no longer retained: the factorization is a pair of actual
B-maps, not a claim that H8(P0) is projective. Right minimality
of (7) is unchanged, since End_B(E^t) and the component maps are
unchanged.

Every nonisomorphism from a G8 summand to P1 has image in R1.
For E this follows from its quotient W_m+D, which has no S1 top.
For the cyclic objects their ordinary quotient has top S0 or S2,
so again its map to P1 has zero S1 top. The remaining inflated
sources and radical endomorphisms of P1 have the same property.
Thus composing (7) with R1->P1 is a full minimal radical
approximation at P1.

For clarity, put

```text
N_R1=ker[U^t --(ell_i q,d_i q,j_A q)--> R1],
C_1=ker_B Theta_1.
```

Its literal structure is

```text
C_1|R=N_R1(first)+D^t(second),
(u_j,d_j)_j theta=(theta(d_j),0)_j.                      (8)
```

We obtain the minimal prefix

```text
0 -> H8(C_1) -> H8(E)^t -> H8(P1) -> s_P1 -> 0.          (9)
```

There is no annihilator replacement in (9). Indeed each operator
j_v:N(v)->E, (p,k)|->(k,vp), placed in any one E coordinate,
lands in C_1: all the components of (7) kill first K. These
maps detect the second coordinates of (8). The old identification
of a represented kernel with its annihilator therefore does not
apply to this eight-object source.

## 3. The retained P2 vertex and its plane-domain kernel

Define

```text
Q_2=(q_c,q_d):Nc+Nd -> P2.                              (10)
```

Both component maps are nonisomorphisms, but both are ordinary
epimorphisms. Thus the radical representable at P2 cannot be
identified with H8(X).

There is an explicit annihilator-valued lift of the entire X:

```text
sigma:X -> Nc+Nd,
x |-> (((1-f)x,0),(fx,0)).                              (11)
```

By (3), the two first coordinates lie in C_c and C_d. Therefore
(11) is B-linear and Q_2 sigma is the inclusion X->P2.

Every map from P1,Z,S2, or N0 to P2 has image in X. Maps from
N0 factor its P0 quotient, which cannot produce the P2 head.
Every E->P2 map likewise has zero ordinary head: the supplied
source Hom calculation gives head-zero maps from both W_m and
D to P2. Such maps factor (10) through (11). Radical
endomorphisms of P2 also have image in X. All maps from Nc or
Nd to P2 factor their own quotient component in (10), by (1).
These are all source summands, so (10) is a full radical
approximation.

It is right minimal. A cross map Nc->Nd or Nd->Nc is
annihilator-valued, since neither chosen terminal head c,d lies
in the cyclic module generated by the other. After the target
quotient to P2, such a cross map has zero ordinary head.
A radical endomorphism of either Nc or Nd also has zero ordinary
head. Consequently their two quotient-head classes in (10) cannot
be eliminated or identified. Their scalar residues force any
endomorphism fixing (10) to have identity on both diagonal
residue blocks, hence to be invertible.

The kernel has a particularly useful exact form. Using p for the
first P2 coordinate and -p for the second gives

```text
T_cd=ker Q_2 = P2+K+K,
(p,k,l)theta=(0,theta(cp),-theta(dp)).                    (12)
```

Changing the sign of the last K coordinate identifies this with
the actual quotient of e2B retaining the two-dimensional dual
domain span(c,d). Denote that module by N_[c,d]. Explicitly,

```text
N_[c,d] = e2B/(ann(span(c,d)) tensor K).
```

Here the underlying module is P2+K^2, and the two evaluation
coordinates are theta(cp),theta(dp). In particular (12) is an
actual noninflated module, not two independent copies of a
one-dimensional cyclic cut.

The minimal vertex prefix is

```text
0 -> H8(N_[c,d]) -> H8(Nc)+H8(Nd)
  -> H8(P2) -> s_P2 -> 0.                               (13)
```

Thus Omega^2 s_P2=H8(N_[c,d]). This introduces a concrete
plane-domain obligation; no finite projective dimension or
return for it is inferred here.

## 4. The N0 vertex after its old projective factor is removed

Let T_R be the kernel of the ordinary top map N0->S0. The
source-line calculation in
[TRIPLE-S0-PREFIX-AND-F0-VERTEX-SIMPLE.md](2026-10-25-035542-the-three-cyclic-source-has-an-exact-coupled-vertex-zero-prefix.md)
gives

```text
ann_M T_R=B_a+K,
Hom_B(G3,T_R)=Hom_B(G3,B_a+K).                           (14)
```

Its operator argument is literal: the action-source image of
T_R is the proper path chain Z_f; it cannot receive a nonzero
full D operator from E. The chosen cyclic directions f0,c,d
also have zero intersection with the relevant components of
Z_f. Restricting (14) to the summands of G8 gives naturally

```text
rad H8(N0)=H8(B_a)+H8(K).                               (15)
```

In particular we are not using the deleted P0 to factor this
radical functor. Use the full covers (5),(6) instead. Their
direct sum, followed by the actual inclusion B_a+K->N0, is

```text
Q_0:P1^3+E^n+S2 -> N0.                                 (16)
```

The first P1 and E^n components are (b,iota Theta_A) into
B_a in the P0 coordinate of N0. The other two P1 components
and S2 are (a_N,b_N,s) into its K coordinate. Formula (15)
proves fullness on the radical. The direct sum of the minimal
projective covers of H8(B_a) and H8(K) is minimal, hence so is
(16) as a radical approximation.

The actual B-kernel of (16) is the direct sum of the two
supplied kernels:

```text
ker_B Q_0 = C + Jrest + A^2.                            (17)
```

The C here is precisely the noninflated kernel (4). The first
A is the overlap summand in (5), and the second is the
attached-row summand in (6). No action is discarded in (17).
Therefore the required minimal prefix is

```text
0 -> H8(C)+H8(Jrest)+H8(A)^2
  -> H8(P1)^3+H8(E)^n+H8(S2)
  -> H8(N0) -> s_N0 -> 0.                               (18)
```

Equivalently, Omega s_N0=H8(B_a)+H8(K), with the explicit
retained-source projective cover (16). This survives the
deletion of P0 by a new retained factorization, not by treating
the old P0 factor as still available.

## 5. Loop exclusion and the exact remaining scope

The middle terms in (9), (13), and (18) contain no copy of
their respective targets P1, P2, N0. Hence all radical
endomorphisms at those three vertices factor through other
retained summands. Their classes vanish in the corresponding
diagonal radical modulo its square: all three vertices are
loopless.

More explicitly, a radical endomorphism of N0 has zero scalar
evaluation operator and lands in B_a+K. Fullness of (5),(6)
factors it through P1^3+E^n+S2. Thus the earlier factorization
through the deleted P0 is unnecessary. The analogous retained
factorizations at P1 and P2 are (7) and (10).

The new kernel obligations exposed here are C_1, the plane-domain
module N_[c,d], and the already active C,Jrest,A in (18).
The formulas are exact minimal prefixes and loop exclusions;
they do not supply a degree contradiction for the eight-object
algebra by themselves.

## Provenance

Promoted by /root from the frozen constructing-agent proof. Original SHA256: `e19d700e8c18c3a94105200dd4901dff34ddf978cfaf3fcef097ad5be0c6a166`. No independent mathematical audit was performed.
