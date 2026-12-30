# A minimal Enomoto counterexample has quadratically large tau-rigid centralizers

Date: 2026-08-11T01:36:12+09:00
Agent: codex

## Result

Let `A` be a minimal brick-infinite algebra over an algebraically closed
field which is a counterexample to Enomoto's infinite-semibrick conjecture.
For an indecomposable tau-rigid module `T` of projective dimension at most
one, write

```text
g_T in K_0(proj A),       E_T=End_A(T),
B_T=T/(rad E_T)T.
```

There are constants `epsilon,c>0`, depending only on `A`, such that, apart
from finitely many `T`,

```text
dim_k E_T >= epsilon ||g_T||_1^2 >= c (dim_k T)^2.          (1)
```

Moreover, these `T` and `B_T` are faithful, the `B_T` are pairwise
nonisomorphic bricks, and

```text
T(B_T)=Fac(T).
```

Thus the residual counterexample is not merely a regime with only finitely
many tau-rigid bricks.  Its infinitely many indecomposable tau-rigid modules
of projective dimension one must have asymptotically maximal, quadratic-size
local endomorphism algebras.  No uniform lower bound on the dimensions of
their DIJ brick quotients has been established.

There is also a uniform contraction consequence.  After decreasing `c` if
necessary, every sufficiently large such `T` has a nonzero endomorphism `f`
of minimum possible rank whose image `I_f` satisfies

```text
I_f is a brick,       f^2=0,
dim_k I_f <= (1-c) dim_k T + 1.                         (3)
```

For fixed `T`, the isomorphism classes of the images of all minimum-rank
nonzero endomorphisms form a semibrick.  Hence, in a counterexample, there
can be only finitely many such image types for each `T`.

The endomorphism may furthermore be chosen in the right socle of `E_T`.
For that choice it annihilates `(rad E_T)T`, and hence induces an epimorphism

```text
B_T -> I_f.                                                (4)
```

If this is not an isomorphism, then `Hom_A(I_f,B_T)=0`.

## Proof

The minimal-counterexample reduction already gives that `A` is `E`-finite:
every rational g-vector lies in the tau-tilting fan.  Mousavand--Paquette
prove that a minimal brick-infinite algebra with the tau-convergence property
is not `E`-finite.  Their definition says that tau-convergence occurs when
there is an infinite sequence of pairwise nonisomorphic indecomposable
tau-rigid modules `T_i` of projective dimension one for which

```text
q(g_(T_i)/||g_(T_i)||_1)
```

has infimum zero.  Consequently `A` does not have tau-convergence.  Since a
minimal brick-infinite algebra has, with only finitely many exceptions,
faithful indecomposable tau-rigid modules of projective dimension one, there
is a uniform `epsilon>0` such that

```text
q(g_T/||g_T||_1) >= epsilon                         (5)
```

for every such `T` outside a finite set.  Otherwise a sequence with values
tending to zero would be a tau-convergent sequence.

For a tau-rigid module of projective dimension at most one,
Mousavand--Paquette's Cartan-form identity is

```text
q(g_T)=dim_k End_A(T).
```

Combining this with (5) proves the first inequality in (1).  If `C_A` is the
Cartan matrix, the projective resolution of `T` gives

```text
dimvec(T)=C_A g_T.
```

Hence, for `K=||C_A||_(1 to 1)`,

```text
dim_k T=||C_A g_T||_1 <= K ||g_T||_1.
```

This gives the second inequality in (1), after replacing `epsilon` by
`epsilon/K^2`.

Demonet--Iyama--Jasso prove that `B_T` is a brick,
`T(B_T)=Fac(T)`, and that `T |-> B_T` is injective on isomorphism classes
of indecomposable tau-rigid modules.  The minimal-counterexample reduction
in claim 7 says that `A` has only finitely many unfaithful bricks.  Since the
`B_T` are pairwise distinct, discarding finitely many more terms makes every
`B_T` faithful.  (Faithfulness does not follow formally from
`T(B_T)=Fac(T)`: modules annihilated by a non-idempotent ideal need not be
closed under extensions.)

## Minimum-rank images

Retain `d=dim_k T` and put `m=dim_k E_T`.  Let `s` be the minimum rank of a
nonzero element of the linear subspace

