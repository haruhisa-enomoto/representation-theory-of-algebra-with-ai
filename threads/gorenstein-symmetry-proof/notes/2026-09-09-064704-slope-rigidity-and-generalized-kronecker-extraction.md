# Slope rigidity and generalized Kronecker extraction

Date: 2026-09-09T06:47:04+09:00
Agent: /root, with /root/gsc_n2
Origination: /root proposed the three-arrow example and the general
r-arrow extraction question. /root/gsc_n2 found the direct slope
inequality, checked the example and gave the elementary reflection
descent below. /root independently obtained the same positive-form
constraint by padding an irreducible family. The agent
/root/gsc_n2/tau_orbit_transport_audit independently checked the example,
the restricted exact sequences, and all-field reflection rigidity.
Status: proved/agent. The canonical extraction is conditional on the
stated stable endomorphism algebra and surjectivity; no such algebra is
constructed. Modules and maps are finite-dimensional over the stated
field, with ordinary endomorphism composition.

## 1. The three-arrow abstract boundary is correct

Let S be the split three-arrow Kronecker algebra over any field, with
left representations having arrows Y->X. Let M,N be the left modules

```text
M: dimensions (X,Y)=(1,1), arrows (1,0,0);
N: dimensions (X,Y)=(1,2), arrows (0,(1,0),(0,1)).
```

A map M->N is a scalar at X and a column of length two at Y. The first
arrow forces the scalar to vanish, and the other two arrows then force
both column coordinates to vanish. Thus Hom_S(M,N)=0. The Euler form is

```text
<(a,b),(c,d)>=ac+bd-3bc,
```

so <dim M,dim N>=1+2-3=0. Since S is hereditary, Ext_S^1(M,N)=0.
Equivalently the projective resolution of M has kernel the two
X-projectives corresponding to the second and third arrows; applying
Hom(-,N) produces the identity k^2->k^2.

Put E=M tensor_k D N. Its corner dimensions are

```text
dim E_XX=1, dim E_XY=2, dim E_YX=1, dim E_YY=2.
```

All are nonzero. Duality gives

```text
D N tensor_S^L M=0,
E tensor_S^L E=0,
HH_n(S,E)=0 for every n>=0.                         (1)
```

For the last statement one may use the length-one bimodule resolution
directly: the Hochschild differential is

```text
k^3 -> k+k^2,     (z_1,z_2,z_3) |-> (z_1,-z_2,-z_3),
```

and is invertible over every field.

Nevertheless this E admits no nonzero rigid right S-module V with
Tor_0,1^S(V,E)=0. Write v_X=dim V e_X and v_Y=dim V e_Y. Since D N
is nonzero, these vanishings are equivalent to Tor_0,1^S(V,M)=0.
The tensor complex of the projective resolution just described is

```text
(V e_X)^2 --(v_2,v_3) |-> v_2 f_2+v_3 f_3--> V e_Y.
```

It must be an isomorphism. Hence v_Y=2v_X, and the self-Euler form is

```text
q(V)=v_X^2+v_Y^2-3v_X v_Y=-v_X^2.
```

For V nonzero, v_X>0. Therefore

```text
dim Ext_S^1(V,V)=dim End_S(V)+v_X^2 > 0.             (2)
```

The exact tensor condition also gives a concrete normal form: identify
V e_Y=(V e_X)^2, let f_2 and f_3 be the two coordinate inclusions, and
write f_1=(A,B) for any two endomorphisms of V e_X. Equation (2) holds
for every such pair of matrices.

Thus derived tensor-square vanishing, all Hochschild vanishings, and
nonzero primitive diagonals alone do not force the rigid module used
in the lifting criterion.

## 2. This particular boundary fails the canonical coupling

Let alpha:A->S be any unital homomorphism and restrict the displayed
left S-modules to A. No surjectivity is assumed. Write L_X,L_Y for
the two vertex simples, likewise restricted. They give exact sequences

