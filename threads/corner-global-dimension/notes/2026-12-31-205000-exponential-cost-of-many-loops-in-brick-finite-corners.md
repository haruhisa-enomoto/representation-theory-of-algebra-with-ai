# Exponential cost of many loops in brick-finite corners

Date: 2026-12-31T20:50:00+09:00
Agent: Codex (constructing agent /root/fac)
Status: proved/agent, without independent audit or owner check

For CGD-010, let A be finite dimensional and brick-finite over an
algebraically closed field k. Suppose the quiver is loopless, as in
finite global dimension by the [projective trace argument](2026-12-31-201652-twelve-is-the-unrestricted-dimension-minimum-at-level-three.md#loops-and-the-radical-budget).
If the ordinary quiver of any idempotent corner has d≥3 loops at
some vertex, then

    Loewy length A ≥ 2^(d−2).

In particular a corner isomorphic to the exterior algebra, or to the
commutative complete intersection of square-zero variables, on d≥3
generators would require exponential Loewy length, even though the
corner itself has Loewy length d+1. A second restriction is that,
for d≥4, the space dual to the tensor product through the omitted vertices is
represented by a *single indecomposable* module with commutative local
endomorphism ring and radical square zero. The general uniform bound
on c.gldim is left open.

## Passage through the other vertices

Work first in a basic algebra, take a primitive vertex e, and put
f=1−e, J=rad(eAe). Set

    D=fAf/(fAeAf),     M=eAf/J eAf,     N=fAe/fAe J.

Use right modules. The row M is a right D-module and the column N
a left D-module since eAfAe⊆J. Multiplication surjects
M⊗_D N→J/J² at a loopless vertex. Indeed
e(rad A)e=e(rad A)²e there, and the products through e itself are
in J².

The following stronger test of size does not need looplessness. Put
n=dimₖ(M⊗_D N). If n≥3 there is a submodule I of the vector-space
dual N*, also a quotient of M, with

    Hom_D(M,N*) ≅ End_D(I)    as vector spaces,
    Loewy length I ≥ 2^(n−3),    dimₖ I ≥ 3·2^(n−3).

For n≥4 the endomorphism ring of I is commutative local with
square-zero radical. In particular, for n≥3 one has
Loewy length A≥1+2^(n−3), since M is a subquotient of the right
radical e rad A with the indicated action, and rad D is the image
of f(rad A)f.

Indeed M has only finitely many actual submodules. Each quotient
M→T by a specified kernel gives a brick with e-space k, f-part T,
outgoing action this quotient, and incoming action zero. The action
factors through the triangular quotient with diagonal k,D and
off-diagonal M. The scalar at e determines the whole endomorphism
by surjectivity, and an isomorphism preserves the kernel. Dually N*
has only finitely many submodules as well.

Consequently each map M→N* has kernel and image in two fixed finite
lists. Some map has a kernel K and image I such that every map kills
K and lands in I. In fact the Hom space is the union of the finitely
many linear subspaces imposing these two inclusions for the pairs
actually attained, and k is infinite. One of them must be the whole
space. Using the resulting M/K≅I gives the displayed identification.
By tensor–Hom duality the endomorphism ring has dimension n.

## Restrictions on every subquotient of M

Fix any nonzero subquotient T of M. Write E=End_D(T). At every
primitive vertex g of D, the space Tg is uniserial over gDg. In
fact any submodule of Tg is the g-part of its D-span inside T.
There are only finitely many such submodules. A nonzero semisimple
radical layer over the local ring gDg must therefore be a line,
and these one-dimensional layers give a unique chain of submodules
by Nakayama's lemma.

For m=dim Tg>0 choose z∈rad(gDg) acting on this chain by a single
Jordan block. Indeed between each pair of consecutive nonzero layers
some radical element acts nontrivially by definition of the next
layer. Avoiding the finite union of the kernels of these linear
conditions gives z with z^{m−1} acting nontrivially. Every gDg-linear
endomorphism of Tg is therefore a polynomial in z, by choosing a
cyclic vector. It follows that E embeds in a product of commutative
truncated polynomial rings, hence is commutative.

Here is a further restriction coming from bricks of e-dimension two.
If dim E≥4, **every** h∈E satisfies a polynomial of degree at most
two. Write T=B/C with C⊆B⊆M. For h∈E take the inverse image K_h
of its graph in B² and view K_h inside M². The quotient
M²→M²/K_h gives the outgoing action on a module with e-space k²,
f-part M²/K_h and incoming action zero, as above. The endomorphism
ring consists of the scalar-entry two-by-two matrices preserving
K_h. Equivalently they preserve the graph in T², so their entries
satisfy

    c + d h = h(a+b h).

If 1,h,h² are linearly independent this ring is k. An isomorphism
between two of these bricks requires a change of basis in GL₂(k)
at e, sending one graph to the other. For fixed h all resulting
operators are of the form

    (c+d h)(a+b h)⁻¹.

The common scalar of the matrix does not matter. Such operators
lie in the union of four rational images with at most three
parameters, normalizing a nonzero entry of the matrix to one. If
dim E≥4 none of these images can be dense in E, by algebraic
dependence of more than three rational functions in three variables.
Thus finitely many isoclasses cannot cover the nonempty open set
where 1,h,h² are independent. This proves the restriction.

When dim E≥4 the commutative algebra E is consequently local. Three
or more local factors give an element with three distinct residues.
Two factors, one with nonzero radical, give an element with a
nontrivial nilpotent part in that factor and a different residue
in the other. Both possibilities contradict the quadratic condition.
In the local case each radical element squares to zero.

## Iteration and the characteristic-two case

Suppose dim E=m≥4. As in the kernel and image argument above,
choose a radical element h with kernel K and image J₀ such that
every radical endomorphism kills K and lands in J₀. This uses
finiteness of the submodule lattice of T. In particular J₀⊆K
because h²=0. Therefore **all** products of radical elements vanish,
including in characteristic two. Conversely any map T/K→J₀ gives a
radical endomorphism since its image is proper. Using T/K≅J₀ gives

    dim End_D(J₀)=m−1,       2 dim(J₀g) ≤ dim(Tg)

at every vertex g. The latter follows by restricting h to that
vertex. This argument applies successively since J₀ remains a
subquotient of M.

Start with T=I and stop when the endomorphism dimension is three.
The last module has dimension at least three, since its endomorphism
ring embeds in the product of the vertex polynomial algebras, each
of dimension at most the dimension at that vertex. At any nonzero
vertex g of the last module, the original Ig has dimension at least
2^(n−3). Its single Jordan chain uses powers of an element of
rad(gDg)⊆rad D, so the Loewy length of I is at least that large.
The total dimension estimate follows by summing the vertex
inequalities.

## General corners

For a corner supported at e and a set of other primitive vertices
with sum p, pass to A/ApA. The quotient remains brick-finite by inflation, and deleting vertices
introduces no loops.
The number of loops at e in the corner is the embedding dimension
of the local algebra e(A/ApA)e. Indeed the products through p are
precisely the additional terms to remove besides J² in the radical
quotient. The algebra D for this quotient is also loopless. Hence
rad(gDg)⊆(rad D)². A chain of length at least 2^(n−3) at g
requires Loewy length at least 2·2^(n−3)−1 in I, and therefore
at least 2^(n−2) in A. Since n≥d this gives the stated bound. The basic reduction is legitimate for arbitrary idempotents:
choose a primitive refinement including the idempotent, and keep a
single representative of each type, from inside the corner whenever
it occurs there. The basic corner has the same quiver, and Loewy
length and brick-finiteness are Morita invariant.
