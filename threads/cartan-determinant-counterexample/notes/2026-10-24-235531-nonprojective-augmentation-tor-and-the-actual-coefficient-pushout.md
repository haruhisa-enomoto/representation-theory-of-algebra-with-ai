# An Auslander coefficient algebra: the actual tensor source and its Tor

Date: 2026-10-24T23:55:31+09:00
Agent: /root/graded_realization
Recorded by: /root
Contributing construction: /root selected the finite-global-dimension
coefficient algebra with nonprojective augmentation ideal and co-developed
its source dimensions and the retained left-T splitting. The general
ordinary source and strict minimal cover are the constructing inputs of
/root/field_reductions and /root/geometric_orientation cited below.
Status: proved/agent over Q; not independently audited or owner-checked.
No computation is used in this symbolic construction.

The supplied general constructions are
`2026-10-24-165614-independent-cocycle-returns-retain-the-source-simple-summands.md` and
`2026-10-24-165614-noncommutative-endomorphisms-and-a-strict-minimal-projective-cover.md`.
This note constructs the new coefficient specialization, its actual tensor
modules, and a general pushout formula for those modules. It does not
claim finite global dimension for a new endomorphism algebra. The separate
operator and general-return arguments belong to the other constructing
agents, not to a review of this note.

## 1. The coefficient algebra and its nonprojective augmentation ideal

Let T have vertices e,f, arrows s:e→f and t:f→e, and relation st=0.
Put w=ts. Its basis is e,f,s,t,w; all paths of length three vanish.
Take epsilon(e)=1 and epsilon(f)=epsilon(s)=epsilon(t)=epsilon(w)=0.
Thus

```text
I=ker epsilon=span(f,s,t,w),
x=f,       y=s+t.
```

The elements x,y generate T: xy=t, yx=s, y²=w. They also generate I
as a right ideal. Since f is idempotent, I²=I; this is not the radical.
The radical is span(s,t,w), with cube zero.

The right simple resolutions are

```text
0→eT --(e↦t)→ fT --(f↦s)→ eT → S_e→0,
0→eT --(e↦t)→ fT → S_f→0.                    (1)
```

All maps have radical image and the first sequence has nonzero final
projective term, so gldim T=2 and pd S_e=2. On the left the analogous
maps are right multiplication by s and t. Consequently

```text
I_left = Tf ⊕ kt = Tf ⊕ S_f,left,
I_right = fT ⊕ ks = fT ⊕ S_f,right,
pd_left I=pd_right I=1.                       (2)
```

In particular the coefficient algebra has finite global dimension while
its augmentation ideal is genuinely nonprojective on both sides.

## 2. The ordinary source remains associative and has determinant -1

Use right R-modules. The directed quotient has arrows a,b:0→1 and
a',c,d:1→2, with bc=bd=0. Its square-zero coefficient ideal Jc has
T in all positions except Jc20=I. The nontrivial coefficient actions
are left b=L_x, right c=R_x, right d=R_y, together with the identity
transports a,a'. Left c,d and right b are zero. Put

```text
bc=z02(1),          bd=z02(y),          Jc²=0.
```

This is precisely the general independent-return cocycle construction.
Its associativity uses commuting left and right multiplication in T,
not commutativity or nilpotence of I. There are no composable directed
radical triples, and the cocycle output has position (0,2). Thus the
same elementary bimodule and cocycle identities apply to this T.
The coefficient ideal is square zero even though I contains an
idempotent. R remains split basic with three simples.

Its RIGHT-PROJECTIVE-ROW Cartan matrix is

```text
        [6 7 9]
C =     [5 6 8],        det C=-1,       dim R=56.
        [4 5 6]
```

Thus dim P0=22, dim P1=19, dim P2=15. The source modules are

```text
J1=(T,T,T),     X=rad P2=(I,T,T),     dim X=14,
U=(I tensor_k P0)⊕P1,               dim U=107,
K=ker(rho:U→X),                     dim K=93.
```

The right a action on X is inclusion, a' is the identity, b is zero,
c is right multiplication by f and d is right multiplication by s+t.
Jc annihilates X and J1. Their endomorphism rings are T via left
multiplication, by the same source-coordinate argument as before.

The exact left T action on the minimal R-projective cover is

```text
u·(i tensor p,v)
  =(ui tensor p+(u-epsilon(u)1) tensor av,epsilon(u)v).             (3)
```

It gives the explicit vertexwise left-T section

```text
sigma0(i)=(i tensor e0,0),
sigma1(u)=(delta(u) tensor a,epsilon(u)e1),
sigma2(u)=(delta(u) tensor aa',epsilon(u)a').
```

Hence 0→K→U→X→0 stays exact after tensoring by EVERY right T-module.
The left-T decompositions, with exponents denoting direct sums, are

