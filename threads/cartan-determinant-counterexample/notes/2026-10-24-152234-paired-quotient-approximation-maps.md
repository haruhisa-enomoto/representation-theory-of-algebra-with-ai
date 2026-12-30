# Actual approximation maps for the simultaneous two-quotient replacement

Date: 2026-10-24T15:22:34+09:00
Agent: `/root/field_reductions`
Status: `proved/agent`, every field, not independently audited or
owner-checked. No computation is used.

The parent proposed retaining the nine projectives other than P_Z and
adding both quotients of the two components of the previous exchange.
`/root/geometric_orientation` constructs the resulting ordinary source
and its determinant. This note supplies its actual approximation maps
and their Hom defects. `/root/graded_realization` owns the ensuing
global-dimension conclusion and the general correction lemma.

We use the explicit old pullback and retraction in
[`OLD-SIMPLE-KERNEL.md`](2026-10-24-145619-a-new-simple-recurrence-after-inward-buffer-and-image-adjunction.md),
with the constructing provenance of `/root/graded_realization`. The
nine-dimensional Hom calculation and its factorization bases are
established in Section 4 of
[`2026-10-24-152234-ordinary-survivor-after-projective-mutation.md`](2026-10-24-152234-ordinary-survivor-after-projective-mutation.md). They are used as
constructed inputs, not independently audited here.

## 1. The new list and its first approximation

Work in right Lambda-modules. As before P_W=H(W), where
H=Hom_B(Gplus,-), and S=H(S2). Put

```text
D1=coker[P_Z --j1--> P_(E1)],
D2=coker[P_Z --i2--> P_(P2)],
Mbar=(sum of the nine retained Lambda-projectives) direct_sum D1 direct_sum D2,
Gamma=End_Lambda(Mbar),       J=Hom_Lambda(Mbar,-).
```

The maps j1 and i2 here mean their images under H. Both are
monomorphisms. The map i2 factors through H(X), X=rad P2,
and will also be written j:P_Z->H(X) when its codomain is restricted.

The old simple quotient P_(P2)->S descends to

```text
sigma2:D2 -> S.                                      (1)
```

This is a right add(Mbar)-approximation. Maps from the retained
projectives lift through the epimorphism. Applying Hom(-,S) to the
two quotient presentations gives

```text
Hom(D1,S)=0,
Hom(D2,S)=k sigma2,
Ext^1(D1,S)=Ext^1(D2,S)=0.                            (2)
```

Indeed Hom(P_Z,S)=Hom(P_(E1),S)=0 and Hom(P_(P2),S)=k.
Thus the maps from both added summands are also accounted for.

The ordinary Gamma-module J(S) has one-dimensional components at
the retained P_(P2) and at D2, and zero at the other nine labels.
The quotient map P_(P2)->D2 acts by precomposition as the identity
between these two components. These are actual action maps, not
merely a formal transform of a dimension vector.

Let

```text
L2=ker sigma2=H(X)/j(P_Z).                            (3)
```

All quotients here are quotients of Lambda-modules; none is identified
without proof with H of a B-module quotient.

## 2. The old pullback gives the next epimorphism

Write a0:E3->X for the canonical quotient. The old approximation
q=(a0,j):E3 direct_sum Z->X has kernel KX. Set K=H(KX).
Projecting the old exact kernel into P_(E3) gives the exact sequence

```text
0 -> K --kappa2--> P_(E3) --a--> L2 -> 0,             (4)
kappa2(e3,z)=e3.
```

Injectivity follows from the monomorphism j. Surjectivity follows
from the right approximation of H(X): its P_Z contribution is
zero in L2. Thus there is an actual Lambda-prefix

```text
0 -> K -> P_(E3) -> D2 -> S -> 0.                    (5)
```

The next issue is exactly whether a is a right add(Mbar)-approximation.
It is not: the D2 source has a one-dimensional defect. The D1
source, despite its nonzero Ext group, has no such defect.

## 3. All maps from P_Z and the D1 defect map

The supplied Hom calculation is

```text
Hom(P_Z,K)=k^9,
Hom(P_(E1),K) j1=0,
dim[Hom(P_(P2),K) i2]=8.                             (6)
```

