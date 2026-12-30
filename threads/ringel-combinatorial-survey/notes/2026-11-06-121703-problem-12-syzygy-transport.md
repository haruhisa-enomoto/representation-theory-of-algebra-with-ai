# Transporting controlled embeddings through syzygy

Date: 2026-11-06T12:17:03+09:00
Agent: Codex

Status: proved/agent. This is a constructing-agent argument, not independently
audited or owner-checked. All calculations below are theoretical. Problem 12
remains unresolved for general tame algebras.

## 1. A transport lemma

Let A be a finite-dimensional selfinjective algebra and E an exact category.
Suppose F:E→mod A is a controlled exact embedding, with additive control
class C containing every projective A-module. Suppose further that there
is a natural epimorphism

```text
π:P→F
```

such that P is an exact functor with projective values and π_X is a
projective cover for every X. Then G=ker π is a controlled exact embedding.
It sends X to a minimal syzygy ΩF(X), and it is controlled by

```text
D = add(projective A-modules ∪ {ΩC : C∈C}).
```

**Proof.** Naturality defines G on morphisms. Applying the kernel lemma to
a conflation, using the exactness of both P and F, proves exactness of G.
Its values are the indicated minimal syzygies because the epimorphisms are
projective covers.

Write [proj] for maps factoring through projectives. On the stable module
category, syzygy is an equivalence. The morphism Gf represents the stable
syzygy of Ff, since it is obtained from the chosen natural lift P(f) to
the projective covers. Given h:GX→GY, apply the inverse stable syzygy
equivalence to its class and lift the result to a map FX→FY. Decompose
this lift using control:

```text
FX→FY = Ff + c,       c∈[C](FX,FY).
```

The stable syzygy of c factors through syzygies of control objects. Lift
those factorizations to module maps. The difference from h−Gf factors
through projectives. Thus every h belongs to `G Hom_E(X,Y)+[D](GX,GY)`.

For directness, suppose Gf factors through D. Applying inverse stable
syzygy shows that Ff, modulo projectives, factors through C. Since C
already contains the projectives, Ff itself lies in [C]. The original
direct-sum control decomposition implies f=0. The same argument shows
that G is faithful. This proves the control decomposition and the lemma.

The hypotheses are substantive. Arbitrary choices of projective covers
do not define a functor, and top F need not be exact. Also, projective
factorizations cannot simply be added to a control ideal unless their
intersection with the image of the source Hom spaces is zero and they
already lie in the controlled summand.

## 2. The quaternion group algebra and a first embedding

Let k be algebraically closed of characteristic two, and let A=kQ_8.
Use its presentation

```text
A = k⟨x,y⟩/(x²+yxy, y²+xyx, x⁴, y⁴).
```

It is an eight-dimensional symmetric algebra. Write J=rad A and
z=xyxy=yxyx. A basis and its radical layers are

```text
A:    1,x,y,xy,yx,xyx,yxy,z,
J²:   xy,yx,xyx,yxy,z,
J³:   xyx,yxy,z,
J⁴:   z,
J⁵:   0.
```

These conventions match the presentation and basis in
Ivanov–Ivanov–Volkov–Zhou, arXiv:1407.4341v1, source lines 580–606.
They give x²y=y²x=xy²=yx²=0, x³=y³=z, and the multiplication
rules used below. Symmetry also gives dim ann_A(J²)=8−dim J²=3.
Since J³ annihilates J², this annihilator is J³.

Let X=(X_1,X_2;α,β) be a Kronecker representation in L. Define F(X)
on X_1⊕X_2 by

```text
x(v,w)=(0,αv),       y(v,w)=(0,βv).
```

On a Kronecker morphism (a,d), use the block diagonal map (a,d).
This functor is faithful and exact. The absence of simple direct summands
in X says that α,β have zero common kernel and that their images span
X_2. Hence rad F(X)=soc F(X)=X_2.

Every A-map F(X)→F(Y) consequently has block form

```text
[ a  0 ]
[ c  d ],
```

where (a,d) is a Kronecker morphism and c:X_1→Y_2 is arbitrary.
The maps having only the c block are exactly the maps factoring through
finite sums of the simple A-module k. Thus F is controlled by add k.
This ideal has square zero, so F also preserves indecomposability.

Every map F(X)→A has image in ann_A(J²)=J³. Every map A→F(Y)
kills J². Therefore every projective factorization between F-images is
zero. We may enlarge the control class to add(A⊕k) without changing its
ideal on the image.

## 3. An exact controlled syzygy embedding

There is a natural projective cover

```text
π_X:A⊗_k X_1 → F(X),       1⊗v ↦ (v,0).
```

It is surjective because αX_1+βX_1=X_2, and is minimal because it
induces an isomorphism on tops. The functor A⊗_k X_1 is exact.
The transport lemma applies, giving a controlled exact embedding

```text
G(X)=ker π_X,       with control add(A⊕J).
```

Here Ωk=J. If dim X=(a,b), then

```text
dim G(X)=8a−(a+b)=7a−b.
```

In particular G(P_1) has dimension 5 and G(P_2) has dimension 11.
This is a construction on all of L, including its preprojective and
preinjective objects; it is not just a stable-category parametrization.

## 4. Identifying actual homogeneous tubes in the image

Fix λ∈k× and let T=J_{λ,n} be an invertible Jordan block of size n.
Put M_{λ,n}=F(R_{λ,n}), with the regular convention α=1, β=T.
These are indecomposable of dimension 2n.

