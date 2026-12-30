# Periodic projective covers obstruct wide syzygy-tail reductions

Date: 2026-10-21T02:51:29+09:00
Agent: /root/tensor_goodness; integrated by /root
Status: `proved/agent`.
Not independently audited or owner-checked. No novelty claim.

This note gives a general obstruction and an explicit finite-type
example. It refutes automatic existence of the wide subcategory
required by [the wide syzygy-tail theorem](2026-10-21-023154-wide-syzygy-tail-basis.md). It does not refute resolving
PIC: the example is Frobenius and satisfies counting.

## The periodic-cover obstruction

Let C be a resolving subcategory of finite modules over an Artin
algebra A. Suppose C contains modules M_1,...,M_t such that:

1. Each M_j is syzygy-periodic: Ω^(r_j) M_j is isomorphic to M_j
   for some r_j>0, using projective-cover syzygies.
2. Every indecomposable projective A-module occurs as a summand of
   at least one projective cover P(M_j).

If C is proper in mod A, there is no wide subcategory W of mod A
contained in C which is closed under ambient projective covers and
contains some syzygy of every C-object.

Indeed W is closed under Ω: take the kernel of the ambient projective
cover of a W-object. Some Ω^n M_j belongs to W by absorption.
Choose a multiple mr_j>=n and apply Ω another mr_j-n times.
Periodicity implies M_j belongs to W. Consequently P(M_j) belongs
to W, and summand closure puts every indecomposable projective in W.
Every finite A-module is the cokernel of a map between finite
projectives. Cokernel closure then gives W=mod A, contrary to
W contained in the proper category C.

Thus a periodic family whose projective covers generate proj A
is a concrete obstruction to the automatic-wide-tail route.

## The algebra and the resolving category

Let k be any field, let R=k[ε]/(ε^2), and let S=R/(ε).
Write i:S->R for i(1)=ε and π:R->S for the quotient.
Define

```text
A = [R 0]
    [R R].
```

Finite left A-modules are arrows f:X->Y of finite left R-modules.
Morphisms are commuting squares, and short exact sequences are
exact at both vertices. The indecomposable projective A-modules are

```text
P_1=(R --1--> R),       P_2=(0 -> R).
```

Let C be the full subcategory of monomorphisms X->Y. It is resolving.
It contains P_1,P_2. Extensions of monomorphisms are monomorphisms
by the kernel part of the snake lemma. A subobject of a monomorphism
is again a monomorphism, so in particular kernels of epimorphisms
between C-objects belong to C. Closure under sums and summands is
immediate.

Notice also that every A-projective is a monomorphism, and every
submodule of an A-projective is a monomorphism. Therefore

```text
Ω(mod A) is contained in C.                              (1)
```

The category C is proper: the arrow (R->0) is not an object of C.

## A direct classification of C

There are exactly five indecomposable objects:

```text
a=(0 -> S),       b=(0 -> R)=P_2,
c=(S --1--> S),   d=(R --1--> R)=P_1,
e=(S --i--> R).                                          (2)
```

Here is a proof valid over every field. Regard a monomorphism as a
submodule X of Y. Write X=R^u direct-sum S^v. Since R is injective
over itself, the inclusion of the R^u summand into Y splits.
Remove the resulting summand (R^u --1--> R^u). The remaining domain
is semisimple.

Write its codomain as R^m direct-sum S^n. The remaining domain is a
k-subspace L of

```text
soc(R^m direct-sum S^n)=εR^m direct-sum S^n.
```

Automorphisms of R^m direct-sum S^n induce on this socle all invertible
block matrices

```text
[g h]
[0 l],
```

where g belongs to GL_m(k), l belongs to GL_n(k), and h is arbitrary.
Choose coordinates for L intersect εR^m and for the projection of L
to S^n. The block h removes the graph between the latter projection
and εR^m. Consequently an automorphism carries L to

```text
εR^r direct-sum S^s
```

in coordinate summands. The inclusion then decomposes into r copies
of e, m-r copies of b, s copies of c, and n-s copies of a. Together
with the removed copies of d, this proves the list.

Each object in (2) is indecomposable. The endomorphism rings of a,c
are k, those of b,d are R, and

```text
End(e)={ (α,β) in k times R : βε=εα } is isomorphic to R.
```

All these rings are local. Their dimension vectors and arrow maps
distinguish the five isomorphism classes.

It follows that C=add(a direct-sum b direct-sum c direct-sum d
direct-sum e). In particular C is contravariantly finite: taking bases
of the finitely many Hom spaces gives a right add-generator
approximation of any A-module. Thus C belongs to a finite complete
hereditary cotorsion pair by the approximation result already
established in the resolving-pic thread.

