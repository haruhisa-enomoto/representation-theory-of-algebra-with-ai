# Changed head covers and a two-channel row return

Date: 2026-10-25T05:06:51+09:00
Agent: /root/graded_realization
Coauthor construction: `/root` proposed the second independent evaluator
and the changed B_b cover. The head extension and mixed maps are the
constructing input of `/root/geometric_orientation`; the independent-
channel Hom and minimal-kernel theorem is the constructing input of
`/root/field_reductions`. Status: `proved/agent` over Q, not independently
audited or owner-checked. No computation is used.

## 1. Sources and exact comparison inputs

Write U1=B_b, W1=R0, and T_b=ker[U1->S1 selecting a_N]. The
two sources are

```text
q1:U1->R0,       ker q1=S2_s,
q2:U2=V->W2=T_b, ker q2=S2_t.
```

The second source retains the coefficient row J, the b head,
and terminal aa',ac,ad,ba',s of T_b, and adds t. Its products are

```text
b c=J2(1)+t,       b d=J2(y)+s.
```

The new t and old s are independent. The literal R1 formed by
the coefficient row and aa',ac,ad embeds in V and maps isomorphically
to the corresponding R1 in T_b.

The source note is
`2026-10-25-050651-a-second-first-quotient-gives-a-complete-seven-object-negative-unit.md`.
It proves categorical radicalness of q1,q2, split localness of their
quotients, lifting of every radical endomorphism along q_i, and

```text
Hom_R(R0,V) is coefficient-valued,
Hom_R(T_b,B_b)=incl(T_b,B_b) End_R(T_b).                (1)
```

For nonzero domains D1,D2 use independent channels

```text
B=R semidirect (Hom_k(D1,S2_s)+Hom_k(D2,S2_t)),
E1=U1+D1, E2=U2+D2, G=R+Z+S2+E1+E2, H=Hom_B(G,-).
```

The supplied theorem
`2026-10-25-050651-independent-nonprojective-evaluators-have-exact-cross-maps-and-cartan-formulas.md`
gives split localness and

```text
Hom_B(E_i,E_j)=Hom_R(W_i+D_i,U_j) for i!=j.             (2)
```

Thus cross maps are annihilator-valued. For a full right-minimal
approximation of an inflated module, the same theorem gives
H(kernel)=H(ann kernel): only self components can have nonzero
scalar operators, and minimal class independence kills them.

## 2. Changed R0 and T_b prefixes

Every T_b->R0 map lifts q1. Explicitly its coefficient row has
a common scalar lambda; its b image is lambda b+v with vx=0,
and its s image is vy. Its four terminal heads have their common
scalar images plus arbitrary coefficient corrections. These are
exactly projections of endomorphisms of T_b included in B_b.

All inflated source maps lift q1. Maps R0->T_b are coefficient-
valued and lift q2 through P2_aa'; inflated maps lift q2 as well.
The base first-family approximations are consequently

```text
E1->R0,       E2->T_b.                                 (3)
```

For symbolic D_i complete the first map using second-only E_i
maps for a basis of Hom(D_i,R0)/q1 Hom(D_i,U1), of dimension s_i.
Complete the second using Hom(D_i,T_b)/q2 Hom(D_i,U2), of
dimension t_i. First quotient maps are supplied by (1) and the
radical lifts; cross maps use (2). These are full minimal covers.
Their natural represented kernels are

```text
H(S2_s)+H(U1)^s_1+H(U2)^s_2,
H(S2_t)+H(U1)^t_1+H(U2)^t_2.                           (4)
```

The scalar operator of a map into the base kernel would split
its nonsplit first extension; the other scalar operators vanish
by independence of the second classes. Thus (4) comes from the
literal annihilator kernel. With zero second defects both targets
have relative projective dimension one.

## 3. The new B_b cover and its actual kernel

The base map is

```text
Pi_b:P1_a+E2->B_b,
e1->a_N,
Pi_b|E2=incl(T_b,B_b) q2 on V, zero on D2.              (5)
```

The first-coordinate map P1+V->B_b is an ordinary epimorphism.
Projective maps lift it; coefficient path and simple maps lift
its coefficient rows and the literal s vector in V. First-R0
maps into B_b are coefficient-valued and lift P1_a. First-T_b
maps are covered by (1): the scalar inclusion uses E2 and the
radical endomorphisms lift q2. Thus the only missing maps in (5)
are second-domain maps.

Complete (5) by bases of

```text
Hom(D_i,B_b)/Pi_b Hom(D_i,P1+V),       dimension b_i.
```

The resulting represented kernel is

```text
H(R1+S2_t)+H(U1)^b_1+H(U2)^b_2.                        (6)
```

Indeed projection of ker[P1+V->B_b] onto P1 lands in R1, since
the a_N head cannot cancel with T_b. Its actual graph is

```text
(r,lambda) |-> (r,-a_N r+lambda t),
R1+S2_t -> ker[P1+V->B_b],                             (7)
```

using the literal R1 lift in V. Projection onto r and the
remaining t coordinate is its inverse. The inclusion T_b->B_b
does not lift P1_a: a map T_b->P1 has no directed b-head image,
by the coefficient and b c equations. This detects the base
E2 scalar. The second-class independence detects the others,
giving (6). No old B_b/A degree inequality is transferred.

## 4. The J_g domains and the new full R1 cover

Now specify

