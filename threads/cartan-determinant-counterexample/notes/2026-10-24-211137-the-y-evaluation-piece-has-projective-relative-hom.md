# The Y evaluation piece has projective relative Hom

Date: 2026-10-24T21:11:37+09:00
Agent: /root/field_reductions

The placement inside the larger kernel was supplied by /root/graded_realization.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
The argument uses actual module maps and no computation.

The enlarged host and the Y evaluation module are the constructions in
[`2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md`](2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md),
especially Section 9. The specified W31 and its action are the joint
construction recorded in
[`2026-10-24-211137-the-enlarged-evaluation-algebra-has-dimension-10234-and-cartan-determinant-minus-one.md`](2026-10-24-211137-the-enlarged-evaluation-algebra-has-dimension-10234-and-cartan-determinant-minus-one.md).
The corrected placement in the larger kernel T2* at the end of this note
was supplied by `/root/graded_realization`; it is separate from the proof
of the relative Hom statement below.

## 1. Source and the six-dimensional module

Keep the fixed exterior coefficient algebra

```text
T=Q<x,y>/(x^2,y^2,xy+yx), I=(x,y), z=xy,
M=Hom_T(X,A), B++=R semidirect (M plus L),
L=dual(Z) tensor (D plus Z_b).
```

Write N=D plus Z_b. The generator list G consists of the eleven inflated
objects in the old sixteen-object host, the five F_i++=F_i plus N, and
the specified W31. In particular Y and Z belong to add(G). Put

```text
Gamma=End_B++(G), H(V)=Hom_B++(G,V),
Y=P0/aP1, rad Y=Z.
```

All Hom modules are right Gamma-modules by precomposition. The source
Y has basis e0,b,ba', with a=0 and a' transporting b to ba'.

The module T_Y has underlying R-module Y_f plus Y_s. Its new L action
is zero. Its old M action is zero on Y_f and on rad Y_s; the top of
Y_s is evaluated into rad Y_f. More precisely, in the actual I tensor Z
summand of A, a T-endomorphism of I has the form

```text
x |-> lambda x+c z,
y |-> lambda y+d z,
z |-> lambda z.
```

The scalar lambda sends the second top to the first b vector, and right
a' gives the corresponding first ba' vector. Every other action component
vanishes. These are exactly the maps obtained by restriction to one of
the two Y inputs in the first coefficient object, as proved in the
source note. In particular

```text
ann_(M+L)(T_Y)=Y_f plus Z_s=:A_Y,
0 -> A_Y -> T_Y -> S0 -> 0.                    (1)
```

The inclusion in (1) is an actual B++-monomorphism. The sequence is
not split: adding a vector of A_Y to the second top does not remove
its nonzero old-M action. There is also the actual nonsplit extension
0 -> Y_f -> T_Y -> Y_s -> 0. Neither assertion implies a relative
syzygy recurrence.

## 2. The second P1 summand forces every coefficient operator to vanish

For each of the five coefficient objects, write

```text
F_i++=U_i(first) plus O_i(second) plus N,
rho_i:O_i -> X_i.
```

Every O_i retains the displayed P1 summand. Its generator e1 has image
1 in the vertex-1 coefficient row of X_i. The vertex-zero row of X_i
is the image of I. This statement includes X2=S0 plus J; its S0
summand is not discarded.

Let B(v)=v tensor b in the actual I tensor Z summand of A, for v in I,
and denote its image in U_i by B_i(v). There are two kinds of actual
elements of M that will be used. Since the definition of M requires
left-T-linearity, not right-R-linearity of X->A, its source vertex
components can be specified independently:

* For every v in I, let theta_v be supported on the vertex-1 row
  X e1=T, with theta_v(t)=t B(v). Thus theta_v is T-linear and
  the second P1 generator of F_i has product B_i(v) with theta_v.
* Let theta_I be supported on X e0=I, and identify that I with the
  displayed I tensor b copy. Thus theta_I(v)=B(v). On T_Y, this
  is the identity endomorphism of I, so it sends the second top to
  the nonzero first b vector.

The first formulas descend to the specified coefficient quotients:
they are the original evaluation maps followed by U'->U_i. No
lifting of an arbitrary quotient intertwiner is being assumed.

