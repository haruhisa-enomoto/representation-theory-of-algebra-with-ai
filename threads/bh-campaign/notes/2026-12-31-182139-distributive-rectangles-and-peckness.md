# Distributive quotient lattices are Peck

Date: 2026-12-31T18:21:39+09:00

Agent: Codex /root/fac (constructing agent)
Status: proved/agent, without independent audit or owner check.

## Scope and source distinctions

For a finite-dimensional algebra \(A\) over an algebraically closed field,
suppose the lattice \(L_Q(A)\) of additive quotient-closed subcategories of
finite-dimensional right modules is distributive. It is a product of
rectangular Young lattices. It is Peck, and its polynomial is a product
of Gaussian binomials, hence a cyclotomic product.

The rectangle identification is already available by dualizing Gottwald's
colocal-type theorem in [The Lattice of Subobject Closed Subcategories and Colocal Type](https://arxiv.org/abs/1710.06027v3), `arxiv-source.tex` lines
328–340, 1764–1772, 1828–1834 and 1862–1915. Vector-space duality
takes simple tops to simple socles, exchanges quotient and submodule
closure over the opposite algebra, and preserves inclusion and size.
See the exact source locations and grading convention
in [the incidence-op record, Section 1](../../incidence-op/notes/2026-07-12-1530-codex-bruhat-ringel-literature-boundary.md).
The hypothesis for that step is that every indecomposable has simple top.
The implication from distributivity in this field scope comes from
Campanini, Fedele and Yıldırım, *Lattices of pretorsion classes*,
`references/items/arxiv/2511.19223v1/source/CampaniniFedeleYildirim.tex`.
Lines 118, 410–431 give the ground field, right modules, quotient closure
and inclusion order, and lines 1249–1256 (`prop_iff_unique_max`) give the
equivalence. A unique maximal submodule is equivalent to a simple top.

We include a direct verification of the rectangle step from the same
authors' quiver criterion. The proof therefore does not depend on
reconstructing the old Gottwald source directory. The strong Sperner
argument below uses explicit linear maps.

## The rectangles

Pass to a Morita-equivalent basic bound quiver algebra \(kQ/I\), preserving
all the stated data. By `thm_classification_distributive`, lines 712–714
of the cited source, each vertex has at most one entering and at most two
leaving arrows, and each arrow has at most one nonzero continuation by
one arrow. Use travel order for products.

Nonzero paths give a basis. Indeed in any dependence between distinct paths
with fixed endpoints, all longer terms end in the unique shortest path
because there is at most one entering arrow. After factoring that path on
the right its left factor is a unit in the initial vertex corner, a
contradiction. Thus the radical of the indecomposable projective \(P_x\)
at \(x\) consists of two path chains
\(p_1,\ldots,p_a\) and \(u_1,\ldots,u_b\), indexed by length and starting
with the two possible first arrows. Allow empty chains. Each chain spans
a uniserial submodule, since its successive radical layers are simple.

Every indecomposable with top \(S_x\) is a quotient by a submodule of this
radical. We claim that the kernels, up to automorphism of \(P_x\), are
exactly the sums of the two tails after positions \(i,j\), for
\(0\le i\le a,\ 0\le j\le b\). For one chain this is immediate. For two
chains with disjoint vertex supports it follows by vertex projection.

If the chains meet, one of the two paths to a common endpoint is a proper
suffix of the other. Interchange the chains so that the longer path is
\(zu_j\) for a positive return path \(z\) from \(x\) to itself starting
with \(p_1\). All return paths are powers of the shortest one, by removing
successive suffixes. There is just one nonzero positive return path since
the final arrow of \(z\) continues by \(u_1\), so it cannot continue by
\(p_1\). In particular \(z^2=0\), \(zp_1=0\), and every overlap has form
\(p_{|z|+j}=zu_j\). The second chain cannot return to \(x\).

A kernel \(K\) intersects the first chain in a tail and projects onto
a tail of the second. If the projection begins with \(u_j\), lift \(u_j\)
to \(K\) at its vertex. The lift has form \(u_j+czu_j\), allowing \(c=0\)
if there is no overlap there. Left multiplication by the unit \(e_x-cz\)
fixes the first chain and sends that lift to \(u_j\), giving the claimed
normal form. All units of this corner preserve the first chain and act
by nonzero scalars on the second modulo the first. Hence the two tail
lengths are invariants. In the disjoint case with two nonempty chains,
a positive return path can only act within its own chain, so the same
invariance follows from uniseriality.

An epimorphism between two such quotients lifts to an endomorphism of
\(P_x\) nonzero on the simple top and hence invertible. Thus the epimorphism
order is exactly coordinatewise comparison of the retained lengths \(i,j\).
Each quotient is indecomposable by its simple top. Moreover, to surject
from a sum onto a local target, one summand already suffices, by looking
at the simple top. Such a summand has the same top. Thus the choices for
different \(x\) are independent and the closed sets at \(x\) are precisely
the order ideals of the \((a+1)\)-by-\((b+1)\) rectangle.

## Polynomial and strong Sperner

Write \(Y_{h,w}\) for ideals of an \(h\)-by-\(w\) rectangle ranked by
number of boxes. Index its elements by
\(0\le i_1<\cdots<i_h<h+w\), the weakly increasing row lengths being
\(i_j-j+1\). Its rank polynomial is
\[
 {h+w\brack h}_q=\prod_{j=1}^h\frac{1-q^{w+j}}{1-q^j},
\]
as follows by separating the subsets containing \(h+w-1\) from the
others, which gives the Gaussian recurrence with initial values 1 for
an empty rectangle. This is a polynomial with roots of unity only and
constant term 1, so is a product of cyclotomic polynomials. Multiply over
the vertices for \(R_A\).

Here is the linear algebra over the reals for the underlying finite poset.
On an orthonormal basis \(e_0,\ldots,e_{m-1}\), \(m=h+w\), let
\[
 E e_i=\sqrt{(i+1)(m-1-i)}\,e_{i+1},\qquad F=E^*,
\]
with zero at the upper end. Then \([F,E]e_i=(m-1-2i)e_i\).
Act on \(\bigwedge^h\) by summing over the wedge positions. The commutator
acts by the same sum rule, \(F\) stays adjoint to \(E\), and on the
basis wedge for a diagram of rank \(j\) the commutator is \(hw-2j\).
The raising matrix is supported on covers since collisions vanish.
Tensoring rectangles and summing the operators across factors gives the
same conclusions with total rank \(n\) in place of \(hw\). This includes
ordinary chains as one-row rectangles.

For rank \(j<n/2\),
\(\|Ev\|^2=\|Fv\|^2+(n-2j)\|v\|^2\) proves injectivity upwards.
The dual argument gives injectivity downwards above the middle.
Full-rank minors give matchings saturating the smaller level, by expanding
a nonzero determinant. Rank symmetry follows from rotated complements.
Gluing adjacent matchings gives a chain partition meeting a middle rank
in every chain, proving the Sperner property and rank unimodality.

Finally tensor with a \(p\)-element chain. A family containing no chain
of size \(p+1\) embeds as an antichain in this product by giving each
element the coordinate \(p+1\) minus the longest chain length ending at
it within the family. The largest product rank is the sum of the \(p\)
largest original ranks, by symmetry and unimodality (use all ranks if
\(p\) is larger). The Sperner bound on the product proves strong Sperner.
