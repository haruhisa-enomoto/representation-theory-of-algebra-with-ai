# The attached-row kernel after retaining induced projectives

Date: 2026-10-25T03:44:00+09:00
Agent: `/root/graded_realization`.
Coauthor construction: `/root` proposed retaining the induced B-projectives
to change the sourcewise annihilator reduction. The identity-domain source
and its earlier exact approximation maps are supplied constructing inputs.
Status: `proved/agent` over Q, not independently audited or owner-checked.
No computation is used. This note does not transfer the previous
projective-dimension obstruction to the enlarged generator.

## 1. Changed generator and unchanged first approximation

Use the source from
[A-APPROXIMATION-AND-DEGREE-OBSTRUCTION.md](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md):

```text
D=A_C=A/kz_2, K=B_b, M=Hom_k(D,K), B=R semidirect M,
E=U_r(first)+D(second), (u,d)theta=(theta(d),0),
G=R+Z+S2+E, n=m+1.
```

Adjoin all induced projectives F_i=e_iB=P_i tensor_R B, and put
Gplus=G+F_0+F_1+F_2 and Hplus=Hom_B(Gplus,-). Their underlying
ordinary modules are P_i+e_iM; they are not the inflated P_i.

The constructed minimal approximation

```text
Theta:E^n->A
```

uses the first-quotient map W_m->A and the m maps sending one tower
head to d. It is still full for Gplus: the old sources were covered,
and every map F_i->A lifts through the B-epimorphism Theta because
F_i is B-projective. Right minimality is a property of this same
morphism and remains unchanged. In particular its Hplus sequence
is a projective cover with its actual B-kernel C:

```text
0 -> Hplus(C) -> Hplus(E)^n -> Hplus(A) -> 0.             (1)
```

## 2. The full B-kernel and the new visible quotient

Let C_A be the inflated ordinary kernel constructed previously:

```text
C_A=ker[U_r^n --sum psi_i-> A].
```

Every component of Theta is zero on the second D coordinate, so
the literal B-kernel has the following ordinary decomposition and
action:

```text
C_R=C_A+D^n,
(c,d_1,...,d_n)theta=(i_K theta(d_1),...,i_K theta(d_n),0).
                                                               (2)
```

Here i_K:K->U_r is the supplied kernel inclusion, placed in each
of the n first coordinates. Thus

```text
CM=K^n,       ann_M C=C_A.                              (3)
```

The old source calculation proved that every map from G into C
lands in C_A. This is false for the added sources. Evaluation on
F_i gives

```text
Hom_B(F_i,C)=C e_i,
Hom_B(F_i,C_A)=C_A e_i,
coker= (D e_i)^n.                                      (4)
```

The quotient Hplus(C)/Hplus(C_A) is therefore zero at every old
summand of G and equals (D e_i)^n at the induced-projective vertices.
Its action on the induced-projective corner is the usual action on
the inflated D^n; all components through the old vertices are zero.
These are consequences of the actual inclusion and precomposition,
not a dimension-based identification. In particular Hplus(C) cannot
be replaced by Hplus(C_A).

## 3. No literal induced-projective summand cancels from C

The ideal quotient of (2) is

```text
C/CM=ker[W_m^n->A]+D^n.                                (5)
```

The first kernel has an ordinary direct-sum description. In W_m put
t=D_head-Y_m. The supplied tower relations give t f=0, hence t z=0,
and the quotient j_A:W_m->A sends t to d. For each i define

```text
sigma_i:W_m->W_m,
Y_i head -> t, every other tower head and every Q_A head -> 0.
```

The products t f=t z=0 kill the tower relations and the f-row
attachments, so these are actual R-maps. If d_i:W_m->A is the
i-th tower-to-d map, then j_A sigma_i=d_i. The ordinary shear

```text
(w_0,w_1,...,w_m)
   |-> (w_0+sum_i sigma_i(w_i),w_1,...,w_m)
```

therefore identifies

```text
ker[W_m^n->A]=Y_m+W_m^m,
C/CM=Y_m+W_m^m+D^n.                                    (6)
```

