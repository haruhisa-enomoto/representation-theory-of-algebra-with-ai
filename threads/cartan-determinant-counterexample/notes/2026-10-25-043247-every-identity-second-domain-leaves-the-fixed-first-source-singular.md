# Every identity second domain is singular for the fixed opposite-corner source

Date: 2026-10-25T04:32:47+09:00
Agent: `/root` and
`/root/graded_realization`. The parent supplied the successive-defect
synthesis; the graded agent constructed the general target comparison,
its actual kernel maps, and the proof below. The fixed ordinary source
maps are the earlier constructing inputs cited explicitly. Status:
`proved/agent` over Q, not independently audited or owner-checked.
No computation is used, and no finite-global-dimension conclusion is
inferred from a coefficient algebra or a Cartan determinant.

## 1. Exact scope and statement

Fix any positive m and the opposite-corner first source

```text
0 -> K=B_b -> U=U_m --q--> W=W_m -> 0.
```

It is the source in
[OPPOSITE-CORNER-PUSHOUT-AND-Z-BOUNDARY.md](2026-10-25-032359-an-opposite-corner-pushout-reverses-the-incoming-hom-defect.md).
Its coefficient algebra, active terminal actions, nonzero opposite-corner
element r, and tower attachment are unchanged. Let D be any nonzero
finite-dimensional right R-module, with no indecomposability or
projective-dimension restriction. Put

```text
B_D=R semidirect Hom_k(D,K),
E_D=U(first)+D(second),       (u,t)theta=(theta(t),0),
G_D=R+Z+S2+E_D,       Gamma_D=End_(B_D)(G_D),
H=Hom_(B_D)(G_D,-).
```

Then Gamma_D has infinite global dimension.

The conclusion is uniform in m and D within this fixed first-source
construction. It is not a theorem about every epimorphism U->W, every
quotient replacing the identity on D, or every evaluation bimodule.

We use right Gamma_D-modules H(Y), with the action by precomposition.
All ordinary R-modules below are inflated B_D-modules unless an action
is specified. The coefficient field is Q throughout.

## 2. A general target comparison with actual kernel maps

The following construction applies to any inflated target Y. Suppose

```text
pi:Q->Y,       Q in add(R+Z+S2),
```

is an ordinary epimorphism which is full on the inflated source
R+Z+S2, and suppose every W->Y map lifts pi. Write L=ker pi and
choose representatives delta_1,...,delta_s for a k-basis of

```text
F_pi(D,Y)=Hom_R(D,Y)/pi Hom_R(D,Q).                     (1)
```

Define the B_D-map

```text
P:Q+E_D^s->Y,
P(z,(u_j,t_j)_j)=pi(z)+sum_j delta_j(t_j).              (2)
```

This is full for G_D. The old inflated maps lift pi. Every map
E_D->Y factors the quotient E_D/E_DM_D=W+D. Its W part lifts pi
by hypothesis, and its D part lifts (2) by the defining basis (1).
The latter lifts are either the scalar identity on the assigned
E_D copy or a map through the inflated Q.

There is a natural exact projective presentation

```text
0 -> H(L)+H(U)^s -> H(Q)+H(E_D)^s -> H(Y) -> 0.         (3)
```

Here is the kernel identification. The literal B_D-kernel of (2)
has equation pi(z)+sum delta_j(t_j)=0 and retains evaluation from
t_j into the j-th K inside U_j. An E_D map into that kernel has
scalar operators lambda_j in its E_D components, because the
complete endomorphism blocks are

```text
lambda id + [ a q   b ],       a:W->U, b:D->U.
            [  0    0 ]
```

If b_0:D->Q is the second part of its Q component, its second-D
kernel equation is

```text
pi b_0+sum_j lambda_j delta_j=0.
```

Independence in (1) forces all lambda_j=0. Therefore all E_D maps
into the kernel land in its annihilator, and the other sources are
inflated and do so automatically. That annihilator is literally
L+U^s: set every t_j=0 and require pi(z)=0. The first map in (3)
is its ordinary inclusion in Q+E_D^s. This proves (3) as an actual
map sequence, without identifying the entire B_D-kernel with an
inflated module.

Minimality of pi or of (2) is not needed. In particular, whenever
u=pd H(U)>=1 is finite and s>0, (3) gives

```text
pd H(Y)>=u+1.                                         (4)
```

If s=0, pi itself is full for G_D. Both alternatives follow from
actual Hom maps, rather than from the dimension of a proposed
syzygy.