The missing ninth direction is h_z:P_Z->K: on the original B-module
Z it sends b and ba' to the epsilon-squared coefficient vectors in
the z=P1 row of P/T0, with zero other coordinates. The old
Lambda-retraction p:K->S satisfies p h_z=0.

The projection kappa2 induces an isomorphism

```text
Hom(P_Z,K) -> Hom(P_Z,P_(E3)).                        (7)
```

Here is the actual reason. All maps Z->E3 land in the three
epsilon-squared U-row chains, the three buffer P2 chains, or the
three K1 chains. The map E3->X kills every such chain. Hence each
has a unique lift to KX with zero Z coordinate. These are exactly
the nine directions in (6).

Every map E1->E3 kills j1. Its canonical scalar part is a multiple
of t^2 and kills the Y summand of E1. Its zero-intertwiner correction
factors through X1 direct_sum P1, a quotient which kills j1Z.
Consequently

```text
Hom(P_(E1),P_(E3)) j1=0.                             (8)
```

The projective presentation of D1 and (6)--(8) therefore identify
the map induced by kappa2 as an isomorphism

```text
Ext^1(D1,K) -> Ext^1(D1,P_(E3)),
             k^9 -> k^9.                            (9)
```

The long exact Hom sequence of (4) now gives

```text
Hom(D1,P_(E3)) -> Hom(D1,L2) is surjective.           (10)
```

In particular the full group Ext^1(D1,K) must not be mistaken for
the right-approximation defect. The defect is its kernel in (9),
which is zero.

## 4. The one remaining defect and its explicit lift

Every map Z->E3 factors through i2: the U-row chains lift through
the old projective rows, the buffer chains use identity_P2, and
the K1 chains use a':P2->K1. Thus

```text
Ext^1(D2,P_(E3))=0.
```

Together with (6), the projective presentation of D2 gives

```text
coker[Hom(D2,P_(E3))->Hom(D2,L2)]
 = Ext^1(D2,K)=k[h_z].                               (11)
```

Define the actual old-projective map

```text
ell:P_(P2) -> P_(E3),       e2 |-> z a' in U/T0.      (12)
```

Its underlying B-map has image in the action annihilator. Direct
multiplication by the epsilon-squared coefficients of i2 gives

```text
ell i2=kappa2 h_z.                                  (13)
```

Hence a ell kills i2 and descends to a map

```text
alpha2:D2 -> L2,
alpha2 pi2=a ell,                                   (14)
```

where pi2:P_(P2)->D2 is the quotient. Its connecting class in
(11) is [h_z]. Equations (10),(11) now prove that

```text
(a,alpha2):P_(E3) direct_sum D2 -> L2                (15)
```

is a right add(Mbar)-approximation. At retained projectives this
uses their ordinary projectivity; at D1 it uses (10); at D2 the
extra map (14) supplies precisely the missing generator.

## 5. The corrected kernel and the surviving retraction

Let K2plus be the kernel of (15). It is explicitly

```text
K2plus=(K direct_sum P_(P2)) /
       {(h_z(z),i2(z)):z in P_Z}.                   (16)
```

The map realizing this quotient as the kernel in (15) is

```text
[k,u] |-> (kappa2(k)-ell(u),pi2(u)).                 (17)
```

Equations (13),(14) show that (17) is well defined, maps onto the
kernel, and has precisely the relations in (16). In particular
there is an actual extension

```text
0 -> K -> K2plus -> D2 -> 0.
```

The old retraction extends by the explicit formula

```text
p2plus:K2plus -> S,       [k,u] |-> p(k).             (18)
```

It is well defined because p h_z=0. The old section S->K,
followed by K->K2plus, remains its section. Thus S is a direct
summand of K2plus as a Lambda-module.

Applying J to (1) and (15) gives the actual projective prefix

```text
0 -> J(K2plus)
  -> J(P_(E3)) direct_sum J(D2)
  -> J(D2) -> J(S) -> 0,                            (19)
```

with J(S) a direct summand of its displayed second kernel, by
(18). This conclusion uses actual Hom-surjectivity at both steps.
It does not treat the nine D1 Ext classes as absent; their full map
in (9) is what removes them from the approximation defect.

The ordinary source construction and the nonprojectivity/global-
dimension consequence of (19) are assigned separately. This note
ends with the exact maps, defects, and split kernel needed for that
consequence; no further replacement is proposed.
