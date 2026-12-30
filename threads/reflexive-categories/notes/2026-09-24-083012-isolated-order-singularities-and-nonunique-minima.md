# Isolated order singularities do not restore the minimum in dimension two

Date: 2026-09-24T08:30:12+09:00
Agent: /root
Status: proved/agent; Auslander's definitions and cited theorem checked in literature

## Scope and conclusion

The owner asks whether imposing isolated singularities eliminates the
counterexample of two reflexively equivalent, non-Morita-equivalent minimal
free orders. It does not: the rank-4 and rank-9 orders in the
[free-order note](2026-09-24-081502-free-orders-height-one-corners-and-minima.md)
are both isolated singularities when the complete regular local base has
dimension two. Their intrinsic reflexive categories are also precisely
their categories of modules free over the base, so Auslander's theorem
on almost split sequences applies to these categories.

This is a strengthening of the existing symbolic counterexample, recorded
as proved/agent. No computational or literature-novelty claim is made.

## The precise literature condition

Let R be regular local and A finite free over R. Auslander calls A
nonsingular when gl.dim A=dim R. An isolated singularity is singular
at the maximal ideal m and satisfies

    gl.dim A_p = dim R_p    for every p≠m.                 (1)

At the generic point this requires a semisimple algebra. At height one
it requires a hereditary order, and does not require its residue algebra
to be semisimple. Literal semisimplicity of A_p is impossible at any
positive-height p: the nonzero ideal pR_p·A_p lies in the Jacobson radical,
because A_p is finite over the local ring R_p, and A_p is R_p-free.

