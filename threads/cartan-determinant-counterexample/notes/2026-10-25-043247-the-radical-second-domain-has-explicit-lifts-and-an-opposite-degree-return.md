# The radical X as second domain: actual lifts and the unit sign

Date: 2026-10-25T04:32:47+09:00
Agent: `/root/geometric_orientation`.
The parent proposed D=X after the two-tower source was closed.
`/root/graded_realization` owns the resulting identity-target
approximation and its homological consequence. Status: `proved/agent`
over Q, not independently audited or owner-checked. No computation
is used.

This note constructs the ordinary map input for the changed domain.
In particular it proves Hom(X,U_m) factors ordinary projectives;
this is not assumed from the earlier W_m-source calculation.

## 1. The new evaluator

Keep the opposite-corner first source

```text
0 -> K=B_b -> U_m --q_m--> W_m -> 0
```

for any positive m. Take the second domain to be the ordinary
radical X=rad P2=(I,T,T), and put

```text
M_X=Hom_k(X,K),       B_X=R semidirect M_X,
E_X=U_m(first)+X(second),
(u,t)theta=(theta(t),0),
G_X=R+Z+S2+E_X.
```

The coefficient ideal of R acts zero on X. Its arrows a,a' are
the inclusion I->T and identity T->T; c,d act by right x,y.
The current encoded x,y generate T. The source relations of U_m
are the constructing inputs in
[OPPOSITE-CORNER-ATTACHMENT-AND-TRANSFER-FACTORIZATION.md](2026-10-25-032359-the-opposite-corner-attachment-factors-all-evaluator-loops.md).

The evaluation identities give

```text
E_X M_X=K(first),       ann_(M_X) E_X=U_m(first),
E_X/E_X M_X=W_m+X.                                     (1)
```

## 2. The coefficient annihilator of U_m

Write the ordinary source presentation as

```text
P_W=P0+P2_C+P2_D+sum_(i=1)^m P2_(Y_i),
D eta-C(h eta)-Y_m(f eta)=P0(r eta),
C J_(1-f)=0,
Y_i z=Y_(i-1)f,                         2<=i<=m.         (2)
```

Eliminating the D coefficient row gives the following coefficient
spaces at the three vertices:

```text
V0=P0*T + C*fI + sum_i Y_i*I,
V1=P0*T + C*fT + sum_i Y_i*T,
V2=P0*T + C*fT + (sum_i Y_i*T)/R_m,
R_m=span{Y_i z-Y_(i-1)f : 2<=i<=m}.                     (3)
```

The arrow a is the inclusion V0->V1, a' is the displayed
quotient, and c,d are right multiplication by x,y followed
by that quotient. These are coefficient-vector normal forms,
not a claimed direct decomposition of the whole U_m.

The annihilator in U_m of the ordinary coefficient ideal is
exactly (3). At vertex zero its only extra vector is the P0
head, whose coefficient action is nonzero. At vertex one the
extra directed vectors P0a,P0b have independent multipliers
1,x into the independent P0 row.

For completeness, a possible directed vertex-two vector is

```text
P0(A aa'+B ba'+C0 ac+D0 ad)
       +lambda C+mu D+sum_i nu_i Y_i.
```

Its coefficient products at vertex one, in the normal form (3),
have multipliers

```text
P0: A*1+B*x+C0*f+D0*h+mu*r,
C:  lambda*f+mu*h,
Y_i:nu_i*1+delta_(i,m)*mu*f.                            (4)
```

If all products vanish, independence of f,h in the C row gives
lambda=mu=0. The Y rows then give every nu_i=0. Finally the
supplied independence of 1,x,f,h gives A=B=C0=D0=0. This
excludes every directed vector from the coefficient annihilator.

## 3. Every X map lifts through the actual ordinary cover

Any R-map X->U_m lands in (3), since X is coefficient-annihilated.
Let g:T->V1 be its vertex-one map. Its other two components are
determined by

```text
g(I) subset V0,       vertex-two map = pi g,
```

where pi:V1->V2 is the quotient in (3). Arrow compatibility says

```text
g(tx)-g(t)x in R_m,
g(ty)-g(t)y in R_m                         for all t in T. (5)
```

The P0 and C components of (5) are exact equalities, because
R_m is supported in the Y rows. They are therefore right-T-linear:
x,y generate T. Their values at 1 lie respectively in T and fT,
so they lift to coefficient maps X->P0 and X->P2_C. The
vertex-zero condition for the latter holds because fT*I is
contained in fI and hence in I.

For the Y component, write g_Y:T->T^m. The vertex-zero condition
is g_Y(I) subset I^m. Since x,y lie in I, both commutators in
(5) lie in I^m. On the other hand

```text
R_m intersect I^m=0.                                   (6)
```

Indeed the coordinatewise augmentation sends the displayed
generators of R_m to -e_(i-1), for i=2,...,m. These vectors
are independent; z has augmentation zero and f has augmentation
one. Thus (5),(6) force both commutators to vanish before taking
the terminal quotient. The Y component is right-T-linear, with
value at 1 an arbitrary vector of T^m, and lifts to coefficient
maps X->P2^m. The vertex-zero images again lie in I^m.

Taking the sum of these lifts proves the exact factorization

```text
Hom_R(X,U_m)=[add R](X,U_m).                             (7)
```

More specifically every such map lifts through the actual map
P_W->U_m, using its P0,C,Y coordinates and zero D coordinate.
All these maps have ordinary radical image: their values are
coefficient vectors. The proof does not assert left-T projectivity
of an auxiliary module or use finite global dimension of T.

