# Dimension descent for two-simple bicompact hearts

Date: 2026-09-08T12:51:18+09:00
Agent: codex
Status: proved/agent

## Result

Let T be a bicompact torsion class over a finite-dimensional algebra
over an algebraically closed field, with exactly two simple objects in
its HRS heart. At a mixed heart write these simples as U and D[-1],
where U is the upper module label and D the lower module label.

Choose the label B of smaller total module dimension s, with the
other label of dimension l. Suppose Filt_A(B) is functorially finite.
Let a be the B-filtration length of the approximation object used
to cross B. Then the neighboring bicompact heart has total underlying
simple-module dimension

    s + |l-a s|.                                            (1)

If a=0, the neighbor is an extreme heart and T is functorially finite.
If a>0 and a s<2l, (1) strictly decreases the total dimension. In
particular a<=2 suffices whenever a>0.

Consequently the greedy procedure terminates after finitely many
strict decreases, either proving functorial finiteness or encountering
a smaller label whose homogeneous category is not functorially finite,
or an approximation satisfying a s>=2l. The latter requires a>=3.
This is a stopping criterion and an obstruction reduction, not a
general proof of Asai's conjecture. It does not supply an algorithm
to decide the homogeneous category's functorial finiteness or a general
bound on its approximation coefficient.

## Covers preserve the generation question

Claim 93 constructs the neighboring heart whenever the crossed brick
has a functorially finite homogeneous category. The crossed simple S
is replaced by S[1] or S[-1]; each other new simple occurs in a triangle
with the old simple and an object in Filt(S). These triangles imply

    thick(old heart simples)=thick(new heart simples).       (2)

Indeed the crossed objects belong to each other's thick closure, and
then every other old and new simple does so by its defining triangle.
Both hearts are bicompact and have the same number of simples.
By Claim 4's canonical simple-minded criterion, (2) shows that
functorial finiteness is preserved in both directions along this move.

In a two-simple bicompact heart, if both simples are positive, its
lower semibrick is empty and T=0. If both are negative, its upper
semibrick is empty and T=mod A. Both are functorially finite. Thus
an unresolved state must have the mixed form U,D[-1].

## The exchange formula

Suppose first that the smaller label is D. In the notation of Claim
93, the universal-extension object W lies in Filt_A(D) and gives
the triangle

    W[-1] -> E -> U --f--> W.

Here E is the other new heart simple and a is the D-filtration length
of W. Every simple of an intermediate HRS heart is either a module or
a module shifted by -1. Hence f is monic or epic, and E is its
cokernel shifted by -1 or its kernel. The other new simple is D.
Taking total module dimensions yields (1).

If the smaller label is U, use the dual upper-cover construction.
It has an approximation W -> D with W in Filt_A(U), and the new
other label is its kernel or cokernel. This gives exactly the same
formula, with a the U-filtration length of W.

The new simple E is nonzero by Claim 93. If W=0, crossing D gives
the two positive simples D,U, while crossing U gives two negative
simples. Thus a=0 gives an extreme neighbor. Equation (2) then proves
that the starting class is functorially finite.

Set r=dim Hom_A(U,D). The approximation object is zero exactly when
r=0: Hom vanishing propagates through finite D- or U-filtrations,
and evaluation on the simple label gives the converse. If r>0, every
nonzero map U -> D is monic or epic by Claim 4. The two underlying
total dimensions cannot be equal: such a map would be an isomorphism,
contradicting Hom_A(D,U)=0. Thus a>0 implies s<l.

For positive s,l,a with a s<2l, one has |l-a s|<l. This proves the
strict descent. If a<=2, the inequality follows from s<l.

## Bounds on the coefficient

Let C_B=Filt_A(B) be functorially finite, and choose its intrinsic
indecomposable projective generator P_B and injective cogenerator I_B.
Write p_B and i_B for their C_B-lengths.

For a lower move at D, the representing property gives

    Hom_(C_D)(W,D)=Hom_A(U,D).

Thus the top of W consists of r copies of D. Its projective cover
gives a<=r p_D. Dually, for an upper move at U the socle of W has
r copies of U, giving a<=r i_U.

In particular, if the crossed label is rigid, then its homogeneous
category is semisimple and a=r. A procedure in which every chosen
smaller label is rigid and every corresponding r is at most two
must therefore terminate at an extreme heart. The same conclusion
holds if r<=1 and the relevant p_D or i_U is at most two.

These conditions concern every encountered state. They are not claimed
to persist automatically after a cover. Claim 106 shows why ambient
degree-two information can change the next cross-Hom dimension.

## A minimum-dimension obstruction

For a hypothetical non-functorially-finite two-simple bicompact class,
consider its component under finite paths of covers with functorially
finite homogeneous label categories. Equation (2) makes every class
in this component non-functorially-finite. Choose one with least total
underlying simple-module dimension, which exists by well-ordering.

If both its label categories are functorially finite, let a_D,a_U be
the coefficients of its lower and upper moves, and let d=dim D,
u=dim U. Neither coefficient is zero. Minimality and (1) force

    a_D d>=2u,       a_U u>=2d,       a_D a_U>=4.              (3)

If both labels are rigid, a_D=a_U=r. For r<=2, inequalities (3)
would force r=2 and d=u, already excluded. Hence r>=3. More
generally, a smaller-label homogeneous category that is not
functorially finite has self-Ext^1 dimension at least two by
Claims 100 and 102.

The greedy procedure produces the corresponding local obstruction
without finding a global minimum: starting with total dimension h,
there can be at most h-2 strict decreases, since every state still
has two nonzero underlying modules. It stops when the next label
category is not finite or when a s>=2l, unless it reaches an extreme
heart and proves the starting class functorially finite.

## Canonical implications

This gives a finite-dimensional-algebra test for the two-vertex
branching models of Claim 105. A model that continued to have rigid
canonical labels and cross-Hom dimension two along the greedy moves
could not produce an Asai counterexample. A surviving model must
leave that regime or fail the finite homogeneous-category condition.

The result concerns two heart simples, not all algebras with two
ordinary simples: the size of a hypothetical bicompact canonical pair
has not been assumed to equal the number of ordinary simples.
Neither the coefficient bound nor the needed closure under mutation
has been proved for general bicompact pairs. No computation or data
files were used.