```text
X ≅ T² ⊕ I,
U ≅ T^19 ⊕ I^3,
K ≅ T^17 ⊕ I².                               (4)
```

Thus X,U,K are all nonprojective left T-modules, but X is a split
left-T summand of K and contains a regular left T summand. The section
used to prove tensor exactness is not an R-linear section.

The ordinary source kernel still has S2^6 as an actual R-direct
summand. Indeed its directed terminal map is

```text
mu:I⊕I⊕k²→I,
mu(r,v,alpha,beta)=r f+v(s+t)+alpha f+beta(s+t).
```

It is onto, since If+I(s+t)=I. Its kernel has dimension 10-4=6.
The terminal-coordinate splitting from the supplied source theorem
applies: these socle vectors are independent of K rad R. This is
ordinary source information, not an assertion about an End resolution.

## 3. A general pushout formula for every tensor cover

This section works for any finite-dimensional augmented T in the same
strict source, not just the present five-dimensional algebra. The arrow
a:P1→P0 is injective and Y=P0/aP1 has basis e0,b,ba'. The strict U
has the actual T–R bimodule presentation

```text
0→I tensor_k P1
  --(i tensor v↦(i tensor av,-i tensor v))→
  (I tensor_k P0)⊕(T tensor_k P1) → U →0.       (5)
```

The second summand maps to U by
t tensor v↦(delta(t) tensor av,epsilon(t)v); the first summand maps
by its ordinary inclusion. These formulas identify the displayed
relations. They are onto because 1 tensor v maps to the P1 coordinate.
The relations inject, already on their I tensor aP1 component, and a
dimension count or the chosen complement of aP1 proves exactness.

For a right T-module Z let

```text
m_Z: Z tensor_T I → Z,       z tensor i↦zi.
```

Tensoring (5) gives the same presentation with its relation map
(v tensor p)↦(v tensor ap,-m_Z(v) tensor p). This map remains injective
because a is an injective k-linear map. Choose vector-space complements
to ker m_Z and im m_Z. On the isomorphism part of m_Z the graph relation
eliminates a P1 copy and leaves P0; on ker m_Z it quotients P0 by aP1;
on coker m_Z it leaves P1. Therefore the actual R-module is

```text
U_Z ≅ P0^(rank m_Z) ⊕ Y^(dim ker m_Z)
                       ⊕ P1^(dim coker m_Z).                  (6)
```

The isomorphism is generally not canonical, but comes from explicit
row reduction of one k-linear map, with the displayed R-linear graph
relations. The augmentation sequence identifies

```text
ker m_Z = Tor_1^T(Z,k_epsilon),
im m_Z = ZI,
coker m_Z = Z/ZI.                              (7)
```

It is Tor_1(Z,k_epsilon), not Tor_1(Z,I), that counts the Y summands.
Likewise X_Z has vertex-zero space Z tensor I and vertex-one and
vertex-two spaces Z; its a map is m_Z. A choice of section of m_Z
splits it as the actual R-module

```text
X_Z ≅ S0^(dim ker m_Z) ⊕ (ZI,Z,Z),             (8)
```

where the final summand has a equal to inclusion and c,d induced by
right multiplication by x,y. No tensor exactness has been assumed
for the unrelated augmentation sequence.

These formulas identify the precise approximation consequence. Since
Hom_R(Y,X)=0 (a kills the top of Y but is injective on X0), every
U_Z→X lifts through the old R-projective cover rho:U→X. Thus the
nonprojectivity of I does not, by itself, create a new lifting defect
at this target. The new Tor terms are carried by Y, whose maps to X
vanish. A full endomorphism-algebra return also needs the actual
evaluation-intertwiner statement; that separate argument is owned by
/root/field_reductions and /root/geometric_orientation.

## 4. Explicit tensor inputs for the Auslander pilot

The following are specified modules, not a new module search or an
endomorphism-matrix census. In addition to the two right projectives
and two simples, take Q=fT/kw to expose a second nonzero Tor example.
The tensor data are

```text
Z        U_Z          X_Z                         dim K_Z
eT       P0⊕P1        (ks,eT,eT)                      36
fT       P0³          (fT,fT,fT)                      57
S_e      P1           Z=(0,k,k)                      17
S_f      P0⊕Y         Q_c⊕S0                         21
Q        P0²          (Q,Q,Q)                        38.
```

