# Third syzygies and a nonsimple third-Ext dual

Date: 2026-09-12T04:04:42+09:00
Agent: /root
Status: proved/agent; AUS-036 remains unresolved

Let S be a finite-dimensional symmetric algebra over any field k,
with finite right modules. Let R be full, additive, summand-closed,
rigid and functorially finite, and suppose proj S⊆R. Put

```text
B=R^⊥¹,             I=add(Ω³R∪proj S).
```

Use the [perpendicular construction](2026-09-12-032056-rigid-perpendiculars-and-the-two-missing-syzygies.md)
and the [functor-dimension theorem](2026-09-12-034540-perpendicular-functors-detect-relative-projectives-in-degree-three.md).
Write H_M=Hom_S(−,M)|B and Q_M=Hom_S(M,−)|B. The simple
contravariant and covariant functors indexed by an indecomposable
X∈B are s_X and s^X, respectively.

The preceding theorem gives pd s_X=grade s_X=3 for nonprojective
X∈R. Here grade three means vanishing of Ext into every finitely
generated projective in degrees zero, one and two, with nonvanishing
in degree three. This note identifies the last projective in the
minimal resolution. It then gives a small explicit example in which
third Ext does not take this simple functor to a simple functor.

## The last projective is determined by the ambient syzygy

**Proposition.** For every nonprojective indecomposable X∈R,
the minimal projective resolution of s_X has the form

```text
0→H_(Ω³X)→H_(B₂)→H_(B₁)→H_X→s_X→0,        B₁,B₂∈B.         (1)
```

The underlying sequence of S-modules

```text
0→Ω³X→B₂→B₁→X→0                                             (2)
```

is exact. Its last map is right almost split in B. Its first map
need not be left almost split in B, as the example below shows.

**Proof.** Choose a minimal right almost split map g:B₁→X in B.
It is epic since the ordinary projective cover of X factors through
it. Set K=ker g. The preceding proof shows that

```text
Ext¹_S(Z,K) ≅ s_X(Z)                  for every Z∈R.           (3)
```

Choose a minimal right B-approximation q:B₂→K. Its kernel J
belongs to I. To see this without any extra closure assumption,
start with the complete cotorsion-pair sequence whose kernel is
in I and remove the redundant zero-mapping summands of its middle
term. The kernel of q is a direct summand of the original kernel.
Thus we have an exact sequence 0→J→B₂→K→0 with J∈I.

For Y∈I, applying Hom_S(−,Y) gives

```text
coker[Hom_S(B₂,Y)→Hom_S(J,Y)] ≅ Ext¹_S(K,Y),                  (4)
```

because Ext¹_S(B₂,Y)=0. If Y is projective over S the right
side is zero. If Y=Ω³Z is a nonprojective indecomposable in I,
symmetric duality and (3) give

```text
Ext¹_S(K,Ω³Z) ≅ D Ext¹_S(Z,K) ≅ D s_X(Z).                    (5)
```

This is zero unless Z≅X, and for Z=X it is one-dimensional
over the corresponding division endomorphism ring. Minimal
syzygy induces a bijection between the nonprojective indecomposables
of R and I and preserves their division endomorphism rings.

The inclusion J→B₂ is in the categorical radical: an invertible
matrix component would give a direct summand of B₂ on which q
is zero, contradicting right minimality. Consequently the image
on the left of (4) lies in rad_I(J,Y) whenever Y∈I. For every
indecomposable summand Y of J, its projection J→Y therefore
survives in (4) modulo the radical. Equations (4) and (5) imply
that J has no projective summand and all its summands are Ω³X.
The dimension at Y=Ω³X makes the multiplicity exactly one.
Hence J≅Ω³X.

Splicing with 0→K→B₁→X→0 gives (1) and (2). The middle
map B₂→B₁ is radical as well: an invertible matrix component
would give a direct summand of B₁ killed by g, contrary to its
right minimality. All three differentials between representables
are therefore radical, so (1) is minimal. ∎

For clarity, define the covariant functor

```text
E_X(Y)=Ext³_mod B(s_X,H_Y).
```

The proof gives E_X|I a simple value pattern: it is supported only
at Ω³X among the indecomposables of I. This does not assert that
E_X is simple as a functor on the larger category B.

There is a genuine duality on the functors of projective dimension
and grade three. Applying Hom into representables to (1) gives
a covariant projective resolution

```text
0→Q_X→Q_(B₁)→Q_(B₂)→Q_(Ω³X)→E_X→0.                         (6)
```

Dualizing this finite projective complex again recovers (1).
It follows that E_X has projective dimension and grade three,
with its third-Ext dual equal to s_X. This uses finite-projective
biduality, not a claim that grade-three functors form a Serre
subcategory of either ambient functor category.

## A six-dimensional example

Let S be the path algebra of

```text
1 ─a→ 2 ─b→ 1
```

