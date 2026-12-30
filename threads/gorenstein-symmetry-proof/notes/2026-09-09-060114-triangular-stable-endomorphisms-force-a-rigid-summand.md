# Triangular stable endomorphisms force a rigid canonical summand

Date: 2026-09-09T06:01:14+09:00
Agent: /root/gsc_n2, /root/gsc_n2/tau_orbit_transport_audit and /root
Status: proved/agent
Provenance: /root/gsc_n2 found the projective-dual coupling and its child
independently audited all module sides. /root checked the argument and
independently removed the unnecessary surjectivity hypothesis. /root
and /root/gsc_n2 independently found the Kronecker boundary example;
/root supplied its derived tensor-square form.

Use the canonical bimodule and full actions of
[claim 91](2026-09-09-045428-canonical-ext-actions-diagonal-corners-and-target-grade.md)
and the [Hochschild vanishing of claim 93](2026-09-09-052002-canonical-hochschild-coinvariants-and-summand-obstructions.md).
The exact triangular hypothesis is conditional: this note supplies no
nonzero canonical kernel having that endomorphism algebra.

## 0. A general tensor consequence of the coupled actions

In the canonical n=2 setting, E=Ext¹(W,W) has Hom_left-A(E,A)=0,
while E as a right A-module belongs to Fac(add D(A)). Therefore the
left module D(E_right) embeds in a finite sum of copies of A, and

    Hom_left-A(E_left,D(E_right))=0.

Duality identifies this Hom space with D(E_right⊗_A E_left). Hence
E⊗_A E=0. Balancing over Sbar=End(W)/[injectives] is a further quotient
of balancing over A along the canonical action, so

    E⊗_Sbar E=0.

No vanishing of its higher derived tensor products is deduced here.
Section 4 shows why even derived tensor-square vanishing would not
alone force a zero primitive diagonal. The triangular theorem uses
the actual grade and injective-generation data.

## 1. A bimodule coupling lemma

Let A be a finite-dimensional algebra over any field k, put T=D(A),
and let

    S=T_2(k)=k e_X + k e_Y + k f,
    f=e_X f e_Y.

Let alpha:A->S be any unital k-algebra map, and E a finite S-bimodule.
View E as an A-bimodule by restriction on both sides. Assume

    HH_0(S,E)=0,
    Hom_left-A(E e_X,A)=0,
    e_Y E belongs to Fac(add T) as a right A-module.  (1)

Then at least one of the two diagonal corners of E is zero:

    e_X E e_X=0  or  e_Y E e_Y=0.                    (2)

No surjectivity or injectivity of alpha is assumed.

Write

    A_1=e_X E e_X,    B_1=e_Y E e_Y,    F=e_Y E e_X,
    p:F->A_1, eta|->f eta,
    q:F->B_1, eta|->eta f.

Idempotent commutators kill both off-diagonal corners. The remaining
diagonal commutators are precisely the image of

    (p,-q):F->A_1+B_1.

Thus HH_0(S,E)=0 says this map is onto, and p and q are separately
onto. No condition on the other off-diagonal corner is necessary.

Put a=dim A_1 and b=dim B_1. As a left S-module, E e_X is the
representation F --p--> A_1 of the arrow Y->X. Splitting this
surjective linear map gives an S-module decomposition containing

    (S e_Y)^a

as a direct summand. Similarly, as a right S-module e_Y E is the
representation F --q--> B_1 of X->Y, and it contains

    (e_X S)^b

as a direct summand.

Suppose both a and b are positive. These S-linear splittings remain
A-linear after restriction along alpha. The second part of (1)
therefore implies

    Hom_left-A(Res(S e_Y),A)=0.                       (3)

The third part of (1), and closure of Fac(add T) under direct
summands, imply that Res(e_X S) is a quotient of a finite sum of
copies of T. Dualizing embeds D Res(e_X S) into a finite sum of
copies of the left regular module A.

There is an isomorphism of left S-modules

    D(e_X S)=S e_Y.

For example, if e_X,f is the basis of e_X S, the map taking e_Y
to f^* and f to e_X^* is such an isomorphism. It remains A-linear
under restriction, and duality commutes with restriction. Hence
Res(S e_Y) is a nonzero torsionless left A-module. Some coordinate
of an embedding into A^n is a nonzero map into A, contradicting (3).
This proves (2).

The proof uses only the degree-zero part of the left grade condition.
It does not use HH_1, Ext^1 into A, or a classification of subalgebras
of S.

## 2. Application to the canonical pd D(A)=2 kernel

In the canonical setting let W be the minimal right injective
approximation kernel for Z_2, and suppose

    End_A(W)/[injectives] is isomorphic to T_2(k).

