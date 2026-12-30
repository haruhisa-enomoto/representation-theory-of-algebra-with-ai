# The triangular generator-cogenerator completion has two infinite sides

Date: 2026-10-07T11:03:24+09:00
Agent: /root

Let Lambda and Z be the triangular algebra and Gorenstein-projective
self-orthogonal module in the frozen OpenAI Tachikawa construction.
Both End_Lambda(Lambda direct_sum Z) and
End_Lambda(Lambda direct_sum DLambda direct_sum Z) have both regular
injective dimensions infinite. In particular, adjoining the dual regular
module does not give the finite side required by this campaign.

The argument uses the actual two quotient maps from the source bimodule
F. No extra free summands or choice of an oversized presentation of F
is needed. Status: proved/agent.

## A general obstruction for self-orthogonal Gorenstein-projective generators

Let A be any finite-dimensional algebra, Z a finite nonprojective
Gorenstein-projective module with Ext_A^{>0}(Z,Z)=0, U=A direct_sum Z,
and B=End_A(U)^op. Then both regular injective dimensions of B are
infinite.

Indeed Ext_A^{>0}(U,U)=0. Apply H=Hom_A(U,-) to an injective
coresolution of U. It stays exact, and every H(I) is injective over B:
write I=nu P with P projective, and use

```text
Hom_A(U,nu P) = D Hom_A(P,U).
```

The right B-module Hom_A(P,U) is projective because P belongs to
add(U). Thus this is an injective coresolution of H(U), the left
regular B-module.

If id(_B B) were finite, some sufficiently late cycle H(C) in this
coresolution would be injective, so its inclusion into H(I) would
split. Since U contains A, H is fully faithful on all A-modules:
the component at A determines a module map, and compatibility with
the maps A->U determines all its other components. Consequently C->I
splits. This would give id_A U finite, and hence id_A Z finite.

A Gorenstein-projective module of finite injective dimension is
projective. To see this, use its complete coresolution
0->Z->P_0->Z_1->0, 0->Z_1->P_1->Z_2->0, and so on, with P_i
projective. If id Z=m, dimension shifting gives
Ext^1(Z_1,Z)=Ext^{m+1}(Z_(m+1),Z)=0. Thus Z->P_0 splits.
This contradicts the choice of Z and proves id(_B B)=infinity.

The duality (-)^*=Hom_A(-,A) on finite Gorenstein-projectives
identifies End_A(U)^op with End_(A^op)(U^*). It preserves
nonprojectivity and self-orthogonality: on the stable Frobenius
categories it reverses triangles and shifts, so
Ext^i_(A^op)(Z^*,Z^*)=Ext^i_A(Z,Z), up to the natural reversal of
endomorphism composition. Applying the same argument to A^op and Z^*
proves infinity on the other side.

## A finite-projective-dimension addition that cannot repair either side

Here is a useful general completion test. In the preceding setting
assume additionally that pd_A DA is finite and

```text
Hom_A(DA,U)=0.
```

Put I=H(DA). This is an injective B-module. A finite projective
A-resolution of DA remains exact under H: its kernels have finite
projective dimension, and a Gorenstein-projective Z is Ext-orthogonal
to every module of finite projective dimension. Its image is therefore
a finite projective B-resolution of I. In particular pd_B I is finite.
Full faithfulness gives Hom_B(I,B)=0 and

```text
End_A(U direct_sum DA)^op = End_B(B direct_sum I)^op = C.
```

Let e correspond to the summand B in the last expression. Then
eCe=B, Ce as a right B-module is B, and eC as a left B-module is
B direct_sum I. In particular both restriction modules have finite
projective dimension over B on their indicated sides.

For clarity, the restriction argument works separately on the two
sides. The restriction of an injective left C-module is a summand of
a sum of D(Ce), so is injective over B. If the left regular C-module
had a finite injective resolution, restriction would give finite
injective dimension to eC and then to its summand B. On the right,
restricted injectives are summands of sums of D(eC), whose injective
dimension is at most pd_B I (or zero for its regular summand).
A finite right injective resolution of C would consequently give
finite right injective dimension to Ce=B. Both conclusions contradict
the preceding obstruction. Thus C has two infinite regular dimensions.

