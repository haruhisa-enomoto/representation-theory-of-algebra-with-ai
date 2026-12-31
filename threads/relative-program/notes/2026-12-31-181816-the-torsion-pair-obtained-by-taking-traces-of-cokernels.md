# The torsion pair obtained by taking traces of cokernels

Date: 2026-12-31T18:18:16+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Suppose we have fixed two finite projective right modules P,Q
over a finite-dimensional algebra A over an algebraically closed
field k. Write

    f(X) : Hom(Qᵐ,X) → Hom(Pᵐ,X)

for precomposition with f:Pᵐ → Qᵐ, where we are free to choose m>0.
We want to prescribe that f(X) be injective, surjective or invertible
on various finite modules X. Here is a way to work directly with
these requests. We do not need a criterion testing dimensions on
all the submodules of X.

## 1. The trace of a cokernel

**Theorem.** For each finite X there is an f such that, writing
C=coker f and taking for L the smallest submodule of X with
Hom(C,X/L)=0, we have

    f(L) surjective,      f(X/L) injective.                        (1)

In fact a map of maximum rank on X has this property whenever
the rank divided by m is largest among all sizes. These sizes
include every sufficiently large m invertible in k. We can use
one f on any finite list of X.

To see why the maximum is attained, take m invertible in k.
The maximum rank at this size is divisible by m. Indeed use the
[two changes of basis](2026-12-31-181035-moving-several-blocks-together-and-splitting-all-their-quotients.md#why-we-use-two-scalars)
with just one block. Start with a map giving maximum rank and
vary it in s,t. The rank over k(s,t) stays the same by minors.
The image is preserved by the two semilinear changes of basis on
the Hom spaces, using the dual action on the copies. Their m-th
powers are one and their commutator is a primitive m-th root of
unity. On the determinant of the image the commutator must be
one by the lowest-term argument there. This proves divisibility.

Normalized ranks at these sizes are therefore bounded integers.
By repeating any given map and padding with zeroes one can
approximate its normalized rank at every sufficiently large
size. This gives both attainment and the assertion on sizes.
Maximum ranks for finitely many X at the same size are obtained
together by nonvanishing of minors.

Fix such an optimal f. Build L starting at zero, at each step
taking the inverse image of the sum of all images of C in the
current quotient. The process stops by finite length, giving
the stated smallest L.

For a direct proof that f(L) is onto put R₀=0 and

    Rᵢ₊₁ = {h:Qᵐ → X | hf belongs to the span of Rᵢ b
                         for b:Pᵐ → Qᵐ}.

The sum of images of Rᵢ is exactly the i-th submodule in the
construction of L. Indeed the span on the right is the space
of all maps into that submodule, by projectivity of Pᵐ.
Maps to a quotient lift by projectivity of Qᵐ.

Every map h b with h in Rᵢ belongs to im f(X). To see this,
express h as the last entry of a finite ordered list with
hⱼ f=Σ_{l<j} h_l b_{lj}. Such lists give all elements of Rᵢ by
recursion. Use the upper triangular block map with f on the diagonal
and −b_{lj} above it. Its evaluation has rank at least the sum
of the diagonal ranks, and equality holds by optimality. Thus
projection of its kernel to a shorter initial list is surjective.
Indeed the kernel for one extra entry can grow by at most
dim ker f(X), and it grows by exactly this amount. Append one
equation h′ f=h b to obtain the assertion.

Now for the final Rᵢ the span of h b is Hom(Pᵐ,L). Every member
is h′ f with h′ in Rᵢ₊₁ and therefore with image in L. This
proves (1).

## 2. Two torsion pairs

For the fixed terms let F be the class where injection is attainable
and T the class where surjection is attainable. These are torsion-free
and torsion respectively, by simultaneous attainment and the snake
lemma. For instance if a map gives injection or surjection, that
rank condition still holds at a maximum of normalized rank.
The class J=F ∩ T is wide. The torsion class U left orthogonal
to F is given by

    F = ⋃_f (coker f)^⊥,        U = ⋂_f Filt Fac(coker f),          (2)

where the perpendicular uses Hom and f ranges over all sizes.
Here Filt Fac means closure under quotients of finite sums and
extensions. The second equality follows from the first by taking
perpendiculars.

We have U ⊆ T by (1), since for X in U the quotient X/L must
vanish. Hence

    T = U ∗ J,

where ∗ puts the subobject first. Write tX for the U-part of X.
Then in (1) we actually have **L=tX**. The inclusion tX ⊆ L
follows from X/L in F. For the reverse inclusion let f also attain
injection on X/tX. This extra request is possible since tX is
defined independently of f. Then L ⊆ tX by minimality.

In fact this identification holds for every optimal f on X alone.
For one simultaneous choice as above we obtain the minimum
normalized kernel dimension

    κ(X) = dim Hom(Q,tX) − dim Hom(P,tX),

by (1). For any other optimal f, restriction to tX already
requires this much kernel by dimensions. Thus all kernel maps
have image in tX and f(tX) is onto. By the snake lemma f(X/tX)
is injective. This proves the assertion. Dually the minimum
normalized cokernel dimension γ(X) is

    γ(X) = dim Hom(P,X/tX) − dim Hom(Q,X/tX).

## 3. Varying the two projectives

Write a=[Q]−[P] in the split projective group and a(X) for the
difference dim Hom(Q,X)−dim Hom(P,X). Use subscripts a on the
above classes, t, κ and γ. Everything depends only on a.
Indeed adding a common summand does not change optimal kernel
or cokernel dimensions. At fixed size one may take a maximal
rank map with invertible diagonal block on the common summand
and then cancel. Scaling a by a positive integer scales both
optima by that integer, by taking common multiples. Thus
rational indices make sense by clearing denominators.

For fixed X, κₐ(X) and γₐ(X) are nonnegative, homogeneous and
subadditive in a, by using direct sums of maps. They therefore
extend continuously to real indices, by bounding differences
using the coordinate directions. Both are rational polyhedral
functions. Indeed we have

    κₐ(X) = a(tₐX),       γₐ(X) = −a(X/tₐX).                       (3)

Only finitely many ordinary composition vectors occur on the
right. A continuous function selecting from a finite set of
linear forms is linear in each chamber of their comparisons.
The zero regions giving the rank requests are thus closed
convex rational polyhedral cones. Only finitely many such
cones occur as X varies in bounded length.

For rational a we have

    X in Uₐ     iff     a is interior to the region for
                        surjection on X.                           (4)

Indeed a is strictly positive on nonzero objects of Uₐ by
(2)–(3). For X in Uₐ, if surjection failed arbitrarily close
to a, use (3) at nearby rational indices b. A nonzero quotient
X/t_b X then has negative value at b, impossible by the finite
list of its possible classes and positivity at a. Conversely,
surjection passes to quotients. If X/tₐX is nonzero it has
nonpositive value at a, so an arbitrarily small subtraction
of ordinary length precludes surjection on that quotient.
Dually the interior for injection gives Tₐ^⊥.

These arguments use only ordinary ranks on the fixed module
and its torsion decomposition. Once constructed, the same
classes also admit the usual numerical descriptions by signs
on submodules and quotients. The construction works without
invoking those descriptions.

## 4. Two consequences about inversion

Let D(X) be the cone for bijectivity on X. Suppose X in Jₐ
and take the direct sum B of the different simple factors of X
in Jₐ. The length here is bounded by ordinary length. Then

    D(B) is the smallest face of D(X) containing a,
    span D(B) is cut out by vanishing on the summands of B.        (5)

Indeed a submodule of X belongs to Jₐ precisely when its value
at a is zero. Any f giving bijectivity on X gives injection on
the submodule, and equality of dimensions is the remaining
condition. Thus for the submodules in a fixed composition series
in Jₐ, the equalities give a face of D(X). This face is D(B)
by exactness on the series. If a summand Z of B is simple in Jₐ
then for b close to a, t_b Z belongs to Jₐ. In fact
b(t_b Z)=κ_b(Z) tends to zero, and there are only finitely many
possible classes, forcing a(t_b Z)=0. If b(Z)=0 we get t_b Z=0
by simplicity and strict positivity on U_b. Thus Z belongs to J_b.
This proves both assertions since a relative neighbourhood in the
indicated span lies on the face.

The list of simple factors stays the same in the relative interior
of this face. Indeed each submodule of X inverting one such index
inverts all of them by the face argument. The same chains thus
work throughout. One may reason with rational points here, since
all cones are rational polyhedral. For sincere X the cone D(X) is
pointed, as is the cone for injection alone. Indeed if both a
and −a allow injection on X then on every term in a composition
series of X the dimensions agree. Hence a is zero on all simple
types. We use the identification with the full dual of the
composition lattice given by projective covers.

Suppose next Jₐ is itself a finite module category with its
simple classes independent in the ambient lattice. An internal
index b extends to the ambient lattice over the rationals.
If X belongs to Jₐ and inverts b internally then it inverts

    a+εb

externally for every sufficiently small positive rational ε.
This works uniformly for X of bounded length. Indeed again
L=t_{a+εb} X belongs to Jₐ, since (3), continuity and the
finite possible linear forms give the same argument uniformly.
It is an internal subobject of X, thus belongs to F_b internally.
If nonzero, its value at a+εb would be strictly positive by
construction, whereas a(L)=0 and b(L)≤0 by injection. Thus L=0
and (3) gives the conclusion.

## Canonical implications

[The choice of maps for the missing end](2026-12-31-180027-when-one-map-between-projectives-suffices-for-infinitely-many-modules.md)
can use these torsion pairs and ranks. No hypothesis of heredity
enters. The trace construction gives the actual maximizing
submodule for every optimally chosen map, including maps of
different sizes.
