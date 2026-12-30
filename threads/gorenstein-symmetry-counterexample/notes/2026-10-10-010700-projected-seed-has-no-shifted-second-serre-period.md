# The projected E seed has no shifted second-Serre period

Date: 2026-10-10T01:07:00+09:00
Agent: /root/regular_ext_construction; record assembled by /root
Status: proved/agent from the identified existing literature inputs;
not independently audited or owner-checked.
No new QPA calculation or expanded dg algebra.

## Concrete discriminator

Let D=Perf(A25), P=thick(E,F,G)^perp, j:P->D, and let l,r be the
left and right adjoints of j. Denote the ambient Serre functor by S_A
and the phantom Serre functor by S. Put X=rE, the existing nonzero
projected original exceptional object. Then

```text
H^n RHom_P(SX,X)=0 for n>10,
dim H^10 RHom_P(SX,X)=19600.                     (1)
```

Consequently

```text
S^2 X is not isomorphic to X[q] for ANY integer q.   (2)
```

In particular no element of the140-dimensional space
Nat(Id_P,S^2[-5]) can evaluate to an isomorphism on X. The same is true
for every shifted second-Serre natural map and for a map in the reverse
direction. Thus X cannot be the nonzero object killed by any of these
cones.

This is an object-level discriminator. It does not say all those
components are zero, that their cones are conservative on the whole
phantom, or that no other object has a shifted second-Serre period.

## 1. Exact inputs and provenance

Use the rational ordinary m=0 Liu--Shen source, arXiv:2609.27191v1.
The local source is

```text
references/items/arxiv/2609.27191v1/source/draft5.tex.
```

The algebra has global dimension at most2. The source Ext table at
lines550--575 gives the exceptional triple with only forward groups

```text
Ext^2(E,F)=k^5,
Ext^2(E,G)=k^31,
Ext^2(F,G)=k^7.
```

The inverse-Serre source calculation at lines940--1015 gives, among
others, the following complexes concentrated in degree4:

```text
RHom(E,S_A^(-1)E)=k[-4]^100,
RHom(F,S_A^(-1)E)=k[-4]^23,
RHom(G,S_A^(-1)E)=k[-4]^4,
RHom(G,S_A^(-1)F)=k[-4]^13,
RHom(G,S_A^(-1)G)=k[-4]^76.
```

These are the inherited literature inputs already preserved in the
cotilting strand's [phantom-projector note](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md), sections4–5.

That note also preserves the actual right-mutation triangles below and
the calculation

```text
H^n RHom_P(X,X) = k                 at n=0,
                  k^100            at n=3,
                  k^239            at n=4,
                  k^140            at n=5,
                  0                otherwise.          (3)
```

In particular X is nonzero and End(X)=k. The present derivation does
not require identifying the characteristic map from HH^5(P) to the
140-dimensional last group in(3). It also does not require the later
second-inverse-Serre5248 calculation or its finite-field certificate.

## 2. Two projection formulas

Write X_D=jX and Y=S_A^(-1)E. Serre duality for an admissible embedding
gives

```text
r = S l S_A^(-1),
S^(-1) X = lY.
```

Consequently

```text
RHom_P(SX,X) = RHom_P(X,S^(-1)X)
             = RHom_D(X_D,j lY).                  (4)
```

The right projection X_D is the actual composite of the right mutations
through S_AE,S_AF,S_AG. Its triangles are

```text
X1 -> E -> S_AE,
X2 -> X1 -> (S_AF)[1]^5,
X_D -> X2 -> (S_AG)[1]^31 direct_sum (S_AG)[2]^35.  (5)
```

Every map here is the corresponding coevaluation; no splitting of
these objects is asserted.

The left projection of Y is formed in the reverse exceptional order:

```text
Y0=Y,
Y1=L_G Y,
Y2=L_F Y1,
Y3=L_E Y2=j lY.                                  (6)
```

All three are the actual evaluation cones.

## 3. The relevant coefficient tops

The final coevaluation layer in(5), together with the degree-four
inverse-Serre entries in section1, gives

