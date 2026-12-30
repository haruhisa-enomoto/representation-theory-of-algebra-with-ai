# The identity-domain evaluator and its first-source cover

Date: 2026-10-25T03:23:59+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: `/root` proposed the identity second quotient and
the resulting simple dependencies. The source, all maps into U_r from
the two quotient summands, and evaluator localness are supplied by
`/root/field_reductions`. Status: `proved/agent` over Q, not independently
audited or owner-checked. No computation is used.

Use `2026-10-25-032359-the-identity-second-quotient-has-a-complete-negative-unit-cartan-matrix.md` and the actual
opposite-corner pushout in
`2026-10-25-032359-an-opposite-corner-pushout-reverses-the-incoming-hom-defect.md`. Thus

```text
0 -> B_b -> U_r --q_r-> W_m -> 0,
M=Hom_k(A_C,B_b), B=R semidirect M,
E=U_r(first) + A_C(second), (u,a)theta=(theta(a),0),
G=R+Z+S2+E, H=Hom_B(G,-).
```

All ordinary modules below are inflated to B. In particular
ann_M E=U_r and E/EM=W_m+A_C. There is no second-kernel summand.
The new negative-unit choice is m=d-1, where d=dim T=318351;
the constructions below work for every positive m.

## 1. The evaluator simple

The supplied full operator description says that every endomorphism
of E is a scalar multiple of the identity plus a map with matrix

```text
[ alpha q_r   beta ]
[    0         0   ],
alpha:W_m->U_r, beta:A_C->U_r.
```

Its scalar-zero ideal is the radical. Every map from R,Z,S2 into E
lands in U_r. Therefore inclusion identifies the entire radical
subfunctor, not just the evaluator component:

```text
0 -> H(U_r) -> H(E) -> s_E -> 0.                         (1)
```

Here s_E is the simple at the evaluator summand of the actual basic
generator. Thus its first projective kernel is H(U_r).

## 2. The actual ordinary kernel of the first-source cover

The ordinary cover of the tower is

```text
P_W=P0+P2_C+P2_D+sum_(i=1)^m P2_(Y_i) -> W_m.
```

Its constructed kernel is

```text
Omega_R W_m=X+J_(1-f)+B_b+S2^(m-1).
```

Write the inclusion of these summands in P_W as j_X,j_J,j_B,j_S.
The pushout map is

```text
alpha_r(eta,j,b,s')=b+J_N(r eta),
```

where J_N=(T,T,T) is the coefficient row of B_b. Since alpha_r
is onto, the induced map p_U:P_W->U_r is onto, and its kernel is
the actual graph of -J_N L_r:

```text
j_U(eta,j,s')=j_X eta+j_J j+j_S s'-j_B J_N(r eta).
```

Projection onto the X,J_(1-f),S2 coordinates is its inverse. Both
maps are R-linear, so this is an ordinary module isomorphism:

```text
0 -> X+J_(1-f)+S2^(m-1) --j_U-> P_W --p_U-> U_r -> 0.   (2)
```

In source coordinates the X relation is exactly

```text
D eta-C h eta-Y_m f eta-P0(r eta)=0.
```

The other relations are C J_(1-f)=0 and
Y_i z-Y_(i-1)f=0 for i>=2. The first relation Y_1z is not killed;
it is the negative of the retained S2 vector of B_b. Formula (2)
does not split the extension B_b->U_r->W_m.

## 3. Fullness of p_U for the current generator

Maps from old projectives lift through p_U. For the evaluator,
every E->U_r factors through W_m+A_C, because U_r is inflated.
The supplied source theorem proves

```text
Hom_R(W_m,U_r)=[add R](W_m,U_r),
Hom_R(A_C,U_r)=[add R](A_C,U_r).
```

Every intermediate ordinary projective map to U_r lifts through
p_U. This proves the required lifting for all evaluator maps.

The Z lifting is also literal. Apply Hom_R(Z,-) to the defining
extension B_b->U_r->W_m. The supplied tower calculation gives a
basis of Hom_R(Z,W_m) consisting of m coefficient-socle zeta maps
and the first-block f-chain j_f. The m zeta maps lift P_W; their
lifts may be taken in the corresponding tower coefficient rows.
The actual connecting map has rank one, is zero on those m maps,
and is nonzero on j_f. Hence the image of Hom_R(Z,U_r) in
Hom_R(Z,W_m) consists exactly of the m already lifted maps.
The remaining maps have image in B_b. Its Hom from Z is the one
coefficient-socle line, and its inclusion in U_r is the P0
coefficient zeta map. That map lifts to the P0 summand of P_W.
Subtracting the chosen lifts proves that every Z->U_r lifts p_U.

Finally every S2->U_r lifts p_U. Here is a direct socle calculation
which excludes an unrecorded directed map. Eliminate the D coefficient
row using (2). At vertex one the remaining independent rows are
P0*T, C*fT and the m Y_i*T rows. Write the directed part of a
vertex-two vector as

```text
P0(a0 aa'+b0 ba'+c0 ac+d0 ad)
     +lambda C+mu D+sum_i nu_i Y_i.
```

Its product with J21(1) has coefficient-row components

```text
P0: a0*1+b0*x+c0*f+d0*h+mu*r,
C:  lambda*f+mu*h,
Y_i: nu_i*1+delta_(i,m)*mu*f.                            (3)
```