```text
E_T subset End_k(T) = Mat_(d x d)(k).
```

Deleting any fixed `s-1` columns defines an injective linear map from `E_T`
to `Mat_(d x (d-s+1))(k)`: an element in the kernel would have rank at most
`s-1`, contradicting the definition of `s`.  This elementary rank-metric
Singleton bound gives

```text
m <= d(d-s+1).
```

Since (1) gives `m>=c d^2`, it follows that

```text
s <= (1-c)d+1.                                           (6)
```

Choose `0 != f in E_T` of rank `s` and set `I_f=im f`.  If
`0 != h:I_f -> I_f` were not invertible, then the composite

```text
T --f--> I_f --h--> I_f --> T
```

would be a nonzero endomorphism of `T` of rank strictly below `s`.
Therefore `I_f` is a brick.  More generally, if `f,g` both have minimum
rank and `0 != h:I_f -> I_g`, the same composite has rank at least `s` and
at most `dim I_g=s`; hence `h` is an isomorphism.  The distinct minimum-rank
image types are therefore Hom-orthogonal in both directions.

For large `T`, (1) makes `E_T` non-division, so every minimum-rank `f` lies
in the radical of the local algebra `E_T` and is nilpotent.  If `f^2` were
nonzero, minimality would force `rank(f^2)=rank(f)`, so `f` would restrict
to an automorphism of `I_f`, contradicting nilpotence.  Thus `f^2=0`.
Equation (6) proves (3).

Finally, starting with any minimum-rank `f`, multiply it on the right by a
longest nonzero product of radical elements.  Rank cannot drop without
becoming zero, by the minimality of `rank f`.  The resulting endomorphism is
still of minimum rank and is annihilated on the right by `J=rad E_T`.
Consequently it kills `JT` and factors through the DIJ quotient:

```text
T -> B_T -> I_f -> T.
```

The middle map is epic.  If `B_T -> I_f` is not an isomorphism and there
were a nonzero map `I_f -> B_T`, their composite would be a nonzero
endomorphism of the brick `B_T`, hence an isomorphism.  This would split the
epimorphism and force it to be an isomorphism, a contradiction.  This proves
(4) and the reverse Hom-vanishing.

The precise literature inputs are:

- Mousavand--Paquette, *Geometric interactions between bricks and
  tau-rigidity*,
  arXiv:2311.14863v3, source lines 847--879 and 922--957;
- Mousavand--Paquette, *Brick infinite algebras admit infinitely many
  non-tau-rigid bricks*, arXiv:2606.27063v1, source lines 364--381;
- Demonet--Iyama--Jasso, *tau-tilting finite algebras, bricks and
  g-vectors*, arXiv:1503.00285v6, source lines 1010--1139.

## Why dense brick orbits do not already finish the argument

Brick-discreteness makes every brick orbit dense in its brick component,
but this does not make its minimal projective presentation a general point
of the entire presentation space `Hom(P_1,P_0)`.  In projective dimension
greater than one, the kernel and therefore the dimension vector of the
cokernel can jump between presentation strata.  Thus one cannot infer that
the g-vector of a dense non-tau-rigid brick is non-rigid.  The residual
counterexample has already excluded projective dimension at most one for
almost all of its bricks, exactly the range in which this shortcut would be
valid.

## Canonical implications

- A minimal Enomoto counterexample has a uniform quadratic lower bound on
  the endomorphism dimensions of its large indecomposable tau-rigid modules
  of projective dimension one.
- The associated left-finite DIJ bricks are faithful, pairwise distinct,
  but their dimensions are not presently controlled from below relative to
  those tau-rigid modules.
- Every large tau-rigid module also contains, and maps onto, a contracted
  brick of dimension at most `(1-c)dim T+1`; the minimum-image bricks for a
  fixed module form a semibrick and arise from square-zero endomorphisms.
- A minimum image can be chosen as a brick quotient of the DIJ brick
  `B_T`; unless the quotient is an isomorphism, there are no maps back from
  the contracted brick to `B_T`.
- A route through tau-convergence now has an exact remaining target: rule
  out quadratic local centralizers for faithful indecomposable partial
  tilting modules over a minimal brick-infinite algebra, or show that their
  contracted minimum-image bricks cannot remain in finitely many Hom-linked
  types as `T` varies.
