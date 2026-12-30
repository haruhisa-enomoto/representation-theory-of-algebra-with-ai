# An arbitrary first quotient: exact Schur formula and localness

Date: 2026-10-25T02:06:07+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` proposed replacing the first quotient
while retaining its zero T_z target and the fixed second source. The
connecting-Hom and stable-loop constraints for nonsplit choices of W
are assigned separately to `/root/field_reductions`; they are not assumed
here. Status: `proved/agent` over Q; not independently audited or
owner-checked. No computation is used.

This note isolates a determinant identity for actual universal evaluators.
It does not classify possible W or infer finite global dimension from
their determinant.

## 1. Fixed second source and the variable first quotient

Use the repaired R, path module Z, and cut projective T_z from
`2026-10-25-020607-an-asymmetric-evaluator-restores-the-negative-cartan-unit.md`. In particular

```text
T_z=P2/kz22(fy),
V=P0+T_z+P2,       pi:V->D=A/(fT)_2,
Kbar=ker pi subset rad_R V.
```

The fixed ordinary Hom data are

```text
Hom(Z,(P0,P1,P2))=(1,1,1),
Hom((P0,P1,P2),Z)=(0,1,1)^tr,
End(Z)=k,
h(Z,T_z)=2,       h(T_z,Z)=1,
h(Z,Kbar)=3,      dim(Kbar)_1-dim(Kbar)_0=3.                 (1)
```

Let W be any nonzero finite-dimensional R-module with no ordinary
R-projective direct summand. Choose its ordinary projective cover
`p:P_W->W`, and write `P_W=P0^b0+P1^b1+P2^b2`. Define

```text
U=P_W+T_z_zero,       q=(p,0):U->W,
K=ker q,
M=Hom_k(D,K),       B=R semidirect M,
E=U(first)+V(second),       (u,v)theta=(theta pi(v),0).       (2)
```

This is an actual finite-dimensional algebra and module. The extra T_z
is a summand of K, so K is nonzero. Full k-linear evaluation gives

```text
E M=K(first),
ann_M E=U(first)+Kbar(second),
E/E M=W(first)+V(second).                                  (3)
```

## 2. Operator blocks and split localness

The rank-one evaluation tests give the complete endomorphism formula

```text
F11=lambda id_U+alpha q,       alpha in Hom_R(W,U),
F12=b,                       b in Hom_R(V,U),
F21=gamma q,                 gamma in Hom_R(W,Kbar),
F22=lambda id_V+delta,       delta in Hom_R(V,Kbar).          (4)
```

The scalar lambda is a surjective algebra homomorphism to k. Let J be
its kernel. Every map from W to an indecomposable projective has radical
image. Otherwise it induces a nonzero map to that project's simple top,
and Nakayama's lemma makes it surjective. Projectivity would split the
surjection, contrary to the hypothesis on W.

Consequently, for lambda zero, the first diagonal block induces zero
on the top of P_W. It may have a nonzero map from the top of P_W to
the top of `T_z_zero`, but it kills the latter summand because q does.
The lower blocks have radical image since `Kbar subset rad V`.
The upper-right block is unrestricted. Thus the possible top maps
have the acyclic order

```text
V -> P_W -> T_z_zero,
```

also allowing the direct arrow `V->T_z_zero`. A product of three
elements of J has zero map on the ordinary top of E. Such maps raise
the R-radical filtration, so nilpotence of rad R makes J nilpotent.
Therefore End_B(E) is split local, even when W itself is decomposable.

The M-action on E is nonzero. The inflated P0,P1,P2,Z and E are
therefore five distinct split indecomposable modules. The generator
`G=R+Z+E` is basic.

The no-projective-summand hypothesis is substantive. If it is dropped,
the Hom formulas still describe the aggregate evaluator, but this
localness conclusion and the ensuing basic-matrix identification do
not follow without splitting the actual projective parts.

## 3. The determinant defect of an inflated module

Let C_R be the old source-Hom matrix, and put

```text
zcol=(0,1,1)^tr,
beta(N)=h(N,Z)-Hom(N,R) C_R^(-1) zcol.                     (5)
```

This is an additive integer-valued function on ordinary modules because
`det C_R=-1`. Explicitly,

```text
C_R^(-1) zcol=(2-d,d-3,2)^tr.
```

Every projective has beta zero. The actual cut-projective maps give
`beta(T_z)=1`, so

```text
beta(V)=1.                                                 (6)
```

The incoming defect of the evaluator is fixed independently of W.
For an ordinary module N write

```text
delta(N)=h(Z,N)-dim N_1+dim N_0.
```

Each old projective has delta zero, while `delta(T_z)=1` and
`delta(Kbar)=0` by (1). Equation (3) therefore gives

```text
h(Z,E)-h(P1,E)+h(P0,E)=delta(U)+delta(Kbar)=1.               (7)
```

This is already a relation on a proved indecomposable evaluator, so
no aggregate-to-basic inference is hidden in (7).

## 4. Full border and Schur identity

For completeness, put `b=(b0,b1,b2)^tr`, `e2=(0,0,1)^tr`,
`p0=(1,0,2)^tr`, and `dvec=(s,s,2)^tr`. Let

```text
wrow=Hom_R(W,(P0,P1,P2)),       wZ=h(W,Z).
```

The complete border of E against the old projectives and Z is

```text
u=Hom((P0,P1,P2),E)
  =C_R(b+e2+p0)-2e2-dvec,
v=Hom(E,(P0,P1,P2))
  =wrow+p0^tr C_R-(1,1,1),
h(Z,E)=b0+b1+b2+5,
h(E,Z)=wZ+2,
End(E)=1+h(W,U)+h(V,U)+h(W,Kbar)+h(V,Kbar).                 (8)
```

All terms follow from the actual annihilator and quotient (3), and
the final equality is the full four-block formula (4).

The Schur complement of C_R in the matrix of `R+Z+E` has the form

```text
[ 0,            1   ]
[ beta(W)+1,    eta ],                                    (9)
```

where `eta=dim End(E)-v C_R^(-1)u`. The upper-right entry is (7).
The lower-left entry follows from the quotient in (3) and (6):
it is precisely `beta(W)+beta(V)`. The upper-left entry is zero
by the supplied old-projective/Z relation.

Since `det C_R=-1`, the exact determinant is

```text
det C(End_B(R+Z+E))=beta(W)+1.                              (10)
```

In particular the negative-unit condition for this actual construction
is exactly `beta(W)=-2`. This is a determinant condition, not a
termination criterion for resolutions. Possible constraints relating
beta(W) to stable maps `W->T_z`, and constructions of nonsplit W that
change those maps, remain separate obligations.

Source provenance: frozen scratch SHA256 `747259ff3d9ab68c037811322d91f4e8646a5a646a7b9eca0faf5352abd8e58d` before date, link, and record normalization.