The Y_m equation and independence of 1,f force mu=nu_m=0.
The other Y equations give nu_i=0, the C equation gives lambda=0,
and independence of 1,x,f,h gives a0=b0=c0=d0=0. Thus every
vertex-two socle vector is coefficient-valued. All coefficient
vectors of U_r are images of coefficient vectors in P_W; those
preimages are themselves killed by rad R. They are therefore
actual lifts of the corresponding S2 maps.

These four source checks prove that (2) stays exact under H:

```text
0 -> H(X)+H(J_(1-f))+H(S2)^(m-1)
  -> H(P_W) -> H(U_r) -> 0.                             (4)
```

The middle term is projective over End_B(G). Minimality is not
needed. Combining (1) and (4) identifies the second projective
kernel of s_E, stably, as H(X)+H(J_(1-f)).

## 4. The retained terminal simple

There are m+2 terminal-top maps W_m->S2, one for each C,D,Y_i
head, and two maps A_C->S2, one for each attached c,d head.
Together they give all n=m+4 maps E->S2. Choose these maps as
phi_1,...,phi_n and form

```text
Phi:E^n->S2,       Phi=sum_i phi_i.                      (5)
```

This is a full radical approximation at the retained summand S2.
The old P2->S2 map factors through a first-source C or Y head in
U_r subset E. The old P0,P1 and Z sources have no maps to S2;
the identity of S2 is omitted from its radical. Evaluator maps
are covered by the selected basis.

Every radical endomorphism of E has image in the ordinary radical
of the first U_r, by the supplied source factorization theorem.
Consequently every phi_i kills every such endomorphism. Maps
E->old P2 are coefficient-valued, so their composites with the
old P2 top also vanish. Maps through Z do not contribute. Thus
the n maps in (5) are independent minimal radical classes, and
H(E)^n->rad H(S2) is the projective cover.

Let K_S=ker Phi. Given E->K_S, compose with its n coordinates
to E and write each as lambda_i id plus a radical map. Applying
Phi kills all radical terms and gives sum_i lambda_i phi_i=0.
Their independence forces every lambda_i=0. Inflated-source maps
already land in the annihilator. Hence inclusion gives naturally

```text
H(K_S)=H(ann_M K_S).                                    (6)
```

On the annihilator U_r^n, the last two maps in (5) vanish because
they use the second A_C coordinate. Set

```text
C_U=ker[U_r^(m+2) -> S2],
```

where the map is the sum of the selected C,D,Y_i first-source
top maps, each taken on its assigned copy. There is then the
literal inflated decomposition

```text
ann_M K_S=C_U+U_r^2,
Omega^2 s_(S2)=H(C_U)+H(U_r)^2.                          (7)
```

Unlike the earlier source with a projective first summand, no
ordinary shear of C_U into projectives and X is asserted here.
The two U_r copies in (7) arise solely from the two second-domain
terminal quotients and are genuine summands of the annihilator.

## 5. Further full dependencies over this changed source

The same ordinary map

```text
q_X:U_X+Z+S2_T -> X,
U_X=(I tensor_k P0)+P1,
q_X(u,z,t)=rho(u)+j_zeta(z)+i2(t),                       (8)
```

is full for the current G. The previously constructed tower maps
W_m->X factor through R+S2. For the changed second domain, any
A_C->X kills its entire J_f row: X is annihilated by the
coefficient ideal, while the relation c J21(t)=ft forces every
vertex-one row vector ft to have image zero. The a and a' row
maps then force the vertex-zero and vertex-two row images to vanish.
Its c,d outputs are therefore arbitrary terminal coefficient
vectors, and the map factors through S2^2. This verifies the new
source condition in (8); the retained projective, Z and S2 lifts
are built into that map.

The ordinary kernel and its explicit split maps were constructed
in `2026-10-25-023143-the-retained-simple-and-coefficient-row-have-explicit-projective-kernels.md`,
Sections 2-3. Those are maps over the unchanged R. Their use here
is justified by the newly checked fullness of (8), giving

```text
ker q_X=R1+R0+B01^(d-2)+S2,
B01=ker[P0->Q01], Q01=(k,k,0; a=1,b=0).                  (9)
```

This is the actual kernel of the displayed full projective
presentation after applying H. Minimality of (8) is not asserted;
an expression using the minimal syzygy Omega H(X) is understood
only up to projective summands. The same convention applies to
the full projective presentation (10) below.

Likewise (a,b):P1^2->R0 remains full. Tower maps lift by the
constructed projective factorization. A_C->R0 has only coefficient
terminal outputs: its sole possible directed map from A is the
canonical c->ac,d->ad,row->f map, and that map does not kill z.
The remaining coefficient maps lift via a:P1->P0. The Z and S2
maps are also coefficient-valued and lift the same way. Hence

```text
0 -> H(J_(1-f))+H(A) -> H(P1)^2 -> H(R0) -> 0.           (10)
```

Equations (4),(7),(9),(10) are exact dependencies for this identity
second source. They do not by themselves establish finite or
infinite global dimension. The separate R1 approximation is being
constructed from its current maps; no fixed-second-kernel or
unused-cut-target return is imported.

## Subsequent closure

The same identity-domain algebra has infinite global dimension by
[the attached-row projective-dimension argument](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
That proof uses the actual full approximations and a nonsplit kernel
extension; it does not require a direct-summand return from the coupled
radical kernel. The present calculation remains its construction evidence.

Source provenance: frozen scratch SHA256 `e4057340f0abda3dffb02c564b5380ead1e9b685ddcd9567ed389f3e5c0d9deb` before date, link, and current-status normalization.
