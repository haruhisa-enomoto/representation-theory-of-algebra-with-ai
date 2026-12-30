# Full coefficient-row covers after exchanging the vertex-zero projective

Date: 2026-10-25T04:14:41+09:00
Agent: `/root/graded_realization`.
Coauthor construction: `/root` proposed the cyclic-projective exchange and
identified the degree bound required by the changed U cover.
The cyclic-source maps are the constructing input of
`/root/geometric_orientation`; the changed U cover and the B_a cover are
the separate constructing work of `/root/field_reductions`.
Status: `proved/agent` over Q, not independently audited or owner-checked.
This note contains symbolic module maps, not a computational verification.

## 1. The exchanged source and the rows

Keep the identity-domain algebra and the three cyclic modules from
[CYCLIC-DOMAIN-CUTS-AND-EXACT-MULTI-BORDER.md](2026-10-25-034759-cyclic-domain-cuts-have-an-exact-incidence-corrected-cartan-factor.md).
Write K=B_b, U=U_r, D=A_C, and

```text
B=R semidirect Hom_k(D,K),
E=U(first)+D(second),       (u,t)theta=(theta(t),0),
G8=N0+P1+P2+Z+S2+E+Nc+Nd,
H8=Hom_B(G8,-).
```

Here N0=N(f_0), Nc=N(c), and Nd=N(d). The inflated P0 has been
deleted. In particular, an ordinary cover with a P0 summand is no
longer a projective presentation after applying H8.

The actual cyclic construction gives

```text
N0=P0+K as an R-module,
(p,k)theta=(0,theta(f_0 p)),
N0/N0 M=P0,       ann_M N0=B_a+K,
B_a=ker[P0->Q_a],       Q_a=(k,k,k;a=a'=1,b=c=d=0).       (1)
```

Consider an inflated coefficient row

```text
V_J=(J0,J,J),
a:J0->J inclusion, b=0, a'=identity, c=R_x, d=R_y,       (2)
```

where J is a right T-submodule of T and J0 is a subspace of
J intersect I. We use only the following three instances, for which
(2) is already an actual R-module and a submodule of X:

```text
V_J=X:      J=T,             J0=I;
V_J=C_d:    J=Ann_r(h),      J0=Ann_r(h) intersect I;
V_J=J_Q:    J=Q,             J0=Q,
            Q=ker L_f intersect ker L_h subset I.        (3)
```

The coefficient ideal J_c of R annihilates all three rows. Put
rho=dim J and t=dim J0. The unique right augmentation-socle
vector zeta belongs to J0 in every case. Thus

```text
Hom_R(Z,V_J)=k j_zeta,
j_zeta:Z->V_J sends its two chain vectors to zeta.       (4)
```

The supplied encoded source has d=318351, dim hT=222, and
dim fT=297. Consequently the three pairs (t,rho) are

```text
X:   (d-1,d),
C_d: (d-223,d-222),
J_Q: (d-519,d-519).                                    (5)
```

All t and rho-1 in (5) are positive. No finite projective dimension
of a coefficient T-module is used below.

## 2. The full replacement map

Choose a k-basis b_1,...,b_t of J0 and a k-linear complement

```text
J=k zeta direct-sum J',       basis J'=(j_1,...,j_(rho-1)).
```

Define the following B-map into the inflated row:

```text
q_J: Q_J=N0^t+P1^(rho-1)+Z+S2_J -> V_J.                 (6)
```

Here S2_J means rho copies labelled by J. The maps are:

* the i-th N0 factors its quotient P0 and sends the P0 head to b_i;
* the j-th P1 sends e1 to j_j;
* Z maps by j_zeta;
* S2_J is the identity on the entire terminal space J.

The map is an ordinary epimorphism: the N0 labels cover vertex
zero, the P1 and Z labels cover vertex one, and S2_J covers vertex
two. The P1 summands are essential to this construction. Replacing
the P0 labels of an earlier cover by N0 alone does not cover an
arbitrary P1 map at vertex one, because ann N0 has no directed
a vector.

We check fullness on every summand of G8.

Maps from N0 to an inflated module factor the ordinary quotient
P0. They are therefore exactly the J0 vectors at vertex zero and
lift through the N0 labels in (6). Maps from P1 are exactly the J
vectors at vertex one. Their J' part lifts through the explicit P1
copies, and their zeta part lifts through the ordinary P1->Z map
followed by j_zeta. Maps from P2 and S2 are terminal maps and lift
through S2_J. Equation (4) covers the Z source.

For E, use the actual quotient E/EM=W_m+A_C. Every map Y_m->V_J
kills the radical coefficient rows of the tower projectives, since
J_c annihilates V_J. It is a terminal map from the tower heads,
kills both f-row attachments defining W_m, and extends to W_m by
zero on Q_A. Subtracting it leaves a map A->V_J. The relation
c J21(t)=ft in A forces the vertex-one fT row to map to zero.
The injective a and the identity a' in V_J kill the other row
components. Only the c and d heads remain, with terminal images.
The same argument applies to A_C. Thus every E->V_J map factors
retained S2 and lifts (6).

Finally maps Nc or Nd into V_J factor their ordinary quotient P2,
so are again terminal and lift S2_J. This proves that (6) is a
full right add(G8)-approximation. Its H8 image has a projective
middle term. We do not assert minimality.

## 3. Why the actual kernel is detected only in its annihilator

Let L_J=ker q_J as a B-module. It is the literal submodule of
Q_J given by the equation that the sum of the four maps in (6)
is zero. The whole L_J is not being identified with an inflated
module: a directed a coordinate in N0 can cancel a P1 or Z
coordinate and retain nonzero evaluation action.

