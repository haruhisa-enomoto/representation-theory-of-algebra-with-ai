# The two-vertex row defect and its actual projective prefix

Date: 2026-10-25T00:58:12+09:00
Agent: /root/graded_realization
Recorded by: /root
Constructing attribution: /root/graded_realization.
Coauthor construction: /root selected the defect of the full augmentation
row cover as the next homological discriminator. Source eligibility and
the coefficient simple resolution are supplied by the parent and the
other constructing agents in the notes cited below. Status: proved/agent
over Q; not independently audited or owner-checked. No computation is used.

This note concerns the idempotent-action repair u=f,v=h with the regular
coefficient family and the retained path module. It calculates the defect
as an actual module over the final endomorphism algebra. It does not claim
that its subsequent resolution terminates or is periodic.

## 1. Source and notation

Use the coefficient T, augmentation D and primitive label f of
`2026-10-25-005812-an-idempotent-terminal-action-removes-the-loop-but-retains-a-derived-socle-defect.md`. The source R has
right c=R_x,d=R_y and left b=L_x,c=L_f,d=L_h. Put

```text
G=R_inflated ⊕ direct sum_i E_(P_i) ⊕ Z,
Lambda=End_B(G),       H=Hom_B(G,-),
Z=(0,k,k;a'=1,c=d=0),
Q_a=(k,k,k;a=a'=1,c=d=0),
R0=rad P0.
```

Here P_i in E_(P_i) are the indecomposable right coefficient projectives;
P0,P1,P2 without a coefficient subscript are the ordinary R-projectives.
Write E_f for the evaluator corresponding to fT. The augmentation label
has multiplicity one. The source operator theorem and basicness are
constructing inputs, not new assertions inferred from the calculations
below.

For projective coefficient P_i, the strict-source tensor module U_i is
R-projective and decomposes as copies of P0 plus c_i copies of P1,
where c_i=dim Hom_T(P_i,D)=delta_(i,f). Moreover
X_i=(P_i I,P_i,P_i), with its a inclusion. In particular

```text
Hom_R(X_i,Z)=Hom_T(P_i,D),
Hom_R(U_i,Z)=k^(c_i).                          (1)
```

The two summands of Hom_B(E_i,Z) are its first-X_i and second-U_i
quotient components. They must be distinguished when computing lifts.

## 2. The maps whose cokernel defines F

Let tau:P0→Q_a send e0 to 1, and let j:Z→Q_a be the radical-chain
inclusion. The restriction of tau to R0 has image jZ. Let

```text
q:R0→Z,       j q=tau|R0.
```

It sends a,aa' to the two chain generators and kills b,ba',ac,ad
and all coefficient rows. Let pi:P1→Z be the ordinary path cover.
Then q a=pi, where a:P1→R0 is the old arrow inclusion. Define

```text
F=coker[H(q):H(R0)→H(Z)].                      (2)
```

Maps from ordinary R-projectives lift through q, since it is onto.
A map X_i→R0 has coefficient-row image, hence its composite with q
is zero. The same holds for a map Z→R0. For the latter claim, write
the possible vertex-one image as lambda a+mu b+z01(t). The c,d
relations first force lambda=0, then mu·1+tx=0. Applying epsilon
forces mu=0, so only coefficient rows remain.

In contrast, the second quotient component U_i of E_i DOES lift
onto Hom(U_i,Z). It is R-projective, so every U_i→Z lifts through
pi:P1→Z and then through a:P1→R0. This is an actual B-map from E_i,
since projection to its second U_i copy kills the evaluation image.
Thus one of the two E_f directions lifts, rather than neither.

Consequently F has exactly the following nonzero components:

```text
F(E_f)=k,       F(Z)=k.                        (3)
```

The E_f component is represented by the FIRST quotient map
r:E_f→X_f→Z, using coefficient augmentation. The Z component is
represented by id_Z. Every old R component and every other E_i
component is zero.

## 3. All actions of the two-vertex defect

Precomposition by r:E_f→Z sends the class of id_Z to the nonzero
class of r. Thus it gives the identity action

```text
F(Z) --r*→ F(E_f).                             (4)
```