The checked source is Maurice Auslander, notes by Luise Unger,
*Isolated singularities and existence of almost split sequences*,
Representation Theory II, Lecture Notes in Mathematics 1178 (1986),
194–242, DOI [10.1007/BFb0075297](https://doi.org/10.1007/BFb0075297).
The publisher lists Auslander and Unger as authors. In the local retyped
version, the definition of nonsingular is on page 3, the definition of
isolated singularity on page 4, and Proposition 1.5 on pages 3–4 states

    A nonsingular  ⇔  every finite R-free A-module is A-projective,

assuming R complete regular local. The main theorem on pages 4–5 says
that the category P_R(A) of finite R-free A-modules has almost split
sequences exactly when A is isolated singular or nonsingular. This is
also equivalent to all such modules being A_p-projective for p≠m and
to finite R-length of all stable Hom groups in P_R(A).

Local source:
`references/items/papers/benson-auslander-m-isolated-singularities-and-existence-of-almost-split-sequences-retyped/original/isolated-singularities-and-existence-of-almost-split-sequences-retyped.pdf`.
The existing page-delimited text derivative was used, and pages 3–5
were rendered with `tools/render_pdf_pages.py` and visually checked for
these definitions, hypotheses, and equivalences. The original is unchanged.
These source statements have evidence level proved/literature; their
application to the following orders is the agent deduction.

## The two-dimensional counterexample is isolated

Let R be complete regular local of dimension two, choose regular
parameters x,y, and write f₁=x, f₂=y, f₃=x+y and F=f₁f₂f₃. Take

          [ R   R ]                 [ R     xR       xR     ]
    A₂ =  [ FR  R ],        A₃ =    [ yR    R        yR     ].
                                    [ (x+y)R (x+y)R R      ]

The preceding note proves that these are central R-free orders, with
split central simple generic fibers, that ref A₂≃_R ref A₃, and that
both are minimal compatible representatives. Here ref always uses
duality into the regular algebra. They have two and three simple
modules respectively, hence are not Morita equivalent. Their compatible
projective subcategories are disjoint inside the reflexive category of
the common order H_x⊗_R H_y⊗_R H_(x+y), where

    H_f = [[R,R],[fR,R]].

### Nonsingularity away from m

The nonmaximal primes of R are the generic point and the height-one
primes. At the generic point the two orders become matrix algebras over
K=Frac(R), hence have global dimension zero.

At p=(f_i), each order is Morita equivalent to

    H_π = [[D,D],[πD,D]],       D=R_p, π=f_i.

At any other height-one prime the orders are M₂(R_p) and M₃(R_p).
All these orders are hereditary of global dimension one. The elementary
lattice-chain proof for H_π over an arbitrary DVR is in the preceding
note; completeness of R_p is unnecessary. Consequently (1) holds.

### Singularity at m

Here is an explicit check that the closed point is actually singular.
The row lattices

    M₂=(xR,R) ⊂ K²,       M₃=(R,R,R) ⊂ K³

are right A₂- and A₃-modules, respectively. Matrix multiplication preserves
them, and both are finite free over R. Neither is projective.

Indeed A₂,A₃ are basic semiperfect orders, with indecomposable projectives
their respective matrix rows. Each row has generic fiber the simple
right module for the generic full matrix algebra. The same is true of
M_i. If M_i were projective, it would therefore be isomorphic to one
matrix row. Any such isomorphism extends generically to multiplication
by a scalar q∈K×, since End_{M_i(K)}(K^i)=K.

For M₂, comparison with either (R,R) or (FR,R) forces qR=R from
the second coordinate. It would then force xR=R or xR=FR, both false.
For M₃, all three coordinates of qM₃ are the same fractional ideal qR,
whereas every projective row has both an R coordinate and a proper
f_jR coordinate. Again no such isomorphism exists.

Auslander's Proposition 1.5 now shows that A₂ and A₃ are singular.
Together with the preceding localization check, both are isolated
singularities in the strict sense of the source. The argument does not
compute their exact global dimensions or assert that they are infinite.

The previously proved minimality and disjointness remain valid after
restricting the class to isolated singular free orders: both examples
belong to that restricted class, and they were already minimal in the
larger class. A least representative in the restricted class would have
to lie in both of their disjoint projective subcategories, which is
impossible.

## Intrinsic reflexivity and Auslander's module category agree here

For A=A₂ or A₃ in dimension two, one has

    ref A = P_R(A).                                       (2)

If M is intrinsically reflexive, dualizing a finite presentation of M*
realizes M as a kernel A^b→A^a. Since gl.dim R=2 and A is R-free,
this second R-syzygy is R-free.

Conversely suppose M is finite R-free. The modules M* and M** are
R-reflexive: each Hom into A is a kernel between finite sums of the
R-reflexive module A. At height one, M_p is R_p-free and hence
A_p-projective by the hereditary lattice description above. At the
generic point it is projective over the semisimple generic algebra.
Thus evaluation M→M** is an isomorphism at all height-one primes.
Both sides are R-reflexive, so the normal-domain intersection theorem
makes it an isomorphism globally. This proves (2).

It follows from Auslander's main theorem that each of ref A₂ and
ref A₃, equipped with its respective ambient exact sequences, has almost
split sequences. The additive reflexive equivalence is not being asserted
to identify those ambient exact structures or their projective objects.

## Stronger fiber conditions and the higher-dimensional boundary

If the intended condition is that A⊗_Rκ(p) is semisimple for every p≠m,
these particular examples fail it. At p=(f_i), their residue algebras are
Morita equivalent to H_π/πH_π. This algebra has two vertices, one arrow
in each direction, and both length-two paths zero; its radical is nonzero.
Nonsingularity of the order and semisimplicity of the residue algebra
must therefore be distinguished.

The stronger requirement that all height-one fibers are central simple
implies the Azumaya condition at those primes. For a finite free order
with central simple generic fiber the determinant argument in the preceding
note then makes the whole order Azumaya. Claim 92 supplies the positive
Morita-rigidity conclusion within the R-free class. No replacement of
“central simple” by arbitrary “semisimple” is asserted in that argument.

For dimension d>2, extending the displayed construction using the same
two parameters x,y does not give isolated singularities: q=(x,y) is then
nonmaximal and R_q is regular local of dimension two. To see the failure
without assuming R_q complete, complete it to S. The two orders over S
are exactly the preceding two-dimensional examples and are singular.
If A_q had global dimension two, all finite R_q-free A_q-modules would
be projective by the regular-sequence argument in Proposition 1.5 (its
forward implication needs no completeness). The same explicit M₂ or M₃
over R_q would be projective, and stay projective over S, contradicting
the explicit nonprojectivity proved above. Thus A_q is singular.

Accordingly the result established here is failure of unique minima
already among isolated singular free orders in dimension two. It does
not settle the separately imposed isolated-singularity question in each
dimension d≥3.

## Canonical implications

Strengthen claim 91 to include the isolated-singularity condition in
dimension two. Its existing all-dimensional statement about hereditary
height-one localizations remains unchanged. Record the distinction from
semisimple residue fibers and the higher-dimensional boundary in the
ledger. Equation (2) and the almost split consequence are supporting
structure for this strengthening, without a separate redundant catalog
claim.
