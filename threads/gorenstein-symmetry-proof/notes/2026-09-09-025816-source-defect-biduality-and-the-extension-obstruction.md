# The canonical source defect: split biduality and a strict bimodule model

Date: 2026-09-09T02:58:16+09:00
Agent: /root/gsc_n2 and /root; the canonical tail identification was independently derived by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited identities and obstruction.
No new vanishing or conjecture resolution.

Let A be finite-dimensional over any field, with id(_A A)=2. Write
T=D(_A A) as a right module and J=D(A_A) as a left module. Their
underlying bimodule is D(A), but their projective dimensions are on
different sides: pd T=2 is known, while pd J is the GSC question.

Put R=End_right-A(T), using ordinary composition. The left action on
D(A) identifies R naturally with A. Write

```text
Delta=Ext_right-A^2(T,A),
L=Delta_source tensor_R T,
G=Hom_R(Delta_source,R)=D L.
```

Delta_source is a RIGHT R-module by precomposition on T. The ring dual
G is not the vector-space dual D Delta. Exact duality of extension
sequences identifies this source module with

```text
Delta_source=Ext_left-A^2(J,A)
```

with its ordinary right-A action from the target A. Thus all ring
duals in Sections 1–3 may be taken over A, without exchanging actions.

## 1. The canonical bidual splitting

Take the minimal left projective resolution of J and put

```text
U=Omega J,      V=Omega^2 J,      H=Omega^3 J.
```

Since this is dual to the minimal right injective coresolution of A,
V=D Z2, where Z2 is the canonical second right cosyzygy. Stars below
mean ring duals, alternating left and right modules. Write phi_X for
evaluation X->X**.

There is an exact sequence

```text
0 -> G -> V** --r--> V -> 0,        r phi_V=identity_V.       (1)
```

In particular V** is isomorphic to V direct-sum G and

```text
G ~= coker phi_V.                                          (2)
```

Here r is a split epimorphism and evaluation phi_V is its section.
They are not asserted to be inverse isomorphisms.

For a direct proof use the inclusion i:V->P1 in

```text
0 -> V --i--> P1 -> P0 -> J -> 0.
```

Its dual fits into the exact sequence

```text
P1* --i*--> V* -> Ext_left^1(U,A)=Delta_source -> 0.
```

Dualizing this right-exact sequence identifies the kernel of
i**:V**->P1**=P1 with G. The composite of i** with P1->P0 is zero:
it is the double dual of the zero composite V->P1->P0. Thus i**
factors through its kernel V, defining r. Naturality gives
i r phi_V=i, hence r phi_V=identity_V. It follows that r is onto
and (1) is exact. The isomorphism (2) follows from this explicitly
specified splitting.

This argument is a specialization of the general syzygy-bidual defect
formula already recorded in claim 63. It does not furnish an
independent general reflexivity theorem.

## 2. Additional canonical bounds, with their exact limits

The actual module V has the following simultaneous properties:

```text
Ext_left^{>0}(V,A)=0,
id_left V=pd_right Z2<=3,
Ext_left^{>=2}(V,V)=0,
dim_k Ext_left^1(V,V)=dim_k G.                              (3)
```

The first assertion follows from V=Omega^2 J and id(_A A)=2. The
injective-dimension bound is dual to pd Z2<=3. For the last two,
dimension shifting through the two right injectives defining Z2 gives

```text
Ext_right^i(Z2,Z2)=Ext_right^(i+2)(Z2,A)       (i>0).
```

Since pd Z2<=3, all these groups vanish for i>=2. Duality gives the
same self-Ext vanishings for V. At degree one, the canonical W from
claim 86 satisfies

```text
Ext_right^3(Z2,A) ~= Ext_right^1(W,W) ~= Q(W)
```

as vector spaces; claim 91 identifies Q(W)=L. Thus the displayed
dimension equality in (3) follows from G=D L. No identification of
the A-action on G with an unqualified action on self-Ext is imposed.

Equivalently, the degree-two self-Ext vanishing can be checked directly
on the left. Using Ext_left^{>0}(V,A)=0 in the two projective sequences
gives Ext_left^2(V,V)=underline Hom_left(V,J), where the underline
quotients maps through projectives. But V embeds in a projective and
J is injective, so every map V->J extends across that embedding and
factors through a projective. The quotient is zero.