For any map b:Z→E_f, the composite rb is zero: b lands in the
annihilator U_f(first)⊕K_f(second), maps Z→U_f are coefficient-valued,
and rho_f kills those rows. Hence the opposite action is zero.

An endomorphism of E_f acts on the missing first-X_f component through
its coefficient operator in End_T(fT)=fTf=k. Its zero-operator part
has zero first contribution, while any second-U_f contribution lies
in the lifted line already removed in (2). Thus the radical of
End_B(E_f) acts by zero. End_B(Z)=k acts by scalars. Maps through
all other vertices act by zero because their F components are zero.
This proves the complete module description, including all correction
maps, and gives the exact nonsplit sequence

```text
0→s_(E_f)→F→s_Z→0.                            (5)
```

It is nonsplit by (4). In particular F is a brick; it is not a direct
sum inferred from its dimension vector.

## 4. The projective prefix

The image of H(q) is exactly the image of H(pi):H(P1)→H(Z).
The inclusion follows from q a=pi. Conversely, old projective-source
maps in the image lift through P1, all first-X_i and retained-Z
composites are zero, and every second-U_i composite lifts through
P1 by its projectivity. Hence

```text
0→H(K_Z)→H(P1) --H(pi)→ H(Z)→F→0,             (6)
K_Z=ker(P1→Z).
```

Both displayed projective maps are minimal: H(Z) is indecomposable
and F has top s_Z; its nonzero kernel is generated by the P1 path
cover, whose kernel lies in the radical of the indecomposable H(P1).
Thus the second projective kernel of F is exactly H(K_Z).

The supplied coefficient resolution has Tor_1^T(D,D_left)=0, so
D tensor_T I=I/I²=0. The strict source therefore gives U_D=P1 and
X_D=Z. Its tensor-exact kernel identifies

```text
K_Z=K_D,       Omega_Lambda² F=H(K_D).          (7)
```

As an ordinary R-module, K_D is the active-terminal extension
0→J1→K_D→S2²→0, with terminal products c·J=fJ and d·J=hJ.
No old split J1⊕S2² formula is used.

## 5. Relation to the full augmentation row

The actual map (tau,j):P0⊕Z→Q_a is a full right add(G)-approximation.
Its kernel is R0, by the graph r↦(r,-q(r)). Old projective maps
lift. Every first-X_i map to Q_a has image in its radical Z and
factors through j, because the corresponding coefficient map P_i→D
kills P_iI. Every second-U_i map lifts through projective P0⊕Z.
The retained Z maps are included explicitly. Hence

```text
0→H(R0)→H(P0)⊕H(Z)→H(Q_a)→0.                 (8)
```

Let K_D^+=ker(P0→Q_a), the full-row kernel in the carrier note.
The cokernel of H(P0)→H(Q_a) is the SAME F. Indeed the map from
H(Z) onto that cokernel has kernel im H(pi): old projective and
second-U_i maps lift through P0, while the first-X_f augmentation
and id_Z do not. Therefore the actual four-term sequence is

```text
0→H(K_D^+)→H(P0)→H(Q_a)→F→0.                 (9)
```

There is also the ordinary exact sequence

```text
0→K_D→K_D^+⊕P1 --(inclusion,a)→R0→0.          (10)
```

It is the pullback of R0→Z along pi:P1→Z. The equality of images
proved before (6) makes (10) H-exact. Equations (6), (8), (9), and
(10) connect the small defect to the exact ordinary carriers without
claiming that an R-epimorphism is automatically H-surjective.

These are finite projective-prefix and full-approximation statements.
They leave the projective dimension of H(K_D), and hence that of F,
unresolved. Finite global dimension of the coefficient algebra does
not by itself finish this relative resolution.

## Canonical implications

The original nilpotent-action encoded algebra is excluded by its actual
new-vertex loop. The specified idempotent-action repair has the same
Cartan matrix and determinant minus one; its global dimension remains
open. Quotient singularity and a conditional tensor splitting do not
settle that repaired algebra. These arguments remain proved/agent,
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `0a5b678315843f97ec0ac1300440bd1133b63c55c2cb8cff555b5bfe621f28f5` before date, link, and
record normalization.