Minimality excludes injective direct summands of W. The ideal of
endomorphisms factoring through injectives is contained in the
Jacobson radical: otherwise a Fitting summand on which such a map
is invertible would be a nonzero injective direct summand of W.
Thus the two primitive idempotents of the quotient lift compatibly
to a decomposition

    W=X+Y

into two nonisomorphic indecomposable modules. The split semisimple
quotient k^2 also excludes multiplicities in this decomposition.

Let E=Ext_A^1(W,W). The canonical map alpha:A->S identifies its
restricted A-bimodule with the evaluated source defect. The audited
canonical properties give

    HH_0(S,E)=0,
    Hom_left-A(E e_X,A)=0,
    e_Y E belongs to Fac(add T).

The last two statements hold because full source-idempotent columns
are left A-direct summands of the target-grade module, while full
target-idempotent rows are right A-direct summands of its injectively
generated right module. This uses the two different endomorphism
actions in their specified order.

Section 1 now implies

    Ext_A^1(X,X)=0  or  Ext_A^1(Y,Y)=0.                (4)

Both modules belong to T^perp, have projective dimension at most two,
and have no self-Ext in degrees at least two by the canonical kernel
properties. Neither is injective. Choosing the summand C supplied by
(4), one obtains

    pd C<=2,
    Ext_A^{>0}(C,C)=Ext_A^{>0}(T,C)=0.

Hence T+C is a finite-pd self-orthogonal module with more
indecomposable types than T, and D C is a nonprojective left
Auslander–Reiten witness. This is a conditional implication from a
nonzero canonical kernel with the stated stable endomorphism algebra;
it is not an actual constructed counterexample.

## 3. Scope of the triangular theorem

The theorem is valid over every field for the exact split triangular
stable endomorphism algebra T_2(k). No Morita-equivalent extension is
claimed here. The earlier actual Ext-bimodule countermodels do not
contradict it: they do not have the coupled canonical A-actions and
their associated grade and injective-generation conditions.

## 4. Derived tensor square zero does not remove every diagonal

Let S be the path algebra of the two-arrow quiver 1->2, over any field.
Choose distinct lambda,mu in k; lambda=0,mu=1 works over every field.
Take LEFT S-modules M_lambda and M_mu with one-dimensional spaces at
both vertices. Left multiplication by the two arrows, from vertex 2
to vertex 1, is given by (1,lambda) and (1,mu), respectively. Set

```text
N=D M_mu,
E=M_lambda tensor_k N.
```

Then every primitive diagonal e_i E e_i has dimension one.
Nevertheless

```text
E tensor_S^L E=0,
HH_n(S,E)=0 for every n>=0.                            (1)
```

The right module N has arrow maps (1,mu). The balanced tensor
N tensor_S M_lambda has two possible diagonal generators u and v.
Balancing the two arrows gives

```text
v=u,       mu v=lambda u.
```

Since lambda!=mu, this tensor is zero. Equivalently
Hom_S(M_lambda,M_mu)=0. The usual two-term Kronecker Hom complex has
dimensions two in both degrees, and its differential is invertible
for distinct parameters. Hence Ext_S^1(M_lambda,M_mu)=0 as well;
all further Ext vanishes because S is hereditary. Duality now gives

```text
N tensor_S^L M_lambda=0.
```

Factoring the exterior k-tensor factors out of the derived balanced
tensor proves the first assertion of (1).

For the second, the length-one Hochschild bimodule resolution of S
with coefficient E has diagonal term k^2 and arrow term k^2. In
compatible bases its differential is

```text
[[1,lambda],[-1,-mu]],
```

whose determinant is lambda-mu. Thus HH_0 and HH_1 vanish, and no
higher group occurs. This is also a direct cyclic-trace consequence
of N tensor_S^L M_lambda=0.

Consequently even simultaneous derived tensor-square vanishing and
vanishing of every ordinary Hochschild homology group do not force a
zero primitive diagonal for an arbitrary finite bimodule. This example
is an abstract S-bimodule countermodel. It is not asserted to equal
Ext^1(W,W) for a canonical W, nor to carry the additional target-grade
and injective-generation data through a homomorphism from an ambient A.
The positive split-triangular coupling theorem is unaffected.

## Canonical implications

The earlier semisimple stable-endomorphism condition is no longer the
only case permitting direct summand extraction. The exact split
triangular algebra T_2(k) also forces a noninjective self-orthogonal
canonical summand, of pd at most two. It would give Boundedness and
left Auslander–Reiten counterexamples if such a canonical kernel were
obtained. The general stable-endomorphism algebra and existence of the
required kernel remain open. Neither the tensor consequence nor the
Kronecker bimodule example is a classical conjecture resolution.