If G is nonzero, the current canonical equivalences imply that A is
a hypothetical GSC counterexample. Then id V=3 and the last group in
(3) is nonzero. No such algebra or nonzero G is asserted here.

The reflexivity already available one step further is

```text
H=Omega V is reflexive.                                   (4)
```

Indeed the standard double-dual exact sequence for a
semi-Gorenstein-projective module says
ker phi_V=coker phi_(Omega V). Since V is torsionless, the first
term is zero; Omega V is also torsionless, so its evaluation is an
isomorphism. This is claim 68, applied to this canonical V.

Bounds (3) belong to V. The direct-sum decomposition V**=V direct-sum G
does not transfer finite injective dimension or higher self-Ext
vanishing from V to V** or G. That would require additional control
of the bidual functor, which is absent from the argument.

## 3. The exact surviving top-Ext tail

Set C=Tr U, using the minimal presentation P2->P1->U->0.
The actual source-action module fits into

```text
0 -> Delta_source -> C -> H* -> 0.                        (5)
```

To see this, use 0->H->P2->V->0. Since V is semi-Gorenstein-projective,
dualizing gives the short exact sequence

```text
0 -> V* -> P2* -> H* -> 0.
```

Now C is the cokernel of P1*->P2*, whereas Delta_source is the
cokernel of P1*->V*. Taking the quotient proves (5), with the
ordinary target-right-A action identified at the outset.

The minimal transpose presentation gives C*=H. Also
Ext_right^1(C,A)=ker phi_U=0 because U is a syzygy and hence
torsionless. More precisely (5) is the evaluation sequence of C:
the map C->H*=C** is induced by restriction P2*->H*, hence is
evaluation after C*=H. Consequently

```text
Delta_source=ker phi_C,       phi_C is onto,       C** is reflexive. (5a)
```

Every map C->A therefore restricts to zero on Delta_source. This
does not say that every map Delta_source->A is zero: such a map
need not extend across its inclusion into C.

Dualizing (5), the map

```text
H** -> C*=H
```

is inverse to evaluation of H under these identifications. In
particular it is an isomorphism by (4). Its long exact sequence
therefore gives the exact canonical identification

```text
G ~= Ext_right^1(H*,A).                                   (6)
```

This agrees with the already-known general formula
coker phi_V=Ext_right^1((Omega V)*,A) from claim 68. The extra
content of (5) is the location of this obstruction inside the
actual transpose of Omega J, using the correct source action.
It does not make its connecting map vanish. The first positive
Ext of the right reflexive module H* is exactly the missing G;
replacing it by a hypothesis that H* is semi-Gorenstein-projective
would assume the desired vanishing.

In particular the exact extension problem is whether a map
Delta_source->A extends to C. All extending maps are zero, and
the connecting homomorphism identifies the full space of maps
Delta_source->A with Ext_right^1(C**,A). The known
Ext_right^1(C,A)=0 is on the wrong quotient for this extension
argument; it does not remove the obstruction in C**.

Similarly, G being a dual gives only the split evaluation of G and
the exact reflexivity defect

```text
coker phi_G ~= (coker phi_(Delta_source))*.
```

No vanishing of this new dual is supplied by (5). Reflexivity of G
has not been proved, and reflexivity alone has not been shown here
to imply G=0.

## 4. A strict source-action model exists; its final Hom term is uncontrolled

One possible concern is that the target-right-A action on a minimal
left injective coresolution of A is represented only by chain maps up
to homotopy. This concern can be removed explicitly; doing so still
does not prove the desired dual vanishing.

For an (A,A)-bimodule X put

```text
I(X)=Hom_k(A,X),
(a f)(b)=f(ba),       (f a)(b)=f(b)a,
u_X(x)(b)=b x.
```

The map u_X:X->I(X) is a bimodule monomorphism. Evaluation at 1 is a
RIGHT A-linear retraction. As a left module I(X) is cofree, hence
injective. If X is right projective then I(X) is also right
projective, and its cokernel under u_X is right projective because
the sequence splits on that side.

Starting with X0=A, set

```text
J0=I(A),       X1=coker(A->J0),
J1=I(X1),     J2=coker(X1->J1).
```