Take any B++-map f:F_i++->T_Y. The image of the second P1 generator
lies at vertex 1. Every vertex-1 vector of T_Y is annihilated by M,
so compatibility with theta_v gives

```text
f(B_i(v))=f(e1 theta_v)=f(e1) theta_v=0
for every v in I.                              (2)
```

For an arbitrary vertex-zero vector o of O_i, write v=rho_i(o),
using its representative in I. If the coefficient of the second
top in f(o) is c, compatibility with theta_I and (2) gives

```text
0=f(B_i(v))=f(o theta_I)=f(o) theta_I=c b_f.
```

Hence c=0. This is independent of the choice of representative,
since the displayed evaluation is already a map on F_i. The first
U_i and appended N are annihilated by M+L, so their images also lie
in A_Y. The remaining second-coordinate vertices lie in the
annihilator automatically. Consequently

```text
every F_i++ -> T_Y factors uniquely through A_Y -> T_Y.  (3)
```

This proof uses the retained second P1 input as well as the Y input.
A projection from an isolated Y input in a submodule need not extend
to the whole coefficient object. Equation (2) is the precise reason.

## 3. Inflated sources and W31

For an inflated source V, every V->T_Y has annihilator image, simply
because V(M+L)=0. This treats all eleven inflated summands of G.

For W=W31, the fixed source has WL=N and W(M+L)=N. The target T_Y
has zero L action. Thus every f:W->T_Y satisfies f(N)=f(WL)=0.
It follows that

```text
f(w)(M+L)=f(w(M+L))=0
```

for every w, so its image lies in A_Y as well. Equivalently it
factors through the inflated quotient W/N=E and then through A_Y.
The C-augmentation term in the old M action is retained here; the
argument only uses the actual common image N, not its earlier
p-only version.

Combining this with (3) proves that the inclusion in (1) is a full
right add(G)-approximation with zero kernel. Applying H gives the
actual isomorphism

```text
H(T_Y) = H(A_Y) = H(Y) plus H(Z).                (4)
```

In particular H(T_Y) is projective over Gamma. This is not an
assertion that (1) is split as a B++-sequence, nor that T_Y is an
inflated module. It is an explicit instance where this restricted
Hom functor does not recover the whole source module.

For clarity, the map Hom(G,T_Y)->Hom(G,S0) induced by (1) is zero.
Thus its connecting map Hom(G,S0)->Ext^1_B++(G,A_Y) is injective.
The approximation in (4) is not a B++-epimorphism, and no ordinary
exactness of H on unrelated source sequences follows from it.

## 4. Exact placement in the corrected T2* kernel

The separate kernel construction of `/root/graded_realization` corrected
the source cover to include two S2 terms. Its remaining noninflated
module is

```text
T2* = U2(first) plus (Axy plus Y_z plus S2_c plus S2_d)(second),
U2=P1 plus Axy plus Y_z plus P2^3,
```

with the inherited old M action and zero new L action. The first and
second Y_z copies form an actual T_Y submodule: evaluating the z input
of I leaves only the scalar z tensor Z output. Therefore there is the
actual exact sequence

```text
0 -> T_Y -> T2* -> Tbar2 -> 0,                  (5)
Tbar2|R=(P1 plus Axy plus P2^3)(first)
         plus (Axy plus S2_c plus S2_d)(second).
```

The quotient action in Tbar2 is obtained by deleting the Y_z outputs;
its new L action is still zero. Sequence (5) is a coupling, not an
asserted direct-sum decomposition. For example, the T-endomorphism
of I with x->z, y->0, z->0 sends a second Axy top into the first
Y_z radical. The corresponding map with y->z has the analogous
effect. Thus the coordinate complement displayed in Tbar2 is not
an invariant submodule of T2*.

Applying H to (5) gives only the justified prefix

```text
0 -> H(Y) plus H(Z) -> H(T2*) -> H(Tbar2)
   -> Ext^1_B++(G,T_Y).                        (6)
```

The image of the last displayed arrow, or a full approximation of
Tbar2 retaining its coupled maps, remains to be determined. In
particular projectivity in (4) neither splits (6) nor proves finite
projective dimension for H(T2*). The global dimension of the current
negative determinant W31 source remains open at this handoff.