modulo the two length-three paths aba and bab. Products are
written in traversal order, so ab starts at vertex 1. A basis is
e₁,e₂,a,b,ab,ba. The functional taking ab and ba to 1 and
the other basis elements to zero gives a symmetric nondegenerate
form (u,v)↦λ(uv): the basis elements pair as e₁ with ab,
e₂ with ba, and a with b. Thus S is symmetric of dimension six
over every field, including characteristic two.

Write P_i=e_iS, let X and Z be the simples at vertices 1 and 2,
and let U and V be the length-two modules with respective
top-to-socle sequences (1,2) and (2,1). The six indecomposables
are P₁,P₂,X,Z,U,V. For example, this follows from a homogeneous
Jordan basis for the degree-one nilpotent operator a+b, whose
cube is zero: its chains have length at most three and alternate
the two vertices. This argument works over any field.

Take

```text
R=add(P₁⊕P₂⊕X).
```

This category is rigid since P₁,P₂ are projective-injective and
Ext¹_S(X,X)=0. It is functorially finite since it has a finite
additive generator. Applying Hom to 0→V→P₁→X→0 gives

| M | X | Z | U | V |
|---|---|---|---|---|
| dim_k Ext¹_S(X,M) | 0 | 1 | 0 | 1 |

Indeed Hom(V,X)=0, Hom(V,Z) is generated by its top quotient,
Hom(V,U) is generated by the map from its top to soc U and
is the restriction of P₁→U, and End(V)=k while restrictions
of maps P₁→V are zero. Therefore

```text
B=add(P₁⊕P₂⊕X⊕U),          I=add(P₁⊕P₂⊕U).
```

The syzygies are ΩX=V, Ω²X=Z and Ω³X=U.

The top quotient g:U→X is minimal right almost split in B:
the top quotient P₁→X factors through it, Hom(P₂,X)=0,
and rad End(X)=0. Its kernel is Z. The projective cover
P₂→Z is a minimal right B-approximation, since no other
indecomposable of B maps nontrivially to Z. Thus (2) becomes

```text
0→U ─i→ P₂ ─p→ U ─g→ X→0,                                (7)
```

where i identifies U with rad P₂, and p is the top quotient
P₂→Z followed by the inclusion Z→U of its socle.

The first map i is not left almost split in B. The nonsection
g:U→X cannot factor through i because Hom_S(P₂,X)=0.
In particular, a right almost split last map, an indecomposable
first term and exactness on both restricted Hom complexes do
not supply the missing left almost split property.

## The third-Ext dual has a lower-dimensional subobject

From (7),

```text
E_X(Y)=coker[Hom_S(P₂,Y)→Hom_S(U,Y)].                         (8)
```

The following table computes it on every indecomposable of B.

| Y | dim Hom(U,Y) | dimension of the restriction image | dim E_X(Y) |
|---|---:|---:|---:|
| P₁ | 1 | 1 | 0 |
| P₂ | 1 | 1 | 0 |
| X | 1 | 0 | 1 |
| U | 1 | 0 | 1 |

The first two restriction maps are surjective by injectivity of
P₁ and P₂. Hom(P₂,X)=0. Every map P₂→U has image in soc U
and kills rad P₂, so its restriction along i is zero. Also
End(U)=k. These observations give all entries directly.

The map E_X(g):E_X(U)→E_X(X) is an isomorphism, taking the
class of id_U to the class of g. Hence E_X is a nonsplit
length-two functor with exact sequence

```text
0→s^X→E_X→s^U→0.                                          (9)
```

Its subfunctor s^X is supported at X, and the quotient is
supported at U. The sequence cannot split because the induced
map along g would then be zero. Maps through either projective
cause no additional support, as the table also shows.

The grade-three conclusion for E_X follows from (6). In contrast,
s^X has projective dimension exactly two. The socle inclusion
X→P₁ is left almost split in B and its cokernel is U, giving

```text
0→Q_U→Q_(P₁)→Q_X→s^X→0.
```

Here

```text
Ext²_mod B^op(s^X,Q_U)
   =coker[Hom_S(U,P₁)→End_S(U)]=k:
```

every map U→P₁ has image in soc P₁, which is killed by
P₁→U. Thus the class of grade-three functors is not closed
under subobjects, even in this finite example. Third Ext sends
the simple grade-three functor s_X to a nonsimple functor.

## Canonical implications

The minimal third syzygy of s_X is exactly H_(Ω³X), so the
last projective in the resolution is not an additional unknown.
The proof guarantees simplicity of the third-Ext dual after
restriction to the relative injectives. On all of B,
it need not be simple, and grade-three functors need not form
a Serre subcategory. Counting simples through a supposed
simple-to-simple third-Ext duality therefore cannot finish
AUS-036 from the preceding hypotheses.

The example has finite R and does not refute AUS-036. All the
calculations are the displayed analytic module and functor
calculations; no numerical search or data output is used.