This produces a bimodule exact sequence

```text
0 -> A -> J0 -> J1 -> J2 -> 0.                            (7)
```

All its terms are right projective. The terms J0,J1 are left
injective by construction, while J2 is left injective since
Ext_left^1(-,J2)=Ext_left^3(-,A)=0. Thus (7) is a finite left
injective coresolution carrying a strict commuting right A-action,
split in the two short exact sequences of right modules.

Applying Hom_left(J,-) gives a complex of right A-modules

```text
C0 -> C1 -> C2,       Ci=Hom_left(J,Ji),
H^2(C)=Delta_source.                                    (8)
```

Here C0 and C1 are right projective: for right projective X,
I(X)=D(A) tensor_k X as a bimodule, so

```text
Hom_left(J,I(X))=End_left(J) tensor_k X
```

as right A-modules. Every Ci is projective on the other, left A-side
coming from precomposition on J, because Ji belongs to add(J) as a
left module. The right module C2=Hom_left(J,J2), however, is not
shown to be projective or of finite projective dimension merely
because J2 is left injective and right projective.

The desired module is exactly

```text
G=ker[Hom_right(C2,A) -> Hom_right(C1,A)].                 (9)
```

Thus lack of a strict action is not the obstruction. The strict
model (7)–(9) isolates the remaining source-side Hom term and map.
Controlling it would require a new property of this particular
bimodule J2, beyond its stated one-sided injectivity and projectivity.
No assertion that Hom_left(J,-) preserves the right projective
modules is used or proved.

## 5. The full cogenerator condition cannot be dropped

The independent audit supplies a small actual-Ext counterexample to
one tempting weakening. Let

```text
A=k(1 -> 2 -> 3)/(the length-two path),       T0=S1
```

in right modules. Then T0 is injective, pd T0=2, and

```text
0 -> P3 -> P2 -> P1 -> T0 -> 0,
Ext_right^2(T0,A)=L3,
```

where L3 is the left simple at vertex 3. Its target-side grade is
two, as the reversed left simple resolution shows. However
R0=End(T0)=k, so the source-side ring dual of this Ext group is k
and its tensor evaluation with T0 is the nonzero module S1.
Even DT0 is regular as a right R0-module.

Thus a finite-pd injective source, target grade two, and regularity of
its dual over its endomorphism ring are insufficient to force source
vanishing. The omitted full-injective-cogenerator hypothesis matters.
This example has global dimension two and is not a counterexample
with the canonical source DA. Its purpose is to rule out a proof
that uses only the listed weaker properties of that source.

For an explicit check of the target grade, its left projective
resolution is 0→Ae₁→Ae₂→Ae₃→L₃→0. Ring duality gives
0→e₃A→e₂A→e₁A. The first map includes the radical of e₂A,
and the next has that radical as its kernel. Hence
Hom_left(L₃,A)=Ext_left¹(L₃,A)=0 and
Ext_left²(L₃,A)≅S₁≠0, over every field.

## 6. Canonical implications

The new bounded examination does not close another general GSC step.
Equations (1), (5), and (8) give explicit canonical realizations with
all actions retained. The bidual formula and (6) specialize existing
claims 63 and 68; claim 69 already identifies evaluation as the
Nakayama-adjunction unit. These remain parts of the existing canonical defect statement,
rather than independent resolution criteria.

The simultaneous package (3), together with (1), is the potentially
useful canonical discriminator: V is a semi-Gorenstein-projective
second syzygy of finite injective dimension at most three, with only
first self-Ext, and its first self-Ext dimension equals the dimension
of its split bidual complement. It supplies no rule transferring
these properties to that complement. The strict bimodule model
removes an action-lifting issue but leaves the last Hom term in (9)
uncontrolled. No credible further vanishing follows from the present
identities alone.

No numerical census, QPA operation, data artifact, or canonical edit
was performed in this allocation.

The definitions and original tensor identification are in the
[canonical injective-trace note](2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md).
The [canonical tilting completion](2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md)
identifies vanishing of the whole defect with GSC. Claim 91 now records
its split bidual realization and the simultaneous bounds on V. The
finite source model above does not show that its final Hom term has
finite right projective dimension. No such bound or extension theorem
has been established, so the full-resolution goal remains active.