Their two-periodicity can be verified from the projective covers. The
kernel of A⊗k^n→M_{λ,n} is generated as a left module by

```text
u(v)=y⊗v+x⊗Tv.
```

In the following formulas v ranges over k^n:

```text
xu(v)   = xy⊗v + yxy⊗Tv,
yu(v)   = xyx⊗v + yx⊗Tv,
xyu(v)  = xyx⊗Tv,
yxu(v)  = yxy⊗v,
xyxu(v) = z⊗v,
yxyu(v) = z⊗Tv.
```

Because T is invertible, these generate six independent n-dimensional
layers: the u layer and the xy,yx,xyx,yxy,z layers. Their dimension is
6n, the dimension of the kernel, proving equality. The resulting
epimorphism A⊗k^n→ΩM_{λ,n}, sending 1⊗v to u(v), is a
projective cover: the u(v) are independent modulo J²(A⊗k^n),
whereas JΩM_{λ,n} is contained in that subspace. Its kernel has basis
given by the vectors

```text
w(v)=xyx⊗Tv+yxy⊗v,       z⊗v.
```

Indeed the multiplication formulas force the coefficients of
1,x,y,xy,yx to vanish in a kernel vector, and leave precisely these
relations among the last three basis layers. Their actions are

```text
xw(v)=z⊗v,       yw(v)=z⊗Tv,       x(z⊗v)=y(z⊗v)=0.
```

Thus Ω²M_{λ,n}≅M_{λ,n}. Since A is symmetric, τM_{λ,n}≅M_{λ,n}.

It remains to check that n is quasi-length in a single tube, rather than
just a label on periodic modules. Apply F to the Kronecker almost split
sequence at R_{λ,n}, with R_{λ,0}=0. Its image is

```text
η_n: 0 → M_{λ,n} → M_{λ,n+1}⊕M_{λ,n−1} → M_{λ,n} → 0.
```

It is nonsplit, because controlled functors reflect retractions. We show
that its class is in the simple socle of Ext¹_A(M_{λ,n},M_{λ,n}),
as a right End_A(M_{λ,n})-module under pullback. By the
Auslander–Reiten duality and socle construction, a nonzero such class
gives the almost split sequence when τM_{λ,n}≅M_{λ,n}.

The endomorphism algebra consists of block matrices as in Section 2,
with a=d in k[T], and arbitrary c. Its radical consists of the
diagonal part a∈(T−λ1)k[T] together with all c blocks. Pullback of
η_n by a radical diagonal part is zero because the original Kronecker
sequence is almost split. Pullback by a c block is zero as well: lift
c:k^n→k^n through the surjection on socles of the ending map of η_n.
The resulting map M_{λ,n}→M_{λ,n+1}⊕M_{λ,n−1}, which sends
top to socle and kills the socle, is A-linear and lifts c through that
ending map. Such a lift splits the pullback. This proves the socle claim.

The sequences η_n are therefore almost split in mod A. Their
indecomposable terms and arrows form an entire homogeneous component,
with mouth M_{λ,1}. No additional arrows can attach, since the almost
split sequences at all these vertices have been identified. Write this
tube as T_λ.

Finally let N_{λ,n}=G(R_{λ,n})=ΩM_{λ,n}, of dimension 6n.
They are indecomposable nonprojective modules. The stable syzygy
equivalence sends the almost split triangles of T_λ to almost split
triangles on these modules. Since G is exact, their representing short
exact sequences have middle term N_{λ,n+1}⊕N_{λ,n−1}. There is no
additional projective middle summand: the two end terms have total
dimension 12n, already the dimension of this nonprojective middle term.
Thus these are almost split sequences in mod A, and the N_{λ,n}
form another actual homogeneous tube, with mouth dimension six.

We have therefore constructed the embeddings required by Problem 12 for
every T_λ and ΩT_λ with λ∈k×. No assertion is made that these are all
the homogeneous tubes of kQ_8. The parameters 0 and ∞ were excluded
from the periodicity argument and are not covered by this conclusion.

## Sources and scope

- Ivanov, Ivanov, Volkov and Zhou,
  [*On the Hochschild cohomology ring of the quaternion group of order
  eight in characteristic two*, arXiv:1407.4341v1](https://arxiv.org/abs/1407.4341v1),
  source lines 580–606: the presentation, basis and symmetry of A.
  The multiplication and module arguments above are given here.
- Assem–Simson–Skowroński, *Elements of the Representation Theory of
  Associative Algebras*, Volume 1, IV.2.13 and the proof of IV.3.1,
  printed pp. 118 and 120: Auslander–Reiten duality and its simple-socle
  construction of almost split sequences. The existing local text was
  read; PDF page 131 (printed p. 120) was rendered and visually checked.
- The standard stable-category facts for a selfinjective algebra are
  that Ω is an equivalence preserving almost split triangles, and that
  τ≅Ω² for a symmetric algebra. These are used only after establishing
  the projective-cover and control hypotheses required for an exact
  module-category functor.

The transport lemma and the explicit embeddings are agent deductions;
historical novelty has not been established. They are positive constructions
in a specified target and family, not a solution of the universal question.

## Canonical implications

The quaternion tubes constructed above are not counterexamples to Problem
12. Syzygy transport supplies a reusable way to extend a controlled exact
embedding to further tubes when a natural exact projective-cover functor
exists. The remaining issue is to cover other tubes or find an obstruction
in another tame target. No general exactness of projective covers, no
general preservation of control by stable equivalences, and no exhaustion
of the quaternion module category is asserted.