Nevertheless every map from G8 into L_J lands in ann_M L_J.
For the inflated sources P1,P2,Z,S2 this is automatic. The cyclic
source theorem proves that every E->N0 map is annihilator-valued:
a nonzero scalar operator would split D from P0, whereas D has
ordinary top S0+S2^2. The same theorem describes mutual cyclic
operators by whether their selected line lies in the target cyclic
image. The c and d head lines do not belong to f_0 R. Thus every
Nc or Nd map into an N0 coordinate is annihilator-valued as well.
All other coordinates of Q_J are inflated.

It remains to consider a map N0->L_J. Its component in each N0
coordinate is an endomorphism of N0. Write lambda_i for its scalar
on the P0 top. The zero-scalar part lands in B_a+K: equivalently,
it has zero induced operator on the selected f_0 line. Evaluate
q_J composed with this map at the vertex-zero P0 head. Its N0
coordinates contribute

```text
sum_i lambda_i b_i.                                    (7)
```

An N0->P1 map sends that head to the coefficient space (P1)_0,
which every label map P1->V_J kills. Z and S2 have zero vertex-zero
space. The non-scalar N0 coordinates also have coefficient image
and contribute zero. Thus (7) is zero. The independence of the
b_i forces every lambda_i=0. This proves the claimed annihilator
detection, naturally with respect to precomposition:

```text
H8(L_J)=H8(ann_M L_J).                                 (8)
```

This argument uses the actual source list. It is not a consequence
of equality of dimension vectors or an assumed annihilator reduction
for arbitrary noninflated sources.

## 4. An explicit inflated graph for the annihilator kernel

Inside ann Q_J the N0 coordinates are (B_a+K)^t. Their maps to
V_J vanish at vertices zero and one. On B_a, all vertex-zero
vectors are coefficient vectors, and the only directed vertex-one
generator is b, whose image is zero in (2). The K coordinates
map zero because the N0 quotient kills K.

The vertex-one kernel equation in ann Q_J therefore involves only
the P1 heads and Z_1:

```text
sum_j alpha_j j_j + zeta z_1=0.                         (9)
```

Our chosen direct-sum decomposition of J forces all alpha_j and
z_1 to be zero. Hence the P1 coordinates restrict precisely to
R1=rad P1, while the remaining Z coordinate is its terminal S2.
Put

```text
T_J=(B_a+K)^t+R1^(rho-1)+S2.                            (10)
```

Restrict the first three components of q_J to T_J. Their total
image is supported only at vertex two, so it is an R-map

```text
v_J:T_J->S2_J.
```

There is a literal R-isomorphism

```text
T_J -> ann L_J,
t |-> (t,-v_J(t)),                                     (11)
```

where the last coordinate is in the S2_J summand of (6). Its
inverse forgets this terminal coordinate. Equation (9) proves
surjectivity of the inverse description, and the terminal support
of v_J proves R-linearity of both maps. All these modules are
inflated, so (11) is also B-linear.

Combining fullness, (8), and (11), we obtain an actual projective
presentation of the represented row:

```text
0 -> H8((B_a+K)^t+R1^(rho-1)+S2)
  -> H8(N0^t+P1^(rho-1)+Z+S2_J)
  -> H8(V_J) -> 0.                                    (12)
```

The first map is the graph (11) followed by inclusion into the
literal B-kernel. It is not asserted that L_J itself splits as
(10), nor that (12) is minimal. Minimal-syzygy statements drawn
from (12) are therefore understood up to projective summands.

## 5. Equal row degrees for the exchanged source

Suppose the relevant H8 projective dimensions are finite, and set

```text
r=pd H8(K),     b=pd H8(B_a),     r1=pd H8(R1).
```

If r>=1, the kernel in every instance of (12) is nonprojective.
Every multiplicity of B_a, K, and R1 is positive by (5), while
H8(S2) is projective. The elementary dimension shift for the
actual projective presentation (12) therefore gives

```text
pd H8(X)=pd H8(C_d)=pd H8(J_Q)
          =1+max{b,r,r1} >= r+1.                       (13)
```

The supplied full R0 and K presentations still have their P1
and S2 domains in G8 and the common kernel J_(1-f)+A. The
supplied minimal A cover still uses E^(m+1). In the finite-pd
case relevant to the parent construction these give r>=2.
The separate B_a construction uses only P1 and E and thus also
remains a projective presentation after the exchange; its literal
kernel is C+A. Those facts are constructing inputs, not new
claims about a deleted P0 projective.

The field agent's changed U cover has its own source and kernel
proof in
[DELETED-P0-FULL-COVER-AND-FIRST-U-KERNEL.md](2026-10-25-041441-replacing-the-missing-projective-source-retains-the-degree-obstruction.md).
The unchanged B_a maps are in
[FULL-BA-COVER-AND-SPLIT-KERNEL.md](2026-10-25-040637-the-path-chain-kernel-has-a-full-cover-with-a-literal-split-kernel.md).
Using the supplied changed U construction,

```text
u=pd H8(U_r)=1+max{pd H8(X),r},
```

equation (13) yields the exact consequences

```text
u=pd H8(X)+1>=r+2,
pd H8(C_d)=pd H8(J_Q)=u-1.                             (14)
```

This note supplies the changed row covers and their degrees. The
parent owns the final combination with the cyclic comparison and
the changed U presentation. No coefficient finite-global-dimension
argument, old P0 projectivity, or unconstructed direct summand is
used in (12)--(14).

## Provenance

Promoted by /root from the frozen constructing-agent proof. Original SHA256: `8a3651484578a76e960fd96adda0d7e667455447528487725cff437680e799a5`. No independent mathematical audit was performed.
