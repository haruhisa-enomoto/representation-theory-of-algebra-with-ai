# Mesh additivity does not bound orbit growth

Date: 2026-09-13T21:57:24+09:00
Agent: /root

Evidence status: proved/agent for the numerical construction below.
No module-category realization is asserted.

FDA23-061 asks whether an actual indecomposable module with exponential
Auslander–Reiten orbit growth forces its algebra to be wild. One possible
positive route would try to deduce subexponential growth from mesh
additivity, an infinite-line tree class, bounded neighboring length ratios,
and finiteness of the vertices of each bounded length. Those numerical
conditions alone are insufficient.

## Construction and proof

Let Q have vertices (n,j) in Z², translation τ(n,j)=(n−1,j), and arrows

    (n,j−1) → (n,j),       (n−1,j+1) → (n,j).

This is the repetition quiver of the consistently oriented doubly infinite
line A∞∞. Every vertex has two predecessors, and translation carries
each arrow y→x to an arrow τx→y. Thus a numerical length function obeys
the mesh identity precisely when

    f(n,j)+f(n−1,j)=f(n,j−1)+f(n−1,j+1).

For arbitrary functions a,b: Z→Z, the function f(n,j)=a(n)+b(n+j)
satisfies this identity: both sides equal

    a(n)+a(n−1)+b(n+j)+b(n+j−1).

Take a(t)=b(t)=2^|t|. The resulting positive integral function has all
the following properties.

1. **Finite bounded-length sets.** If f(n,j)≤B, both |n| and |n+j|
   are at most floor(log₂ B). Since (n,j)↦(n,n+j) is a bijection of Z²,
   there are at most (2 floor(log₂ B)+1)² such vertices for B≥2.
   There are none for B<2.
2. **Uniformly bounded local ratios.** On either kind of arrow one of
   the two summands is unchanged and the other changes by a factor of
   two or one half. Consequently 1/2≤f(y)/f(x)≤2 for adjacent vertices.
   Translation changes each summand by a factor of two or one half,
   so 1/2≤f(τx)/f(x)≤2 as well.
3. **Actual exponential limits in both directions.** At a fixed vertex
   (n,j), for all sufficiently large positive m,

       f(τ^m(n,j)) = 2^m(2^(−n)+2^(−n−j)),
       f(τ^(−m)(n,j)) = 2^m(2^n+2^(n+j)).

   Thus both m-th-root limits exist and equal 2.

The construction meets the mesh identity exactly, not merely an
inequality. Its bounded-length finiteness is stronger than the absence
of an infinite bounded-length τ-orbit. Nevertheless every τ-orbit
has exponential numerical growth.

## What remains missing

This is a positive function on an abstract stable translation quiver.
It is not an algebra, a collection of modules, or a counterexample to
FDA23-061. A proof for tame algebras must use constraints beyond the
numerical properties just listed. Conversely, a counterexample must
realize actual module lengths and establish tameness; the construction
does neither.

A related literature check confirms the direction of a potential
spectral argument. Rolf Farnsteiner, *Stable representation quivers:
Growth numbers and Zhang's theorem*, lecture dated January 18, 2006,
[pp. 1–3](https://www.math.uni-bielefeld.de/~sek/select/RF9.pdf), defines
growth numbers by limsup and explains a lower bound from the tree's
Coxeter spectral radius. The resulting small-growth theorem restricts
the tree class. It does not supply an upper growth bound from an
infinite-line tree class, and its direction cannot be reversed to
settle FDA23-061. This contextual source is not a dependency of the
elementary construction above.

## Canonical implications

The purely numerical mesh route is excluded in its stated scope.
FDA23-061 remains unresolved. This is the second substantive turn on
the target; no full candidate proof or counterexample is available.
The next turn must perform the mandated review, with no extension
based only on further subclass results or abstract numerical models.