The tower source proves that Y_m is split indecomposable and
nonprojective, and that W_m has no ordinary projective summand.
These are the supplied conclusions of
[COEFFICIENT-LINE-TOWER-AND-PUSHOUT-HOM.md](2026-10-25-020607-an-iterated-coefficient-line-extension-controls-the-quotient-hom-defect.md).
The small module D, of dimension vector (s,s,s+1), also has no
ordinary projective summand: s=297<d-1 and each P_i has every
coefficient vertex dimension at least d-1. Thus the right side
of (6) has no ordinary R-projective summand, by Krull--Schmidt.

If a B-projective F_i were a direct summand of C, applying the
additive functor (-)/(-M) would exhibit F_i/F_iM=P_i as an
ordinary direct summand of (6), a contradiction. Consequently C
has no nonzero B-projective direct summand. This excludes a literal
induced-projective cancellation; it does not exclude other changes
to its relative resolution.

## 4. A full comparison presentation and its exact new kernel

Let pi_D:P_D=Q_A->D be the ordinary projective cover, obtained by
following Q_A->A with the cut. Put

```text
F_D=P_D tensor_R B=F_0+F_2^2.
```

This is a retained B-projective. Its ordinary decomposition is
P_D+(P_D tensor_R M). The R-balanced evaluation map

```text
epsilon:P_D tensor_R M->K,
epsilon(p tensor theta)=theta(pi_D(p))                  (7)
```

is well-defined: epsilon(pr tensor theta)=theta(pi_D(p)r)
equals epsilon(p tensor r theta), using the left R action on M.
The adjoint B-map F_D->C in a chosen coordinate is

```text
(p,t) |-> (i_K epsilon(t), pi_D(p)).                    (8)
```

Together with inclusion of C_A this gives a B-epimorphism

```text
J:C_A+F_D^n->C,
J(c,(p_i,t_i)_i)=(c+(i_K epsilon(t_i))_i,(pi_D(p_i))_i).
                                                               (9)
```

It is full for Gplus. Every old source map into C is already
annihilator-valued and factors its C_A summand. Every new F_i
map lifts through (9), since F_i is projective and (9) is epic.
This is an explicit full comparison map; its C_A summand is not
asserted to be represented by a projective Gamma-plus module.

Write L_D=ker pi_D. The literal kernel of (9) is

```text
Omega_B(D)^n,
Omega_B(D)=L_D+(P_D tensor_R M)
              subset F_D,
(ell,t)theta=(0,ell tensor theta).                      (10)
```

Its embedding into C_A+F_D^n is

```text
((ell_i,t_i))_i |-> (-(i_K epsilon(t_i))_i,
                         (ell_i,t_i)_i).                (11)
```

Indeed pi_D(ell_i)=0 and the first-coordinate equation in (9)
forces the displayed negative evaluation. Formula (11) is
B-linear: epsilon(ell tensor theta)=theta(pi_D ell)=0.
Thus applying Hplus gives the exact sequence

```text
0 -> Hplus(Omega_B D)^n
  -> Hplus(C_A)+Hplus(F_D)^n -> Hplus(C) -> 0.           (12)
```

There is also an explicit ordinary identification of L_D. In
P2_C subset Q_A the coefficient vector z22(z) is killed by rad R
and maps to the nonzero z_2 in A. It spans a section of the extra
cut relation and intersects L_A trivially. Therefore

```text
L_D=L_A+S2_z=R0+X+J_(1-f)+S2_z.                         (13)
```

Equation (13) is only the ordinary first part of (10). The action
ell theta=ell tensor theta generally couples it to P_D tensor_R M;
neither an inflated splitting of Omega_B(D) nor a new recurrence
is inferred.

## 5. Exact boundary of this step

The ordinary full presentations of the inflated U_r,X,R0 and
Ytilde remain full after adjoining F_i, since each is an ordinary
epimorphism of inflated B-modules and B-projectives lift through
it. The changed statement is specifically (1): its kernel is
Hplus(C), with the nonzero induced-vertex quotient (4), instead
of Hplus(C_A). The former degree contradiction cannot be transferred
across this change. Sequence (12) records the additional module
which would have to be controlled in a continued resolution.

The parent subsequently obtained a nonunit Cartan factor for the
specified adjunction of all F_i. That separate basic matrix gate
stops deeper work on this adjunction. This note preserves only the
completed changed-kernel construction and does not claim a new
finite- or infinite-global-dimension theorem for it.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `4cbf95f035af2687eda075fa1284bf7c9b68702c4cb3368a198cde5dc90afe21`. No independent mathematical audit was performed.