```text
0 -> L_X -> M -> L_Y -> 0,
0 -> L_X -> N -> L_Y^2 -> 0.                         (3)
```

Set Z=_A A. Suppose Hom_A(M,Z)=0. The first Hom-Ext sequence implies
Hom_A(L_Y,Z)=0 and an injection

```text
Hom_A(L_X,Z) -> Ext_A^1(L_Y,Z).
```

Put h=dim Hom_A(L_X,Z), e=dim Ext_A^1(L_Y,Z), so h<=e. If also
Ext_A^1(N,Z)=0, the second sequence in (3) gives

```text
0 -> Hom_A(N,Z) -> Hom_A(L_X,Z)
  -> Ext_A^1(L_Y,Z)^2 -> 0.
```

Hence h=dim Hom_A(N,Z)+2e. Combining this with h<=e forces
Hom_A(N,Z)=0. In particular N cannot be nonzero torsionless.

For a canonical defect E, a left summand M has Hom_A(M,A)=0, while
a summand N of D(E_right) is torsionless and satisfies
Ext_A^1(N,A)=0. Therefore the displayed M,N cannot realize that
canonical coupling. This uses neither finite injective dimension,
higher grade, alpha surjectivity, nor a Hochschild argument.

## 3. General direct slope inequality

The same argument works for an arbitrary split r-arrow Kronecker
algebra and any modules M,N with positive dimension vectors

```text
dim M=(a,b),    dim N=(c,d).
```

For arbitrary alpha:A->S, assume

```text
Hom_A(M,A)=0,
Ext_A^1(N,A)=0,
Hom_A(N,A) != 0.                                   (4)
```

The last condition follows when N is nonzero torsionless. Every left
Kronecker module has its exact two-vertex sequence, so here

```text
0 -> L_X^a -> M -> L_Y^b -> 0,
0 -> L_X^c -> N -> L_Y^d -> 0.
```

As above Hom_A(L_Y,A)=0. With h,e as in Section 2, their Hom-Ext
sequences give

```text
a h <= b e,
c h-d e = dim Hom_A(N,A) > 0.
```

They force h,e>0 and therefore the strict slope inequality

```text
bc-ad > 0.                                         (5)
```

If in addition Hom_S(M,N)=Ext_S^1(M,N)=0, then

```text
ac+bd-rbc=0.
```

Substitution into (5) yields

```text
bc-ad = (c/b)(a^2+b^2-rab) > 0,
q_r(M)=a^2+b^2-rab > 0,
q_r(N)=(c^2/b^2)q_r(M) > 0.                         (6)
```

Thus the canonical coupling excludes the entire zero-or-negative
quadratic-form region in this perpendicular configuration. Root's
equivalent family proof compares M^c+L_Y^(ad-bc) with N^a when
q_r(M)<=0; the direct exact-sequence proof establishes the same strict
inequality without a family theorem.

## 4. Positive-form indecomposables are exceptional over every field

Here is the elementary reflection proof needed for (6). Let K be an
indecomposable representation of the split r-Kronecker quiver with
q_r(dim K)>0. For r=1, rank normal form of one linear map gives the
three indecomposables (1,0), (0,1), (1,1); each has endomorphism ring
k and zero self-Ext. Assume r>=2.

Write dim K=(a,b), with arrows Y->X. A vertex-supported indecomposable
is already a vertex simple. Otherwise a,b>0. Indecomposability excludes
a simple direct summand at either vertex. Consequently its combined
sink map (K_Y)^r->K_X is surjective, and its combined source map
K_Y->(K_X)^r is injective. The first assertion follows by splitting a
complement to the images in K_X; the second by splitting their common
kernel in K_Y.

If a>b, reflect at the sink. The new X-space is the kernel of the
surjective combined map, of dimension a'=rb-a>=0, and the reversed
arrows are the coordinate projections to K_Y. The quadratic form gives

```text
q_r(a,b)=b^2-a a' > 0,
0 <= a' < b^2/a < b < a.
```