## 3. Evaluator looplessness forces the U cover to stay full

The companion
[EVALUATOR-LOOPS-AND-SECOND-DOMAIN-RETURNS.md](2026-10-25-043247-second-domain-maps-give-exact-evaluator-loops-and-kernel-returns.md), Sections 1--3,
proves split localness of E_D for every such D and the exact loop
space

```text
e_E(rad Gamma_D/rad^2 Gamma_D)e_E
   =Hom_R(D,U)/[R+Z+S2](D,U).                          (5)
```

The proof uses the supplied factorization Hom_R(W,U)=[add R] and
actual multiplication of the displayed first-row endomorphism blocks.
Products through the old generators are exactly the indicated
factorizations. Thus (5) is an evaluator loop calculation in the
whole endomorphism algebra, not a singularity claim about a quotient.

Suppose, toward a contradiction, that Gamma_D has finite global
dimension. The strong no-loop theorem for its one-dimensional
evaluator simple forces (5) to vanish. Consequently every D->U
map factors R+Z+S2. All maps from those old sources to U lift its
ordinary cover p_U:P_W->U. Maps W->U factor R and lift as well.
It follows that p_U is full for the changed G_D.

The source and its kernel are

```text
P_W=P0+P2_C+P2_D+P2^m,
J_U=ker p_U=X+J_(1-f)+S2^(m-1).                        (6)
```

The supplied graph inclusion sends the X component eta to

```text
(-P0(r eta),-C h eta,D eta,-Y_m f eta),
```

the J_(1-f) component to its C coefficient row, and the simple
components to Y_i z-Y_(i-1)f for i>=2. All these vectors lie in
the ordinary radical of P_W. Thus p_U is an ordinary minimal
projective cover and remains right minimal as a B_D-map between
these inflated modules. Once fullness is known, H(p_U) is a
projective cover.

Its kernel H(J_U) is nonzero: J_U contains the nonzero inflated
module X and evaluation on R detects it. Therefore

```text
u=pd H(U)>=1.                                         (7)
```

Set x0=pd H(X) and j=pd H(J_(1-f)). The full projective sequence
from (6) implies

```text
u>=x0+1.                                              (8)
```

For x0>0 this is dimension shift from the nonprojective kernel
summand H(X); for x0=0 it is exactly (7). This elementary bootstrap
does not require minimality of any later coefficient-row cover.

## 4. Successive defects into X and R0 cannot occur

Use the fixed ordinary X approximation

```text
pi_X:Q_X=U_X+Z+S2^d->X,
U_X=(I tensor_k P0)+P1,
L_X=ker pi_X=R1+R0+B01^(d-2)+S2,                       (9)
```

where R_i=rad P_i and B01=ker[P0->(k,k,0;a=1,b=0)].
Its explicit graph maps are in
[EVALUATOR-SIMPLE-AND-FIRST-SOURCE-COVER.md](2026-10-25-032359-the-identity-domain-source-has-full-first-source-and-simple-covers.md).
The source is in add(R+Z+S2), and the supplied maps prove fullness
on R+Z+S2 and lifting of all W->X maps. These facts depend on the
fixed first source, not on the new D.

Apply Section 2 to (9). A nonzero defect (1) would give
x0>=u+1 by (4), contradicting (8). Thus that defect is zero and
pi_X is full for the current G_D.

Next use

```text
pi_0:P1^2 --(a,b)-->R0,
L_0=ker pi_0=J_(1-f)+A.                                (10)
```

The supplied old projective, path, socle, and W lifts make (10)
eligible for Section 2 as well. Write r0=pd H(R0). If its new
D defect were nonzero, (4) would give r0>=u+1>=2. The now-full
sequence (9), whose kernel contains H(R0), would then imply
x0>=r0+1. Together with (8), this is impossible. Therefore
pi_0 is full for the changed generator too.

No finite projective dimension of D has been used to obtain these
lifts. Under the finite-global-dimension assumption, a failure of
either lift would create the opposing dimension shifts in (3).

## 5. New maps into A are also forced to lift

Let n=m+1. The actual fixed maps psi_i:U->A are induced by the
quotient W->A and the m tower-to-d maps. Define

```text
Psi=sum_i psi_i:U^n->A,       C_A=ker Psi.               (11)
```

The supplied attached-row calculation proves that these maps
cover every old inflated and every first-W map into A, and that
their n directed head classes are independent. The general
second-domain calculation in the companion criterion, Section 4,
therefore gives a full minimal projective cover with exact kernel

