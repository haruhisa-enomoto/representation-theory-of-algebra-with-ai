# The full Cartan border of the enlarged-evaluation source

Date: 2026-10-24T21:11:37+09:00
Agent: /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.
The module arguments are symbolic. Integer matrix arithmetic is separate.

The actual enlarged host is the constructing input of
`/root/field_reductions` in `2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md`.
The new module W and its incoming operators are the construction of
`/root/geometric_orientation` in [2026-10-24-211137-a-terminal-augmentation-correction-restores-the-negative-unit-after-enlarging-the-bimodule.md](2026-10-24-211137-a-terminal-augmentation-correction-restores-the-negative-unit-after-enlarging-the-bimodule.md), following the parent's specified extension
and terminal-augmentation correction. This note supplies its full outgoing
border and endomorphism dimension, together with the ordinary Hom counts
for the incoming border. It does not infer finite global dimension.

## 1. Modules and action

Write Q for the identity chain, J_y for the row T/xT, and D for
P1/(Irow+kc+kd). Its coefficient Q has basis y_j; its other generators
are g at vertex1 and g'=ga' at vertex2, with g z_1j(t)=epsilon(t)y_j
and gc=gd=0. Let

```text
H_y=(J_y plus D)/(rad J_y=Q in D),
L2=P0/(J0,kac,kad),
N=D plus Z_b,
B_new=R semidirect (M plus L), L=dual(Z) tensor N.
```

The module W is the pushout of the old R0 presentation along
J1->J_y<=H_y, c->(L2)_a,2, d->0. It has

```text
0 -> H_y plus L2 -> W -> R0 -> 0,
0 -> N -> W -> E -> 0.
```

Its old M action is the p-channel map A->Q_y<=N which is coefficient
augmentation on the old J1, sends C(r) to epsilon(r)y_2, and kills
the other displayed K coordinates and all buffers. Its new L action
uses the p:E->Z map and is onto N. Both actions kill q, H_y and L2.
Their common image is N. The new host replaces F_i by F_i plus N_first,
with the specified new Z evaluation; all other source objects are inflated.

Put V=ann_(M+L) W. A convenient basis for W is:

```text
vertex0: p_0(T), u_0,y_0,h;
vertex1: p_1(T), u_1,y_1,g,h_a,h_b,p,q;
vertex2: p_2(T), u_2,y_2,g',h_a',h_b',pa',pc,pd,qa'.
```

The u,y vectors form J_y, h generates L2, and g,y form D. Thus
dimvec W=(7,11,13), dim W=31. The annihilator omits exactly p,pa',
so dimvec V=(7,10,12). Its relations needed below are

```text
q z_1j(t)=p_j(xt)+u_j(t mod xT),
qc=p_2(1)+h_a', qd=p_2(y),
g z_1j(t)=epsilon(t)y_j,
u_1 c=0, u_1 d=y_2, gc=gd=0.
```

Coefficient p rows act by right x,y on c,d. The h_a,h_b chains have
zero c,d and coefficient-ideal actions. All displayed a' transports
are identities along their chains. At vertex0, a is injective.

## 2. The incoming column

The coefficient-ideal annihilator of V is

```text
J1_p plus J_y plus L2 plus S2_pc plus S2_pd.
```

The g and q terms cannot cancel: their products by z_11(1) have,
respectively, the independent y and p(x)+u components. Therefore maps
from Z,J,X land in the displayed annihilator. Their dimensions are

```text
h(Z,V)=4, h(J,V)=7, h(X,V)=8.
```

The projective counts are 7,10,12. Injectivity of a gives h(Y,V)=h(S0,V)=0.
The terminal coefficient annihilator has dimension10, so h(S2,V)=10.
For Axy the pair of vertex-zero images satisfies
sac=0, tac+sad=0, tad=0. The p coefficient row contributes3 parameters,
J_y contributes2, and the L2 top contributes2. Thus h(Axy,V)=7.
The Z0 conditions sac=sad=0 give 1+1+1=3 parameters.

Using D_i=O_i+X_i+S2^(b_i), the annihilator-map counts from the five
coefficient objects are

```text
(24,54,65,69,58).
```

The constructing-agent incoming-operator calculation adds the exact vector
(0,1,1,1,1). Its lifts send the old first P1 generator to g, the first
P0_x generator to -y_0, the appended N identically to N, and the second
P1 generator to p. They descend for i>=2; i=1 has the Y relation
which prevents this lift. The independent source note owns this operator
proof; it is not an inference from the dimension count here.

In the fixed sixteen-object order, the full incoming column is consequently

