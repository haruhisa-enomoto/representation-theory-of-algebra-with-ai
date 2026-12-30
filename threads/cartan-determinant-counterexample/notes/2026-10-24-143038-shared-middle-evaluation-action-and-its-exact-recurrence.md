# Two action channels sharing the middle projective

Date: 2026-10-24T14:30:38+09:00
Agent: /root/graded_realization (constructing); /root (recording)

Status: proved/agent over every field, not independently audited or
owner-checked. No computation, coefficient scan, or one-pair closure is
used. The two-channel operation and its predicted Hom counts were proposed
by `/root`; this note constructs its Hom maps and source-kernel obstruction.

## 1. The fixed source and the shared action

Use the 38-dimensional host R, right-module convention, and literal
multiplication from
[`TWO-CHANNEL-KERNEL.md`](2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md).
Write P_i=e_iR, I0=rad P0, K1=rad P1, and J2=rad P2. Its right
projective dimension vectors are the rows of

```text
C_R=[[4,5,7],[3,4,6],[2,3,4]],       det C_R=-1.
```

The directed arrows are a,b:0→1 and a',c,d:1→2. The square-zero ideal
J has coefficient A0=k[epsilon]/epsilon^3 in every position except
J20=epsilon A0. We use v=z20(epsilon), epsilon v=z20(epsilon^2),
u=z21(1), and u10=z10(1).

Let f_i:P_i→S_i be the simple projective covers, and put

```text
M=(S1^vee tensor I0) ⊕ (S2^vee tensor K1),
B=R semidirect M,       E=P0⊕P1⊕P2.
```

The two summands of M act respectively by

```text
(x0,x1,x2)(eta1 tensor i0)=(eta1(f1(x1))i0,0,0),
(x0,x1,x2)(eta2 tensor k1)=(0,eta2(f2(x2))k1,0).
```

These are R-balanced actions. Each composite of two action operators is
zero: the only possibly composable pair first lands in K1⊂P1 and
then applies f1, which kills K1. Hence E is an actual B-module for the
square-zero extension, even though the channels share P1.

The resulting submodule, annihilator, and quotient are

```text
EM=I0⊕K1⊕0,
ann_M E=P0⊕K1⊕J2,
E/EM=S0⊕S1⊕P2.                                    (1)
```

Set G=R⊕E, Lambda=End_B(G), and H=Hom_B(G,-), with values in right
Lambda-modules. All old R-modules are inflated to B.

## 2. Actual Hom spaces and the common scalar

For every inflated R-module X there are natural identities

```text
Hom_B(R,E)=Hom_R(R,P0⊕K1⊕J2),
Hom_B(E,X)=Hom_R(S0⊕S1⊕P2,X).                       (2)
```

For this host Hom_R(S0⊕S1,R)=0. Indeed multiplication by a is
injective on each old project's vertex-0 space, and multiplication by
a' is injective on its vertex-1 space: on J these are the specified
coefficient transports, and on the directed paths their images are
independent. Thus no nonzero S0 or S1 submodule occurs in an old
projective. The same vanishing holds for its submodules K1 and J2.

Let F be a B-endomorphism of E. Commuting with the first rank-one
action forces its restriction to I0 and its induced map on the middle
top S1 to be the same scalar alpha. Commuting with the second action
forces its restriction to K1 and its induced map on the last top S2
to be the same scalar beta. The off-diagonal restrictions to I0 and
K1 vanish. For the middle diagonal block F11:P1→P1, the difference
F11−beta id kills K1 and therefore factors through S1→P1. That Hom
space is zero, so F11=beta id and alpha=beta.

Subtract this common scalar times id_E. The remaining map kills EM
and has image in ann_M E. Conversely every map from E/EM to ann_M E
commutes with both actions. The vanishing just proved eliminates its
S0,S1 source components, giving the actual vector-space decomposition

```text
End_B(E)=k id_E ⊕ Hom_R(P2,P0⊕K1⊕J2).              (3)
```

The second summand is an ideal. Its maps have only the P2 input
column, and their P2 output lies in J2. A product of two has image
in J0,*⊕J1,*⊕0, because the J2 output of the first is multiplied by
the path images of the second and J^2=0. A third map kills that image.
Thus this ideal has cube zero. Equation (3) proves that E is split
indecomposable with residue endomorphism field k.

It is not isomorphic to an old projective, since M acts nontrivially
on E and trivially on all old projectives. Hence G has exactly four
pairwise nonisomorphic split indecomposable summands. No basicization
removes any of them.

## 3. Cartan matrix and determinant

In the order P0,P1,P2,E the source-row Hom matrix, equivalently the
simple-row/right-projective-column Cartan matrix of Lambda, is

```text
[[4,3,2, 9],
 [5,4,3,11],
 [7,6,4,16],
 [7,6,4,17]].                                      (4)
```

The old block is C_R^tr. The new column is dimvec(P0⊕K1⊕J2)
=(9,11,16), while the new row is
dim Hom_R(P2,P_i)=(7,6,4). Finally (3) has dimension
1+7+6+3=17. The Schur complement is one: subtracting the third
row of (4) from the fourth gives (0,0,0,1). Consequently

