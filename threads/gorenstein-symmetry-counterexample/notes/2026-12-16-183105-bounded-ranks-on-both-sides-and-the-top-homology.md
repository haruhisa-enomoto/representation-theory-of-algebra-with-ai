# Bounded ranks on both sides and where the top homology can live

Date: 2026-12-16T18:31:05+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [equivariant correspondences](2026-12-16-174806-correspondences-and-matrix-product-operators-on-closed-paths.md) over a split basic
finite-dimensional directed A with a right projective substitution
C of strictly positive multiplicity T and Perron eigenvalue λ>1.
Let E be the predecessor algebra, D the scalar path matrices,
R=Eᵉ, J=rad E. Use the same construction also for any fixed
positive power, which does not change D or E.

**Theorem.** For any such correspondence M and z∈M the following
are equivalent.

1. E z has finite length as a left module.
2. z E has finite length on the right.
3. Either of these conditions with D in place of E holds.
4. The scalar matrices in the expansions of z have bounded
   ordinary ranks, as specified in §1.

These elements form a return-invariant subbimodule. In particular

    I(E) = {x∈E : E x has finite length}

is a two-sided ideal contained in J. In the original five levels
it is nonzero. Moreover

    I(Eᵉ)=I(E)⊗ₖ I(E)ᵒᵖ.                                               (1)

For **every periodic partial diagonal** P over E, identify its
top projective with a summand of R^b. Then

    H₃ P ⊂ (I(E)⊗ₖ I(E)ᵒᵖ)^b.                                         (2)

In particular if the predecessor ring has zero radical the top
homology is forced to vanish. All elements of H₃ P generate
finite-length modules on each side. Over an algebraically closed
field each of its simple E-bimodule factors is an exterior product
of a periodic left simple and a periodic right simple. The last
assertion holds more generally for all correspondences satisfying
1 everywhere.

## 1. The two sides of a matrix