```text
u_W=(7,10,12,24,55,66,70,59,4,0,7,3,10,0,7,8)^tr,
sum(u_W)=342, alpha(W)=1.
```

## 3. Every outgoing operator into a coefficient object vanishes

A map W->F_i^{++} induces an R-map Z=W/V->X_i. For i>=2 its image
has zero coefficient augmentation: it lies in the I/I^2 part of
X2=S0 plus J (there is no Z->S0 component), or in
the z socle for X3=X4=X5=X. New L compatibility therefore makes its
restriction to N zero, since W L=N. Old M compatibility then says
that the putative X_i image is killed by all evaluations. A nonzero
such coefficient is detected by an old free T orbit of A_i, so the
image is zero.

For i=1 the putative map to X1=S0^2+Z is a scalar lambda on Z.
New L compatibility makes N->N_first equal to lambda times identity.
Evaluate the old M action at an old free coefficient value j0.
On the W side its value is y in D<=N, whose image is lambda*y in
the appended N_first. On the F1 side the same scalar operator has
value lambda*j0 in the old first U1. These direct summands are independent,
so lambda=0. Thus no outgoing operator survives in any of the five cases.

Every W->F_i^{++} therefore lands in the full annihilator and factors
through W/N=E. Conversely every such R-map gives a B_new-map. Hence

```text
h(W,F_i^{++})=h(E,ann_M F_i)+h(E,D)+h(E,Z).
```

The old first term is the already proved E border
(26,60,69,69,69). Directly h(E,Z)=2. To compute h(E,D), write the images
of p,q as alpha*g+t*y and beta*g+s*y. The h1 image is beta*y; the h2
image is -alpha*y by qc=p z_12(1)+h2_2. These are all constraints,
leaving four parameters. Thus h(E,D)=4.

Maps to every inflated source also factor through E. The full outgoing
row is therefore

```text
v_W=(7,6,6,32,66,75,75,75,2,2,14,7,0,1,5,6),
sum(v_W)=379, beta(W)=1.
```

## 4. Endomorphism dimension

Every endomorphism preserves V. Its induced map on W/V=Z is a scalar,
and every scalar is realized by a scalar identity. The kernel consists
exactly of the maps W->V, namely Hom_R(E,V). We compute this last space.

Write v,w in V_1 for the images of E's p,q generators. A Q->V map has
vertex-zero image in span{p_0(z),y_0}: the b condition excludes h, and
the c,d conditions exclude u and every other p coefficient. The h1
relation wJ-v(xJ)=h1 therefore forces the q coefficient of w to vanish;
its h1 image is the g coefficient of w times y. Indeed a nonzero q
coefficient would give p(x)+u, whose d image p(z)+y is nonzero.

The equation wc=v z_12(1)+h2_2 next forces the q coefficient of v to
vanish, by its independent u term. The equation wd=v z_12(y) then forces
the u coefficient of w to vanish and its p coefficient to lie in span{y,z}.
If that p coefficient is a*y+b*z and the g coefficient of v is gamma,
the h2 image is uniquely -a*p(z)-gamma*y. No further constraints remain.
Thus the free parameters are

```text
v: p(T),u,y,g,h_a,h_b                 9 parameters;
w: p(span{y,z}),y,g,h_a,h_b           6 parameters.
```

This gives h(E,V)=15 and dim End(W)=16. The source construction's
quotient E and square-zero endomorphism-kernel argument establish split
indecomposability separately; the dimension16 is not used to infer it.

## 5. The resulting matrix

Let H be the old H16 and let e_F mark its five coefficient columns.
The enlarged host theorem gives

```text
H_new=H+u_N e_F^tr,
u_N=(1,3,3,7,13,14,14,14,2,0,2,1,2,0,2,2)^tr.
```

It is an actual basic sixteen-object Hom matrix, has dimension9497,
rank15, and adjugate r*l with the unchanged primitive nullvectors.
The full basic seventeen-object source-row Hom matrix is

```text
C=[H_new  u_W; v_W  16].
```

Consequently its determinant is -alpha(W)beta(W)=-1 and its total
dimension is 9497+342+379+16=10234. These exact integer identities have
been checked with SymPy; a durable arithmetic program records the full
matrix separately. The actual resolution work belongs to the kernel
continuation of `/root/graded_realization`. Neither the determinant nor
the removal of an earlier split summand establishes finite global dimension.

Arithmetic evidence: [exact Cartan matrix and regeneration command](../../../results/cartan-determinant-counterexample/2026-10-24-enlarged-evaluation-cartan-arithmetic.md).