```text
dim B=65,       dim G=76,       dim Lambda=108,
det C_Lambda=-1.
```

These are consequences of the specified maps, not a size objective or
computational search result.

## 4. An actual old-module resolution retains a split simple

Although E has two linked channels, its maps to S2 and J2 introduce
no new nonprojective source components. By (2) and the source vanishing,

```text
Hom_B(E,S2)=Hom_R(P2,S2),
Hom_B(E,J2)=Hom_R(P2,J2).                            (5)
```

Thus every E→S2 map lifts through P2→S2, and every E→J2 map lifts
through any R-projective cover of J2, because its source component P2
is projective. The same statements hold for maps from old projectives.

Take the explicit cover

```text
rho:Q=P0⊕P0⊕P1→J2,
rho(x,y,z)=vx+epsilon v y+uz.
```

Applying H to the two source short exact sequences gives the exact
projective-resolution prefix

```text
0→H(ker rho)→H(Q)→H(P2)→H(S2)→0.                  (6)
```

The old kernel has the actual split S2 summand

```text
t=(-ac,0,d),       rho(t)=−v(ac)+ud=0.              (7)
```

Both acR and dR are simple S2 modules, since those terminal paths
kill J. The retraction extracts the d coefficient in the P1 coordinate.
It is R-linear: the kernel equation at vertex 1 forces the e1
coefficient of that coordinate to vanish, which is the only coefficient
whose right radical product could produce d. The functional takes t
to one. This is the same literal source kernel as in the frozen
[`IMAGE-ADJUNCTION.md`](2026-10-24-135854-image-adjunction-retains-a-different-simple-relation.md),
but (5) proves its survival for the present, different construction.

Since the kernel and S2 in (7) are inflated, both the section and its
retraction are B-linear. Therefore H(S2) is an actual direct summand
of H(ker rho). It is nonprojective: H(P2) is indecomposable projective,
and the surjection H(P2)→H(S2) has nonzero kernel H(J2).
The two-step self-summand in (6) proves

```text
pd_Lambda H(S2)=infinity,       gldim Lambda=infinity.
```

Here H(S2) is not the old simple: it has one-dimensional components
at P2 and at E, with the latter arising from the projection E→P2.
The argument uses its actual projective-resolution prefix, not a claim
that it is simple and not the one-pair common-channel closure.

## 5. First new-simple and old-simple maps

Let Pi_E=H(E) and let S_E be its simple top. Every radical endomorphism
of E is a map P2→ann_M E, by (3), and therefore factors through the
ordinary projective cover of ann_M E. All old-to-E maps do so as well.
Use the cover

```text
Qann=P0 ⊕ (P2^3⊕P0) ⊕ (P0^2⊕P1) → P0⊕K1⊕J2,
```

whose blocks are respectively the identity, the columns (a',c,d,u10),
and the columns (v,epsilon v,u). Follow it by inclusion in E.
Its H-image is exactly rad Pi_E, and its source is
P0^4⊕P1⊕P2^3. Thus the new simple has the exact prefix

```text
0→H(Omega_R K1⊕Omega_R J2)→H(Qann)→H(E)→S_E→0.    (8)
```

Its second kernel contains H(S2), so S_E also has infinite projective
dimension. This is an explicit approximation, not merely a dimension
calculation.

For old vertices 0 and 1, all E→P_i maps factor through P2 and are
radical. Since Hom_R(S0⊕S1,rad P_i)=0, their ordinary radical covers
remain H-surjective. In particular the old simple at P0 has prefix

```text
0→H(J1,*⊕S2^2)→H(P1)^2 --H(a,b)→H(P0)→S_0^old→0.
```

The kernel description is the literal old (a,b)-kernel from
[`composite-neutral/RESULT.md`](2026-10-24-135854-euler-neutral-composite-and-its-surviving-simple.md),
Section 4. For the old simple at P1 the cover is (a',c,d,u10):
P2^3⊕P0→K1, giving second kernel H(Omega_R K1).

At old vertex 2 the first approximation is instead the projection
E→P2. Its H-image is rad H(P2): its new-source component supplies
all Hom(E,P2), while old radical maps land in J2 and lift into the
annihilator of E. An old identity cannot lift because any P2→E lands
in ann_M E and its last component lies in J2. Its B-kernel is
P0⊕P1 with the first channel still acting and the second channel zero.
This describes the first old-simple2 kernel without identifying it
with the different module H(S2) used in (6).

## 6. Exact scope of the failure

The shared middle projective really forces the channel scalars to agree,
and it produces the predicted basic determinant-negative endomorphism
algebra. Its failure is nevertheless explicit: on the two inflated
modules S2 and rad P2, every new-source map still factors through the
old projective P2. Their old two-step split source kernel is therefore
untouched by the actual approximation maps.

This closes only the specified shared-middle construction. No source
variation or additional channel is proposed or tested in this note.

## Canonical implications

This is a different evaluation action with two channels sharing a projective middle term. The actual displayed determinant-negative endomorphism algebra remains singular, by its own old-module recurrence. No extension of the common-action theorem to all shared-middle actions is asserted.
