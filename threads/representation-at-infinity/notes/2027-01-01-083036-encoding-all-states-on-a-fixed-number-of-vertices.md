# Encoding all states on a fixed number of vertices

Date: 2027-01-01T08:30:36+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use a finite directed graph G with possibly many states.
In right-module order write B_v for the finite-dimensional
split basic algebra at state v, and M_a for the finite
B_v–B_w-bimodule at a:v→w. All B_v come from a fixed list
of algebras B_i of finite global dimension. Products of
edges are derived tensors in traversal order. Define

    h(G)=sup {length of a path with nonzero product},

allowing length zero. Let L_i be the Loewy length of B_i,
n_i its number of simple types and g_i its global dimension.

**Proposition.** For any such G there is an ordinary
square-zero extension A on at most 4∑ n_i simple types
whose global dimension is finite iff h(G) is finite.
More precisely, with b=1+max g_i,

    h(G) ≤ gl.dim A ≤ h(G)+(1+h(G)) b.                           (1)

Its quiver is loopless if all the B_i are loopless.
Its Loewy length is at most 2+2 max L_i. When all edges
join distinct types i,j one needs only 2∑ n_i simples
and the Loewy bound can be replaced by the maximum of
the numbers L_i+1 and L_i+L_j+2 over the edge types.
The construction is effective in the input tables over
the prime field and the extra state labels are uniform
over all fields.

The device is a version of the Kronecker match in
[Tang, Part VII](https://hexagonmath.org/pdf/2612.00441v1#page=74)
and the [line calculation](2027-01-01-070056-quadratic-global-dimension-when-the-radical-cube-vanishes.md).
The labels below allow arbitrarily many states without
choosing scalars or field extensions.

## 1. Orthogonal labels

Let K be the two-arrow Kronecker algebra 0⇉1 with
arrows x,y in composition order. Index the states by
positive integers. Use the monic integral polynomials

    f₁=X,      f_{a+1}=1+X f₁ ⋯ f_a,

so any two different polynomials generate the unit
ideal over ℤ. Put V_a=k[X]/f_a and let T_a denote
multiplication by X in the power basis. On both vertices
use V_a with arrow maps 1,T_a to define a left
K-module E_a and a right K-module D_a, in the latter
case reversing the arrows.

Then

    D_a ⊗ᴸ_K E_b ≠ 0   iff a=b.                                   (2)

Indeed use the resolution of E_b obtained by mapping
Ke₁⊗V_b to Ke₀⊗V_b by y⊗1−x⊗T_b, with the specified
right multiplication on the projective. At vertex 1
this imposes exactly the graph relation and at vertex 0
there is no relation. After evaluation the differential
is multiplication by X−Y in k[X,Y]/(f_a(X),f_b(Y)).
Its cokernel is k[X]/(f_a,f_b), and the two spaces
have equal finite dimension. This proves (2), including
for labels that cease to be square-free on specialization.

## 2. Compression

If the same type can occur on both ends of an edge,
double the list of types and the state graph by a phase
in {0,1}, changing phase on each edge. Each old path
lifts on a choice of starting phase, so h(G) is unchanged.
From here suppose the ends are always of distinct types.
Include unused list entries if a constant total count
is desired.

Use as a single node algebra for each type

    R_i = B_i ⊗ K,

and for edge a:v→w of types i→j use the R_i–R_j
bimodule

    N_a = M_a ⊗ₖ (E_v ⊗ₖ D_w).

Take A to be the square-zero extension of the product
of the R_i by the direct sum of the N_a. Tensor powers
split over the walks on **types** with an actual edge
chosen for each step. Each such summand is the derived
product of the M_a tensored over the field with the
two outer label spaces and all the internal derived
products D_w⊗ᴸ_K E_u. This follows by external tensor
products of projective resolutions or the bar resolution.
It holds with the actions on the outer factors retained.
Thus (2) kills precisely the spurious joins, with no
additional zeros for true paths by Künneth.

The [square-zero path estimate](2027-01-01-071604-finite-global-dimension-beyond-every-fixed-tower-of-exponentials.md#1-a-path-rule-for-square-zero-extensions)
gives (1), using opposites if needed. The simples of R_i
are the tensor products of the two lists of simples
because the sum of the two radical ideals is nilpotent
with split semisimple quotient. Tensoring resolutions
gives global dimension at most g_i+1. The same radical
description gives Loewy length at most L_i+1. Its arrow
spaces consist of the arrows in the individual factors
at the other vertices. Since the new summands join
distinct types they create no loops. Any nonzero product
of radical elements uses at most one new summand, with
at most L_i and L_j old factors to its two sides, which
gives both asserted bounds.

## 3. Smaller integral labels

For polynomial size take f_i=1+X+⋯+X^{p_i−1} for
distinct successive primes p_i. In any field a common
root of two such polynomials would have to be 1, since
its multiplicative order divides both primes. At 1
the polynomials take the values p_i and p_j, which
cannot vanish simultaneously. Thus (2) is unchanged.
The ith prime is of polynomial size in i. Even the
elementary bound from the central binomial coefficient
suffices. Each prime ≤2m contributes at most 2m to
the product for (2m choose m), since its valuation
is a sum of at most ⌊log_p(2m)⌋ terms each zero or one.
With π(x) counting primes this gives

    4^m/(2m+1) ≤ (2m choose m) ≤ (2m)^{π(2m)},

so m=i² suffices for all large i. In particular the added
factor in total bimodule dimension can be taken polynomial
in the number of states even for all characteristics
simultaneously.