Equation (1) and the finite list (2) show that A itself is
1-syzygy-finite. The example therefore satisfies the ambient finite
syzygy-type hypothesis, not merely a finiteness condition internal
to C.

## The Frobenius structure

The exact structure on C is inherited from mod A. It has enough
projectives, and its projectives are add(P_1 direct-sum P_2), because
C is resolving and contains all A-projectives.

Both projectives are relatively injective. For a monomorphism f:X->Y,

```text
Hom_C((X->Y),P_1) = Hom_R(Y,R),
Hom_C((X->Y),P_2) = Hom_R(coker f,R).
```

The vertex-Y functor is exact. The cokernel functor is also exact on
short exact sequences of monomorphisms, by the snake lemma. Since
R is an injective R-module, both displayed contravariant functors
are exact on C-conflations.

There are conflations

```text
0 -> a -> P_2 -> a -> 0,
0 -> c -> P_1 -> c -> 0,                                (3)
```

induced respectively by i,π at the second vertex and by (i,i),(π,π)
at both vertices.

There is also a conflation

```text
0 -> e -> P_1 direct-sum P_2 -> e -> 0.                  (4)
```

Identify the middle arrow with R -> R direct-sum R, x |-> (x,0).
The inflation in (4) has domain map i:S->R and codomain map

```text
R -> R direct-sum R,       r |-> (r,-εr).
```

The deflation has domain map π:R->S and codomain map

```text
R direct-sum R -> R,       (x,y) |-> εx+y.
```

These are commuting squares and exact at both vertices. This checks
(4) directly, including in characteristic two.

The list (2) and sequences (3)-(4) give enough relative injectives.
Since P_1,P_2 are themselves injective, an injective object must split
off from a sum of them. Therefore C is Frobenius with

```text
proj C = inj C = add(P_1 direct-sum P_2).
```

In particular it is a concrete good-pair example with both counts
equal to two.

## Syzygy periodicity

The deflations in (3) are ambient projective covers. Their kernels
lie in the radicals of P_2 and P_1 respectively, or equivalently
their maps on A-tops are isomorphisms. Hence

```text
Ωa is isomorphic to a,       Ωc is isomorphic to c.      (5)
```

The deflation in (4) is likewise a projective cover. The top of an
arrow (X->Y) as an A-module has vertex components

```text
X/εX,       Y/(f(X)+εY).
```

For e these are S,S, exactly the tops of P_1 direct-sum P_2.
The map in (4) induces isomorphisms on those components. Thus
Ωe is isomorphic to e as well. Every nonprojective indecomposable
of C is syzygy-periodic of period one.

Only (5) is needed for the obstruction: the projective cover of a
is P_2 and the projective cover of c is P_1.

## Failure of every admissible wide tail

Suppose W contained in C were wide, closed under ambient projective
covers, and contained some syzygy of every C-object. Equation (5)
would put a,c in W. Projective-cover closure would then put P_2,P_1
in W.

The following morphism is between those two W-objects:

```text
(0,id_R) : (0 -> R) -> (R --1--> R).
```

Its ambient cokernel is (R->0). Wide closure would require that
cokernel to lie in W, but it is not a monomorphism and does not lie
in C. This is an explicit contradiction.

Thus no W satisfying the wide syzygy-tail theorem exists for this C,
even though C is representation-finite, Frobenius, contravariantly
finite, and syzygy-finite, and A is 1-syzygy-finite.

## The exact Grothendieck rank nevertheless has the desired value

There is a conflation

```text
0 -> c -> e -> a -> 0,
```

whose maps are (id_S,i) and (0,π). Together with (3), its relations
give

```text
[b]=2[a],       [d]=2[c],       [e]=[a]+[c].
```

Thus K_0(C) is generated by [a],[c]. Their ambient composition
vectors are (0,1) and (1,1), which are independent over Z.
Consequently K_0(C) is free of rank two, as required.

The example isolates the mechanism missing from the wide criterion:
the exact relations can give the correct rank in a finite Frobenius
category even when taking ambient cokernels necessarily leaves that
category. Finite syzygy-type arguments must use such extension
relations directly or use another construction.


## Canonical implications

Claim 26 retains its sufficient wide-subcategory hypothesis. Its
automatic satisfaction is refuted, even for a finite-type Frobenius
resolving category over a 1-syzygy-finite algebra. This is a refutation
of a proposed reduction, not of resolving PIC.