Write A_s=End_{right A}(C^s) and D_s for its scalar subalgebra.
Use a finite system U→C⊗_A U⊗_A Q presenting M, with Q the
right-module dual. We may assume this map is injective by
[normalization](2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md#1-a-finite-model-for-unrestricted-maps).
Write W_{s,i} for the space on paths of length s ending at i
in prefix order. M is the union of its spaces

    M_s = ⊕_{i,j} Homₖ(W_{s,j},W_{s,i}) ⊗ₖ e_i U e_j

with the two actions of A_s. For a basis of every e_i U e_j
write Z_{ijv} for the scalar matrices of z at this stage.
Set b_s(z)=∑_{i,j,v} rank Z_{ijv}, putting d=dimₖ U. For z≠0
one has

    length_{A_s}(A_s z) ≤ d b_s(z),
    b_s(z) ≤ d³ length_E(E z).                                        (3)

The second inequality also holds on restricting to D, with
length_D(D z) on the right, interpreted as infinite when necessary.
The two reversed inequalities with the actions on the right
instead hold by transposition.

Indeed for the first bound the total space of row vectors
in the W_{s,j}^* spanned by the rows of all Z_{ijv} has
dimension at most b_s(z). Multiplication on the left only
combines rows and acts on U. Cut to one row at every last
label, the Morita equivalence from A_s to A. The dimension
after cutting is at most d times the bound for the row space,
and this dimension is the module length. The same argument
works for D_s.

For the second bound choose one coordinate matrix of rank
q≥b_s(z)/d. At its output label take the space of all linear
combinations of the **whole** rows of z, keeping all coefficient
and input indices. Its dimension is at least q. Each row has a
support space in ⊕_j W_{s,j}^*, spanned label by label by its
at most d component rows. Choose nonzero whole rows successively
with these support spaces in direct sum. After h choices, to
choose the next it suffices to kill the projections of all its
components onto the sum of the previous supports, using any
labelwise complements. This imposes at most h d² linear equations.
Thus one can choose at least q/d² such rows.

Use left scalar matrix units to realize each chosen row alone
at a fixed output position. The resulting elements are nonzero
in M by injectivity of the model. There are pairwise orthogonal
right idempotents in D_s fixing them separately and killing the
others, by the direct sum of the supports. Hence their cyclic
left modules over E are in direct sum. The same is true over D.
This proves (3).

When the b_s are bounded, any finite strict chain in E z has
witnesses in some A_s z, so the first inequality bounds its
length. The same holds over D and on the right. This proves
the equivalences. The condition is independent of all choices
including the basis and the chosen finite system.

The elements satisfying 1 form a subbimodule by additivity of
length on finite sums and by taking images under multiplication
on the right. Translating a bimodule by an invertible Morita
bimodule on the left and its inverse on the right preserves
the property of holding everywhere. Indeed the left tensor
preserves finite length, and fixing a vector of the right factor
gives left-linear maps from the translated left modules. Each
tensor uses only finitely many vectors. Applying the inverse
translation too proves return invariance of the largest such
subbimodule.

## 2. The regular module and a tensor product

Use M=E and U=A/ker(A→E). The images of A_s in E have precisely
these reduced coefficients by [the rectangular description](2026-12-16-164741-a-tensor-nilpotent-extension-of-the-scalar-graph-and-its-successive-quotients.md#1-why-tensors-stop).
A nonzero scalar entry at any stage forces unbounded b_s. Cut
to its scalar corner by matrix units. Its later matrices repeat
the identity on all continuations, whose number is unbounded.
The condition of §1 is preserved by these cuts. Thus I(E) is
contained in J by [the radical calculation](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#2-the-scalar-matrices-and-the-nilpotent-ideal).

In the original five levels the same calculation gives a nonzero
path combination l with

    F(l) = l[b_L] + q_α[y],              F(q_α)=α[x],      F(α)=0.

Here α is an unused step arrow. Brackets denote a single prescribed
matrix entry. The last two coefficients q_α,α vanish in U, whereas
l survives by following its first indicated copy forever. In U
there is therefore just one entry at each subsequent stage.
This proves l∈I(E).

For (1) use the identical matrix test on the pair system Aᵉ.
Its surviving coefficient space for the regular module is
U⊗Uᵒᵖ. Indeed the system is the diagonal cofinal subsystem of
the two independent systems and tensor over k is exact. A pure
tensor of two elements of bounded ranks again has bounded ranks
by the Kronecker product formula. For the converse write a nonzero
element as ∑_{i=1}^h x_i⊗y_iᵒᵖ with both families linearly
independent. At each sufficiently late stage the y_i are still
independent. Choose h individual scalar entries, allowing the
choice of coefficient index, giving an invertible h by h matrix
on this family. Slicing the tensor at these entries gives linear
combinations of the x_i whose individual coordinate ranks are
bounded by the original bound. Each slice is a submatrix of an
expanded coefficient matrix. Solving using the invertible matrix
bounds the coordinate ranks of each x_i by h times that bound.
Interchange the roles to get the bound on y_i. This proves (1).

Now H₃ P has finite length over R by [finite length with the
return forgotten](2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md). The left R-module generated by
any of its vectors in R^b therefore has finite length, as does
each of its coordinate projections. Apply (1) to obtain (2).
This proof also works for any finite-length submodule of a
finite projective R-module.

## 3. The simple factors

Suppose the ground field is algebraically closed and all elements
of M satisfy 1. This property passes to subquotients. We first
explain why the left simple factors encountered have scalar
endomorphisms, despite the infinite-dimensional ring. On a cyclic
E z, the lengths of A_s z are bounded by (3). On a subquotient
of E z the images of the intersections of the submodule with
A_s z have this same bound. For a nonzero simple subquotient L
pick a generator u. Any finite independent family of endomorphisms
has its values on u in such an image at a common large stage.
The restrictions to A_s u are independent, with source and target
of bounded A_s-length. By Morita equivalence their space of maps
has dimension bounded by the square of that bound. Thus the
division algebra of endomorphisms is finite-dimensional, hence k.
The argument applies also to a simple submodule of a bimodule
subquotient by lifting its generating vector to M.

Let N be a simple E-bimodule factor of M. Take a simple left
submodule L of N inside a nonzero cyclic left module. Put
T′=Hom_E(L,N) with right action by postcomposition. The evaluation

    L ⊗ₖ T′ → N

is injective since a finite independent set of maps from a simple
with scalar endomorphisms embeds the sum of its copies. It is onto
by bimodule simplicity. The same simplicity forces T′ simple on
the right. There are only finitely many isomorphism classes of
bimodule factors of M because it has finite length over Eᵉ.
The return permutes them, so some power fixes N. Restricting
to the left and then to the right shows the respective translates
of L and T′ are isomorphic to themselves after that power, since
the restrictions of the product are sums of copies of just these
simples. This proves the assertion including periodicity. By
[generation after forgetting the return](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md#1-generation-after-forgetting-the-return),
the simples with such returns have finite one-sided presentations
in the sense of finite coaction systems.