| T | Highest degree of RHom_D(X_D,T) | Dimension there |
| --- | --- | --- |
| E | 5 | 35*4=140 |
| F | 5 | 35*13=455 |
| G | 5 | 35*76=2660 |

Here is why the top groups cannot be affected by uncomputed maps.
For ordinary modules T,U, S_A^(-1)U has cohomology in degrees0,...,2,
so RHom(T,S_A^(-1)U) has no cohomology above degree4. Applying Hom(-,T)
successively to(5), the first cone has upper degree at most3, and the
second at most4. In the last cone, the summand(S_AG)[2]^35 contributes
its known degree-four Hom shifted to degree5. The previous term has
upper degree4, so the final top group is exactly the stated one.

The coefficient complexes for the three left mutations in(6) are

```text
RHom(G,Y)=k[-4]^4,

RHom(F,Y1)=k[-4]^23 direct_sum k[-5]^28,

RHom(E,Y2)=k[-4]^100
            direct_sum k[-5]^239
            direct_sum k[-6]^140.                (7)
```

For example the first evaluation triangle contributes7*4=28 in
degree5 when tested by F. When tested by E it first contributes31*4
in degree5; the second triangle adds5*23 in degree5 and5*28 in
degree6. Their preceding coefficient maps have disjoint cohomological
supports, proving the vector-space dimensions in(7). The actual cone
maps themselves are retained.

## 4. A uniform ambient starting bound

Because gl.dim(A)<=2, the ordinary module E satisfies

```text
S_A T has cohomology in [-2,0] for T=E,F,G,
Y=S_A^(-1)E has cohomology in [0,2].
```

The bounded hyper-Ext spectral sequence therefore gives

```text
RHom(E,Y) has upper degree at most4,
RHom(S_A T,Y) has upper degree at most6.
```

The right-mutation filtration(5) has constituents

```text
E, (S_AE)[-1], (S_AF)^5,
(S_AG)^31, (S_AG)[1]^35.
```

It follows, without any additional rank calculation, that

```text
RHom_D(X_D,Y0) has upper degree at most7.          (8)
```

This bound alone is sufficient for the exact top calculation.

## 5. Successive top groups cannot cancel

Apply RHom_D(X_D,-) to the three evaluation triangles in(6).
The coefficient term at a mutation through T is

```text
RHom(T,Y_previous) tensor_k RHom(X_D,T).
```

Use(7), the table in section3, and(8). At the first step that term
has top degree9 and dimension4*2660=10640, whereas the old term has
upper degree7. Its cone therefore has exact top degree8 with that
dimension. Repeat at the next two steps:

| Stage | Coefficient term: top degree and dimension | Old upper bound | Cone: exact top degree and dimension |
| --- | --- | --- | --- |
| L_G | 9, 4*2660=10640 | 7 | 8,10640 |
| L_F | 10,28*455=12740 | 8 | 9,12740 |
| L_E | 11,140*140=19600 | 9 | 10,19600 |

At each step the preceding Hom term vanishes in both degrees adjacent
to the coefficient top, so the long exact cohomology sequence identifies
the cone's highest group with that coefficient group. Thus no unknown
composition pairing or rank can change the last column. Equations(4)
and(6) now prove(1).

## 6. All shifted second-Serre isomorphisms are excluded on X

If S^2 X were isomorphic to X[q], Serre duality in P would imply

```text
H^n RHom_P(SX,X) = D Ext_P^(q-n)(X,X).
```

By(3) the right side has highest nonzero degree q, and its group in
that degree has dimension1. Equation(1) instead has highest degree10
with dimension19600. Equality of supports would force q=10, and then
the dimensions contradict each other. This proves(2) for all integers.

The argument supplies a finite detector for the natural-transformation
search: evaluating any proposed shifted second-Serre map on this
specific nonzero object cannot give an isomorphism. It leaves open
the search for a different nonzero object on which a negative-shift
map is invertible, and it makes no eventual-counit claim for those
other candidates.