```text
0 -> H(C_A)+H(U)^s_A
  -> H(E_D)^(n+s_A) -> H(A) -> 0,
s_A=dim coker[Hom_R(D,U^n) --Psi--> Hom_R(D,A)].         (12)
```

Its kernel map is obtained by the same scalar-operator argument
as Section 2, with the fixed first-family head classes treated
first. In particular, the U summands in (12) are actual represented
annihilator summands, not a proposed splitting of the whole
B_D-kernel.

Write a0=pd H(A). If s_A>0, (7) and (12) give a0>=u+1>=2.
The now-full (10) then gives r0>=a0+1, and the now-full (9)
gives x0>=r0+1. These inequalities contradict (8). Hence s_A=0.

The cover in (12) now has the original n first-family maps and
kernel H(C_A). It is minimal. Moreover C_A is nonzero: it contains
the ordinary kernel of psi_0:U->A, which is R0+Ytilde as recalled
below. Evaluation on R detects this submodule. Thus

```text
a0>=1,       pd H(C_A)=a0-1.                           (13)
```

Using (10), (9), and (8), in that order, gives

```text
r0>=a0+1>=2,
x0>=r0+1,
u>=r0+2,
pd H(C_A)=a0-1<=r0-2.                                 (14)
```

Only the A cover and the U cover were asserted minimal. The
other shifts in (14) use nonprojective kernel summands and remain
valid for their full nonminimal presentations.

## 6. The final tower defect has two incompatible degrees

The unchanged ordinary kernel C_A has the exact sequence

```text
0 -> R0+Ytilde -> C_A -> U^m -> 0,
Ytilde=P2^m/<Y_i z-Y_(i-1)f : 2<=i<=m>.                (15)
```

This is the actual coupled-kernel construction in
[A-APPROXIMATION-AND-DEGREE-OBSTRUCTION.md](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md),
Sections 3--4. Its explicit graph map lifts each P_W^m tuple to
C_A. Since Section 3 proved that p_U:P_W->U is full for the
current G_D, those same graph lifts prove that (15) is H-exact:

```text
0 -> H(R0)+H(Ytilde) -> H(C_A) -> H(U)^m -> 0.           (16)
```

This step does not assume a new D->Ytilde lift. It uses only the
already proved D->U lifting from the exact loop-space calculation.

Now consider the separate ordinary sequence

```text
0 -> S2^(m-1) -> P2^m --pi_Y-->Ytilde -> 0.             (17)
```

Its old inflated and W lifts are constructed in Section 5 of the
same source note. Apply the general target comparison of Section 2
to (17). If its D defect vanishes, it is full and

```text
y0=pd H(Ytilde)<=1.
```

If its D defect has positive dimension s_Y, its actual projective
kernel under H is

```text
H(S2)^(m-1)+H(U)^s_Y.
```

Since u>=1 and H(S2) is projective, dimension shift gives exactly
y0=u+1. Thus the two exhaustive alternatives are

```text
y0<=1  or  y0=u+1.                                    (18)
```

On the other hand, (14) gives

```text
pd H(C_A)<=r0-2<u-1,       pd H(U)^m=u,
```

where m>=1. The elementary projective-dimension comparison in
(16) forces

```text
pd(H(R0)+H(Ytilde))=u-1.
```

Since r0<=u-2, this equality forces y0=u-1. By (14), u>=4,
so y0=u-1>=3. This contradicts both alternatives in (18).
The finite-global-dimension assumption is therefore false.

## 7. What this construction closes

The proof permits arbitrary finite direct sums and arbitrary
ordinary extensions in the nonzero second domain D. Such changes
cannot repair this fixed identity-second evaluator. If a stable
map D->U survives, it is an actual evaluator loop. If none survives,
the general full comparison turns each possible remaining lifting
defect into H(U) summands, and the sequence of targets X, R0, A,
and Ytilde gives the contradiction above.

The fixed first epimorphism q:U_m->W_m, its graph kernel (6), the
ordinary target sequences (9)--(11), and the coupled extension
(15) are load-bearing. Changing the first source, changing the
second map away from the identity, or replacing full k-linear
evaluation requires new maps and is outside this theorem. The
counterexample goal itself remains open.

## Provenance

Promoted by /root from the frozen constructing proof. Original SHA256: `db6984f65bca7d8ba125c26bc11d1ecdc41fccb3abb22c49df8d8f79db2e6b76`. No independent mathematical audit was performed.