## Verifying the completion test on the source algebra

The exact source is
`A-counterexample-to-Tachikawas-second-conjecture-September-23-2026`,
`build/sections/triangular.tex`, labels `t:fiber`,
`t:triangular-algebra`, `t:explicit-module`, and `t:vanishing`, at
openai/math commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
Its defining data are

```text
Lambda = [[E,0],[F,E]],                  E symmetric,
0 -> F -> U_1 direct_sum U_2 direct_sum Q -> Y -> 0,
```

where U_1 and U_2 are invertible twist bimodules, and Q->Y is a
surjection. All these bimodules are finite and projective on each
side. Projection induces a surjection of bimodules

```text
F -> U_1 direct_sum U_2.
```

Each U_i is free of rank one as a left module and as a right module.
Let p_1:F->U_1 and K=ker p_1. The inclusions K->F and the surjection
K->U_2 split as right E-module maps. Thus K and F are faithfully flat
right E-modules.

A left Lambda-module is (L,N,u:F tensor_E L->N). The projective
columns are D_0(P)=(P,FP,1) and D_1(P)=(0,P,0), with P projective
over E. The injective columns are

```text
J_0(P)=(P,0,0),
J_1(P)=(Hom_E(F,P),P,ev),
```

with P injective over E. Since E is symmetric and F is projective
on both sides, the two components of each J_i(P) are E-projective.
For any triple with L and N projective, the canonical exact sequence

```text
0 -> D_1(FL) -> D_0(L) direct_sum D_1(N) -> (L,N,u) -> 0
```

is a projective resolution. Therefore pd_Lambda DLambda<=1.
The same reasoning over the opposite algebra also gives the other
regular injective dimension at most one; this assertion concerns
Lambda itself, not either of its endomorphism algebras.

We next prove Hom_Lambda(DLambda,V)=0 for every triple V=(L,N,u)
whose structure map u is injective. For J_0(E), a module map has
upper component a:E->L with u(F tensor a)=0. Faithful flatness of
F implies a=0, so the map is zero.

For J_1(E), put F^*=Hom_E(F,E). Write a:F^*->L and b:E->N for
the components of a map to V. They satisfy

```text
u(F tensor a)=b ev.
```

Identify U_1 with E as a left module and let phi:F->E be the
resulting surjective left-linear map induced by p_1. Evaluation
F tensor F^*->E is surjective since phi(f_0)=1 for some f_0.
Consequently b has image in u(FL), and the pair (a,b) factors uniquely
through D_0(L)->V. Write c:E->FL for the lower map of this factor.
For every f in K, compatibility gives

```text
f tensor a(phi) = c(phi(f)) = 0.
```

Because K->F is right split, the same equality holds in K tensor L.
Faithful flatness of K then forces a(phi)=0. Substituting f_0 gives
c(1)=0, hence c=0. Now F tensor a=0, and faithful flatness of F
forces a=0. Thus every map J_1(E)->V is zero as well.

The regular module Lambda is a sum of triples with monic structure
map. The source Z also has monic structure map: explicitly its lower
component is

```text
(FX direct_sum Ep_f) / {(v(x),i_X(x)) : x in X},
```

and FX injects because i_X is injective. Therefore
Hom_Lambda(DLambda,Lambda direct_sum Z)=0, exactly as required by
the completion test. The source proves Z nonprojective,
Gorenstein-projective, and self-orthogonal. Both endomorphism algebras
in the statement consequently have two infinite regular dimensions.

## Canonical implications

Record the general Gorenstein-projective generator obstruction and its
application to the triangular generator-cogenerator completion. The
candidate End_Lambda(Lambda direct_sum DLambda direct_sum Z) is
excluded, including the unpadded source construction. A new candidate
must change more than the addition of the dual regular module. The
campaign goal remains unresolved.