Thus total dimension strictly decreases. If b>a, reflect at the
source by taking the cokernel of the injective combined map. Its new
dimension is b'=ra-b>=0, and

```text
q_r(a,b)=a^2-b b' > 0,
0 <= b' < a^2/b < a < b.
```

The equality a=b>0 is impossible because q_r(a,a)=(2-r)a^2<=0.

For completeness, these kernel and cokernel reflections are inverse
additive equivalences between the subcategories in which the combined
sink map is onto and the reflected combined source map is injective.
The inverse recovers the original space as the cokernel of its kernel
in the direct sum; the other composition recovers it as the kernel of
that cokernel. The same constructions on commuting maps prove full
faithfulness. They preserve indecomposability and the endomorphism
ring. Relabel the two vertices after each reversal if necessary.

The form q_r is unchanged by either reflection. Repeating the strict
dimension descent reaches a vertex simple. Thus already

```text
End_S(K)=k,    q_r(dim K)=1.
```

The ordinary hereditary Euler formula then proves Ext_S^1(K,K)=0.
No algebraic closure, root classification, or preservation of negative
morphism groups is needed.

## 5. Conditional canonical extraction for every number of arrows

Return to the canonical n=2 GSC situation, and suppose the full stable
endomorphism algebra S of W is a split r-Kronecker algebra, r>=1.
Assume additionally that the canonical action alpha:A->S is onto.
Write E=Ext_A^1(W,W). The finite source-presentation argument in the
[canonical self-Tor note](2026-09-09-063852-canonical-self-tor-and-kronecker-extraction.md), section 3, proves
Tor_0,1^A(E,E)=0. Surjectivity of alpha and
heredity of S then give

```text
E tensor_S^L E=0,
Hom_left-S(E,D(E_right))=Ext_left-S^1(E,D(E_right))=0. (7)
```

If a primitive diagonal E-corner is zero, the corresponding summand
of W is already noninjective and self-orthogonal. Assume both diagonal
corners are nonzero. Both E_left and D(E_right) then have sincere total
dimension vectors. The nondegenerate Euler form and (7) confine the
dimension vectors of the indecomposables on each side to a single ray.
Since each total is sincere, all these indecomposable vectors have
both coordinates positive.

Let M be an indecomposable left summand of E and N an indecomposable
left summand of D(E_right). Canonically M satisfies Hom_A(M,A)=0;
N is nonzero torsionless and Ext_A^1(N,A)=0. Thus (6) applies, and
Section 4 proves that N is exceptional. Put V=D N, a right S-module.
It has projective dimension at most one and is rigid. Equation (7),
followed by duality and taking the summand N, gives

```text
Tor_0,1^S(V,E)=0.
```

The general lifting theorem in
[2026-09-09-063852-rigid-cokernels-from-stable-projective-presentations.md](2026-09-09-063852-rigid-cokernels-from-stable-projective-presentations.md)
therefore supplies noninjective C in D(A)^perp with no positive
self-Ext and pd_A C<=3. As there, a noninjective indecomposable
summand yields conditional Boundedness and left ARC witnesses.

For exactly two arrows, the [canonical image argument](2026-09-09-063852-canonical-self-tor-and-kronecker-extraction.md), section 1, supplies
surjectivity when both diagonals are positive. For three or more arrows,
surjectivity remains an additional unproved canonical condition. Merely
restricting to a smaller arrow-image algebra does not establish rigidity
over the full stable endomorphism algebra. This note makes no such
transfer and asserts no actual canonical realization.

## Canonical implications

Together with the automatic two-arrow surjectivity argument, this proves
the conditional extraction in claim 97. The strict slope inequality
explains why the abstract three-arrow boundary cannot have the canonical
coupling, despite satisfying all its stated tensor and Hochschild tests.
The general stable endomorphism algebra and nonsurjective higher-arrow
action remain unresolved. No algebra computation or data output was used.