```text
D1=J_g^n1, D2=J_g^n2, n1,n2>=1,
J_g=(gT,gT,gT),       T g=k g.                         (8)
```

These are the actual rows in
`2026-10-25-045103-a-one-point-row-domain-passes-the-three-early-negative-unit-tests.md`.
Every J_g->U_i map is coefficient-valued: its source is
J_c-annihilated and no directed vertex-one head in U_i is.
The two row arrows then identify all three coefficient maps;
the x,y equations make them right-T-linear. Since T g=k g,
the map is a scalar g-row inclusion. It lifts P1_a for U1
and P2_aa' for U2. The same argument applies to R0 and T_b.
Thus all defects in (4) and (6) vanish for (8), and (5) gives

```text
0 -> H(R1+S2_t) -> H(P1)+H(E2) -> H(B_b) -> 0.          (9)
```

The actual ordinary map in
`2026-10-25-045103-the-other-projective-radical-has-an-explicit-full-first-quotient-cover.md`
is

```text
Q_R1=P0_f+P2_a'+P2_c+P2_d -> R1,
ker=R0+X^2.                                           (10)
```

Its old-source and first-R0 lifts are supplied there. We construct
the additional T_b lifts. The coefficient row of a T_b->R1 map
is left multiplication by t in T. Its b image v is coefficient-
valued at vertex one, forcing tx=0. The aa' head and the target
terminal multipliers put t in span(1,f,h). Since hx is a nonzero
scalar multiple of h, tx=0 forces t in kf. The b c equation
then says vx=t; its left side has zero right-f component, so
t=0 and vx=0. The b d equation forces s->vy. All terminal head
images are coefficient vectors. These identical assignments
define an R-map to P2, and the P2_a' component of (10) carries
it to the given R1 map. J_g->R1 is likewise a coefficient-row
map lifting that component. Therefore (10) is full for G and

```text
0 -> H(R0+X^2) -> H(Q_R1) -> H(R1) -> 0                (11)
```

is an actual projective presentation.

## 5. The second X classes survive all radical paths

Let i_g:J_g->X be the coefficient-row inclusion. For each copy
of J_g in D_i define

```text
ell_(i,j):E_i->X,
ell_(i,j)|U_i=0,
ell_(i,j)|D_i=i_g composed with the j-th projection.    (12)
```

Each class in (12) survives the actual minimal approximation
quotient. Every J_g->old projective is coefficient-valued, and
an old-projective map into X kills that image. Maps J_g->Z,S2
are zero because a,a' are identities on J_g. Thus

```text
[R+Z+S2](J_g,X)=0.                                    (13)
```

Every W_i->X kills its coefficient row. For R0, that row is
generated by a J. For T_b, the aa' head generates the full
row at vertex one through coefficient multiplication; since X
is coefficient-annihilated, that row maps zero. The injective a
and identity a' in X kill the other row components. Since every
J_g->U_j is coefficient-valued as above,

```text
Hom(W_j,X) q_j Hom(J_g,U_j)=0 for j=1,2.                (14)
```

Equations (13)--(14) exhaust the old-vertex, self-evaluator, and
cross-evaluator radical contributions by the independent-channel
Hom theorem. Hence all n_i maps in (12) are independent in
the minimal quotient. This is not merely a self-endomorphism
calculation.

Choose a full right-minimal G-approximation of X by choosing
bases in those exact quotients, retaining all (12). Other
representatives can be made first-only by subtracting (12).
The supplied independent-channel kernel theorem then gives
H(kernel)=H(ann kernel). Each retained second-only copy has its
entire U_i first coordinate in that annihilator kernel. Coordinate
inclusion and projection give literal direct summands there.
Consequently the actual projective kernel contains

```text
H(B_b)^n1 + H(V)^n2.                                  (15)
```

No splitting of the full active B-kernel is claimed; (15) uses
the proved natural annihilator identification.

## 6. The new degree cycle

H(B_b) is nonprojective. Its ordinary top S1^2 and dimension
vector (d,d+2,d+5) exclude membership in add(R+Z+S2): the only
possible vertex-zero and top match is P1+Z, with terminal
dimension d+4. An evaluator summand in a represented projective
isomorphism to H(B_b) would have its nonzero action image S2_s
or S2_t in the kernel of the corresponding map into the inflated
B_b. The retained S2 detects that kernel. Thus no evaluator
summand is possible, and evaluation on R gives the preceding
ordinary contradiction.

Suppose all projective dimensions were finite, and put

```text
b=pd H(B_b)>=1,       x0=pd H(X),       r1=pd H(R1).
```

Since n1>=1, (15) gives x0>=b+1. Sequence (11) then gives
r1>=x0+1. Finally (9) gives b>=r1+1, a contradiction.

This proves infinite global dimension for all positive n1,n2
in (8), including the n1=222,n2=1 negative-unit proposal. The
mechanism uses the new B_b cover, the newly constructed T_b
lifts into (10), and the second-domain classes (12). It does
not transfer the former single-source T_b/R1 identification.

Sections 1--3 remain exact comparison formulas for symbolic
D1,D2. The return in Sections 4--6 is limited to the specified
J_g-domain family. Other domains require new class and lifting
arguments.

Source provenance: frozen scratch SHA256 `ea61be854f9a110f72806fa554995ce478b3add85c5dc84ea561a094de25ad02` before date and reference normalization.