## 4. Maps to the attached row and to rad P0

The current attached row is A=J_f+kc+kd. Its coefficient
annihilator is exactly J_f, since the directed multipliers f,h
are independent. Therefore every X->A map lands in J_f. The
identities a,a' and the two generating actions x,y identify its
vertex-one map with left multiplication by a unique b in fT.
It factors literally as

```text
X -> P2 -> A,
t |-> coefficient b t,       e2 |-> c.                  (8)
```

At vertex zero, bI is contained in I, so the first map is valid.
The composite has multiplier fb=b, as required. Thus every
X->A map lifts through the c component of Q_A->A.

Likewise the coefficient annihilator of R0=rad P0 is its
coefficient row J0, using independence of 1,x,f,h for its four
directed terminal multipliers. Every X->R0 map therefore has
left-multiplication parameter b in T and factors

```text
X -> P1 --a--> R0,
t |-> coefficient b t.                                 (9)
```

Equations (7)--(9) are the ordinary lifting inputs for the new
second-domain resolutions. In particular there is no additional
directed second-family map into A.

## 5. Basicness, loop factorization, and determinant

The full evaluation equations write every endomorphism of E_X as

```text
lambda id + [ alpha q_m   beta ],
            [     0        0  ]
alpha:W_m->U_m,       beta:X->U_m.                       (10)
```

The supplied opposite-corner theorem factors alpha through old R
with radical image. Equation (7) does the same for beta. Hence
the scalar-zero ideal has radical image and is nilpotent.
End_BX(E_X) is split local with residue k. Its nonzero M_X action
distinguishes it from all inflated retained objects, so G_X is
an actual basic six-object generator.

Both blocks in (10) factor through retained R as B_X-maps, using
the quotient W_m+X and the annihilator inclusion U_m->E_X.
Consequently the evaluator vertex is loopless.

Use beta,gamma,delta and the direct old-R Schur expansion from
[CROSS-TOWER-MAPS-AND-ATTACHED-ROW-RETURN.md](2026-10-25-043247-two-independent-towers-retain-an-actual-first-source-return.md).
The actual ordinary maps give

```text
h(X,P0)=h(X,P1)=h(X,P2)=d,
h(X,Z)=1,       h(X,S2)=0.
```

Thus beta(X)=1-d and gamma(X)=0. With
beta(W_m)=m+3-2d, gamma(W_m)=1 and delta(U_m)=-1, the
same symbolic Schur expansion gives

```text
det End_BX(G_X)
 =delta(U_m)[beta(W_m+X)+(d-1)gamma(W_m+X)]
 =2d-m-3.                                               (11)
```

In particular m=2d-2 gives determinant -1. The old full X cover
does not remain full automatically: the second projection E_X->X
is now an additional identity-target map. The following section
specifies its new second-family classes and uses the graded
agent's actual corrected-kernel theorem.

## 6. The exact stable endomorphism input and the new return

Let q_X:Q_X=U_X+Z+S2^d->X be the supplied old inflated cover.
The endomorphisms of X are exactly left multiplication by T:
a and a' identify the row maps, and x,y generate T. Every
map X->U_X has coefficient-row image in each old projective,
using the same directed-multiplier independence as above.
The cover rho_X kills those coefficient rows, since X is
coefficient-ideal-annihilated. Also Hom(X,S2)=0 because a'
is onto.

Finally Hom(X,Z) is the one-dimensional augmentation map on
vertices one and two, zero on vertex zero. The Z component
of q_X is the coefficient-zeta chain, where zeta I=0.
Its composite is left multiplication by zeta. Consequently

```text
End_R(X)=T,
q_X Hom_R(X,Q_X)=k zeta,
dim End_R(X)/q_X Hom_R(X,Q_X)=d-1.                       (12)
```

Choose a vector-space basis of T/k zeta and use the associated
left-multiplication maps after the second projection E_X->X.
The graded agent's identity-target theorem in
[IDENTITY-TARGET-COVER-AND-OPPOSITE-SHIFTS.md](2026-10-25-043247-second-domain-endomorphisms-give-an-actual-full-target-comparison.md)
(SHA256 `ade904cb75bd6e0f7b3e512c89ffe7a2fbf86a4385aee9a545e90db45449dcb2`)
gives the full map

```text
Q_X+E_X^(d-1) -> X
```

and the exact represented kernel

```text
H(ker q_X)+H(U_m)^(d-1).                               (13)
```

This theorem uses all stable second-family classes, not merely
the identity map. Its source hypotheses are now supplied by
(7),(12) and the terminal-valued W_m->X maps constructed in
the two-tower note. The ordinary cover P_W->U_m is also full
for the new source by (7), with retained kernel
X+Jrest+S2^(m-1).

The two full prefixes have opposite degree shifts. If all their
represented modules had finite projective dimension, the U_m
cover would give u>=x+1, while (13) gives x>=u+1. Equivalently
one may apply the graded agent's nonprojectivity argument in
the cited theorem. Thus this actual radical-domain source has
infinite global dimension for every positive m, including the
negative-unit choice m=2d-2. This uses its new corrected X
approximation; no old-domain singularity is transferred.

## Provenance

Promoted by /root from the frozen constructing proof. Original SHA256: `031f587085ed285476d2a2454a4313013a50b6e5fbd37603f7610fccd4f12745`. No independent mathematical audit was performed.