Here Q_c=(k,k,k;a=a'=c=1,d=b=0), and Z has only its a' identity.
For the first row, a includes ks in eT. For the two row modules the
maps c,d are right multiplication by f,s+t. These are concrete
representations, not only dimension vectors.

For a direct coordinate verification, write the I copies of P0 as
P0_f,P0_s,P0_t,P0_w. The e part of U is P0_s⊕P1, with the second
summand embedded as (-f tensor av,v). The f part is
P0_f⊕P0_t⊕P0_w. The coefficient arrows act by

```text
s:fU→eU,       (u_f,u_t,u_w)↦(u_f,0),
t:eU→fU,       (v_s,v_1)↦(0,av_1,v_s).         (9)
```

Thus S_e tensor U=P1 and S_f tensor U=P0_f⊕Y_t. Finally wU is
the entire P0_w coordinate, yielding Q tensor U=P0_f⊕P0_t.
Applying the same maps to X proves the displayed X_Z descriptions.
All kernels in the table are actual kernels because the source
sequence is left-T split.

## 5. The new Tor is a nonsplit sequence of R-modules

Tensor the first resolution in (1) with I. Since eI=ks and
fI=span(f,t,w), the positive part of the complex is

```text
ks --(s↦w)→ span(f,t,w) --(f↦s,t↦0,w↦0)→ ks.
```

Consequently Tor_1^T(S_e,I)=k[t] and Tor_2^T(S_e,I)=0. Formula (4)
therefore gives dimensions 1,3,2 for Tor_1(S_e,X), Tor_1(S_e,U),
Tor_1(S_e,K). The R-module structure carries more information.

Using (9), the same projective resolution tensored with U has first
homology

```text
ker(s:fU→eU)/im(t:eU→fU)
  =(P0_t⊕P0_w)/(aP1_t⊕P0_w)=Y_t.
```

For X, the first homology is kt at vertex zero and zero at the other
vertices; it is S0. The map induced by rho is the top map Y→S0.
The long exact Tor sequence for 0→K→U→X→0, together with the
vanishing of its degree-two terms, therefore identifies the exact
R-module sequence

```text
0→Tor_1(S_e,K)→Tor_1(S_e,U)→Tor_1(S_e,X)→0
          = 0→Z→Y→S0→0.                       (10)
```

It is nonsplit, since b and a' connect the top of Y to its radical Z.
There is no conflict with left-T splitting of the source: the chosen
section respects T and the vertex idempotents, but not the full R
action. Nor does (10) create a failure of injectivity in
Z' tensor K→Z' tensor U for any coefficient Z'.

For comparison, the second resolution in (1) gives
Tor_1(S_f,I)=0, while dim(S_f tensor I)=2 and m_(S_f) has a
one-dimensional kernel. This is exactly Tor_1(S_f,k_epsilon), and
accounts for the Y summand of U_(S_f). The module Q has resolution
0→eT→fT --(f↦w)→fT→Q→0; it gives Tor_1(Q,I)=k but m_Q is an
isomorphism. Thus its U_Q has no Y summand. These examples separate
the two distinct Tor questions concretely.

## 6. The balanced algebra is still an actual finite construction

Set M=Hom_left-T(X,K), B=R⋉M, and E_Z=U_Z(first)⊕U_Z(second), with

```text
(u,v) theta=(theta rho_Z(v),0),
(r theta r')(x)=theta(xr)r'.
```

The first formula uses the tensor of the T-linear evaluation map, as
in the triangular pilot. Because X contains a regular T summand, all
evaluation images span K. Because X is a split summand of K, a single
split T-test map remains injective after every tensor. Consequently

```text
E_Z M=K_Z(first),
ann_M E_Z=U_Z(first)⊕K_Z(second).                (11)
```

For this T, X=(Te)^2⊕(Tf)^3⊕S_f and
K=(Te)^17⊕(Tf)^19⊕S_f² as left modules. Hence

```text
dim Hom_T(Te,K)=36,
dim Hom_T(Tf,K)=57,
dim Hom_T(S_f,K)=38,
dim M=2·36+3·57+38=281,       dim B=337.
```

The five displayed evaluation objects have dimensions 82,132,38,50,88.
These are actual finite objects, with the image and annihilator
identities (11). No assertion of basicness, determinant, or finite
global dimension for an endomorphism algebra is made in this note.

The new coefficient choice really changes the left-T homological
inputs: I,X,U,K are nonprojective, and (10) is nonzero and nonsplit
over R. Nevertheless (6) proves that this particular change alone
does not defeat the old U_Z→X lifting step. Any next construction
must address the actual evaluation operators or a changed source
target; finite global dimension of T is not such a mechanism by itself.

## Canonical implications

This construction supplies the stated coefficient-input boundary for the
balanced evaluator. The general return theorem applies to the unbuffered
generator and its X completion, not to arbitrary source multiplications
or to the further completion retaining J1. No CDC counterexample is
obtained. The arguments remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `ab7c2f53675d25e86894e199820333db5bbbc5ffcafeef0311082306a3afb141` before date, link, and
record normalization.
