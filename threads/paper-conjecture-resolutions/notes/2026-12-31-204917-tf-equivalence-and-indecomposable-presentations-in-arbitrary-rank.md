Date: 2026-12-31T20:49:17+09:00
Agent: Codex, constructing subagent coxeter
Status: refuted in prior literature. The unbounded families and
component formula below are proved/agent, without independent audit
or owner check. No priority claim.

# TF equivalence and indecomposable presentations in arbitrary rank

## Prior resolution and scope

Both recorded conjectures of Asai–Iyama,
[arXiv:2112.14908v3](https://arxiv.org/abs/2112.14908v3),
local source,
lines 317–322 and 2019–2024, already have counterexamples in the
literature.

* Yan–Zhu, [arXiv:2610.14814v2](https://arxiv.org/abs/2610.14814v2),
  Theorem A,
  lines 195–261, give the three-arrow Kronecker algebra tensored
  with the algebra of one arrow, and a weight \(w\) with a
  two-dimensional TF class such that every positive multiple of
  \(w\) is generically indecomposable. This refutes Conjecture 1.2
  as already reported in the
  [October comparison](../../homological-implications/notes/2026-10-23-075749-october-literature-comparisons-and-citation-updates.md).
* Yan–Zhu, [arXiv:2612.19547v1](https://arxiv.org/abs/2612.19547v1),
  four-vertex example,
  lines 2019–2091, explicitly record the failure of Conjecture 5.5
  in the same example, with semistable span two and predicted
  dimension three. They work with left modules in the second paper.
  Passing to the opposite algebra identifies left modules with right
  modules, preserving the weights on corresponding projectives.
  Alternatively the calculation follows directly from their first
  paper, lines 535–571, where the two independent vectors span the
  common annihilator of their two TF directions.

Here are two families exhibiting arbitrarily large discrepancies, one
using symmetric cubic relations and one extending the tensor product
example to an arbitrary second algebra. The latter also gives the
canonical decomposition by connected components and yields unbounded
discrepancies already in global dimension two.

Use finite right modules over an algebraically closed field and
weights paired with composition vectors, as in Asai–Iyama, lines
281–287, 402–407 and 596–607.

## An unbounded discrepancy from cubic relations

Let \(k\) be any algebraically closed field. For each \(t\ge2\) there
is a connected acyclic bound quiver algebra with \(2t\) simples and a
TF equivalence class equal to an open positive orthant of dimension
\(t\). At **every integral weight** \(\theta\) of this class, all
positive multiples of \(\theta\) have indecomposable general
presentations. The semistable classes span a space of dimension \(t\).
Consequently
\[
 \dim W_\theta=t
 \quad\text{and}\quad
 |A|-\dim\operatorname{cone}(\operatorname{ind}\mathbb N\theta)=2t-1.
\]
The discrepancy is unbounded even for connected algebras of finite
global dimension.

The four-arrow case for t=2 has four simples, dimension 31
and weight \((1,-1,1,-1)\).

### The algebra and the weight

For \(1\le i\le t\) take four arrows \(x_{i,l}:a_i\to b_i\),
\(1\le l\le4\). For every \(i<j\) add \(z_{ij}:b_i\to a_j\). Take
the following relations, with paths written in traversal order.
\[
 \begin{aligned}
 x_{i,l}z_{ij}x_{j,r}&=x_{i,r}z_{ij}x_{j,l} &&(i<j,\ l<r),\\
 z_{ij}x_{j,l}z_{jh}&=0 &&(i<j<h,\ 1\le l\le4).
 \end{aligned} \tag{1}
\]
The quiver is acyclic and the ideal admissible, so the finite
dimensional algebra \(A\) has finite global dimension. In fact
minimal projective resolutions of simples progress strictly forward
in the vertex order. Every path using two connecting arrows is zero.
For a fixed pair \(i<j\) the dimensions of the path spaces between
the indicated vertices are
\[
 \begin{array}{c|cc}
 &a_j&b_j\\\hline
 a_i&4&10\\
 b_i&1&4 .
 \end{array}
\]
The 16 length-three paths in the top right are identified in pairs
under exchange of the indices, leaving the ten unordered pairs with
repetition. The other spaces have the indicated arrow or length-two
bases. Thus \(\dim A=6t+19\binom t2\).

Set \(\delta_i=[P(a_i)]-[P(b_i)]\). We will use
\(\theta=\sum_i c_i\delta_i\), where all \(c_i>0\) are real, and
later integral. On a four-arrow Kronecker representation \(X\) write
\(\delta(X)=\dim X_a-\dim X_b\). Restricting an \(A\)-module \(M\)
to the four arrows of pair \(i\) gives \(X_i\). Its connecting maps
are \(Z_{ij}:(X_i)_b\to (X_j)_a\).

### Both torsion classes are computed one pair at a time

Use either of the signs \(>\) or \(\ge\) throughout an argument.
A module passes the test for a weight if the value of the weight on
every nonzero quotient has that sign relative to zero. We claim
\[
 M\text{ passes for }\theta
 \quad\Longleftrightarrow\quad
 X_i\text{ passes for }\delta\text{ for every }i .
 \tag{2}
\]
The reverse implication follows by restricting any quotient to all
the pairs and adding the values with positive coefficients.

For the forward implication suppose \(j\) is the first failing pair.
By the ordinary weight torsion pair there is a nonzero quotient
\(\pi:X_j\to Y\) such that every nonzero submodule of \(Y\) has
value \(\le0\) for the strict test and \(<0\) for the weak test.
One can simply take a failing quotient of smallest dimension.
For example, a submodule of strictly positive value in a quotient of
nonpositive value would leave a smaller nonzero quotient of negative
value. The same argument with weak and strict signs exchanged covers
the other case. Hence \(\operatorname{Hom}(X_i,Y)=0\) for all \(i<j\),
by taking images in the Kronecker category.

For each such \(i\) write \(T=\pi_a Z_{ij}\), and denote the four
arrow maps by \(X_{i,l}\) and \(Y_l\). The first relations in (1)
give
\[
                      Y_r T X_{i,l}=Y_l T X_{i,r}
                      \qquad (1\le l,r\le4).
\]
Thus for each \(l\) the pair \((T X_{i,l},Y_l T)\) is a morphism
\(X_i\to Y\). It is zero. The images of the \(X_{i,l}\) span
\((X_i)_b\), since otherwise there is a simple quotient of value
\(-1\). It follows that \(T=0\). Therefore \(\pi\) kills all
incoming connecting maps and extends by zero to an \(A\)-quotient
of \(M\) supported on pair \(j\). Its weight violates the chosen
test, a contradiction. This proves (2).

The two tests give exactly the torsion classes defining TF
equivalence. Moreover, semistability is the weak test and total value
zero. By (2) this happens precisely when each \(X_i\) is
\(\delta\)-semistable. Hence \(W_\theta\) is contained in the space
given by equality of dimensions within each pair. Each pair admits
a semistable module \(B_i\) of dimensions \((1,1)\) there and zero
elsewhere, using the first arrow as the identity and the others
zero. Their classes span this space, proving \(\dim W_\theta=t\).

Any TF-equivalent weight must vanish on all \(B_i\), since the
semistable category is determined by the two torsion pairs. It must
also be positive on the simples at \(a_i\), by the strict test.
Together with (2) this proves the exact formula
\[
             [\theta]_{\rm TF}=\sum_i\mathbb R_{>0}\delta_i.
 \tag{3}
\]

### No positive multiple has a decomposable general presentation

For a nonnegative integral vector \(u\) put
\[
      L(u)=\bigoplus_i P(b_i)^{u_i},\qquad
      R(u)=\bigoplus_i P(a_i)^{u_i}.
\]
Now let \(u_i=m c_i\) for positive integers \(m,c_i\). The space
of presentations of weight \(m\theta\) consists of the maps
\(f:L(u)\to R(u)\). There is a nonempty open where all the maps
\(\operatorname{Hom}(f,B_i)\) are isomorphisms. Indeed use the
diagonal copies of the first arrow in each pair. Any direct summand
of such a presentation also gives isomorphisms on the \(B_i\).
It therefore has terms \(L(v),R(v)\) for one common vector \(v\),
by equality of dimensions on \(B_i\). The terms of \(f\) share no
indecomposable projective, so the complex is minimal and a direct
sum decomposition up to homotopy is realized by an actual one.
Indeed bounded projective complexes split into minimal and
contractible parts, and a homotopy equivalence of minimal complexes
is an isomorphism after reduction modulo the radical, hence an
isomorphism in each degree.

Take a possible splitting \(u=v+w\) with \(v,w\) nonzero. The
difference of the dimensions of the off-diagonal map space and the
corresponding two spaces for changes of coordinates is
\[
\begin{aligned}
 d(v,w)
   &=\dim\operatorname{Hom}(L(v),R(w))
     -\dim\operatorname{Hom}(L(v),L(w))
     -\dim\operatorname{Hom}(R(v),R(w))\\
   &=(4-2)\sum_i v_i w_i+(10-8)\sum_{i<j}v_j w_i .
\end{aligned}
\]
Here \(\operatorname{Hom}(P(y),P(x))\) is the space of paths from
\(x\) to \(y\). We have \(d(v,w)+d(w,v)>0\) for every such split.

For completeness, the locus of maps admitting this split has
codimension at least \(d(v,w)+d(w,v)\). The variety of labelled
decompositions of \(L(u)\) into the given two types is a single
orbit of its automorphism group. Its stabilizer is the product
of the two block automorphism groups. Since each group is open
in the corresponding endomorphism space, the orbit dimension
is the sum of the two off-diagonal Hom dimensions for \(L\).
The same holds for \(R\). For fixed decompositions only the two
diagonal blocks of the differential are free. Adding these
dimensions gives the claimed bound, also after taking closure.
Equivalently, the degree-one Hom cokernel in the source at lines
909–928 has dimension at least \(d(v,w)\) in one direction and
\(d(w,v)\) in the other, violating the Derksen–Fei criterion for a
canonical splitting.

Only finitely many dimension splits occur for a given \(u\).
The general presentation is thus indecomposable, for every \(m\).
Consequently
\(\operatorname{cone}(\operatorname{ind}\mathbb N\theta)
=\mathbb R_{\ge0}\theta\). Its relative interior is properly
contained in (3), and its dimension is one. This proves both
refutations.


## Tensor products with an arbitrary second algebra

We give a separate argument for a family extending Yan–Zhu. Take any
finite-dimensional basic algebra \(B\) over \(k\) with \(t\) simples,
and put
\[
 A=kK_3\otimes_k B,
\]
where \(K_3\) is the three-arrow Kronecker quiver \(a\to b\).
For \(\ell\in\{1,2\}\) put
\[
 \delta_i=[P(a,i)]-\ell[P(b,i)],\qquad
 \theta=\sum_i c_i\delta_i\quad(c_i>0).
\]
The case \(\ell=2\), \(B=k(1\to2)\) and \(c_1=c_2=1\)
recovers the weight of Yan–Zhu.

The TF class is again (3) and \(\dim W_\theta=t\). This is a
specialization of the
[diagonal tensor product calculation](../../brick-semibrick-bicompact/notes/2026-11-28-131617-maximizing-submodules-across-idempotent-corners.md#tensor-products-and-diagrams)
in the complex case. Here is the short argument over \(k\).
Regard an \(A\)-module as a \(B\)-diagram of Kronecker modules,
with the Kronecker weight \(h=(1,-\ell)\). For either torsion
class in (2) take the torsion radical of every component. By
functoriality these form a subdiagram. If any component fails
the torsion test the quotient diagram is nonzero. Its nonzero
components have nonpositive value for the strict test and
negative value for the weak test. This proves necessity in (2).
Sufficiency follows by restrictions. As before, the exact TF
class follows by using the positive simples and, in each component,
the Kronecker module of vector \((\ell,1)\) with arrow maps the
coordinate projections and extra zero maps. It is semistable
because every nonzero submodule has full second component. These
single-component tests are \(A\)-modules via \(B\to B/\operatorname{rad}B\).
Thus semistable vectors span precisely the subspace of pairwise
multiples of \((\ell,1)\).

Suppose the \(c_i\) are integers. The canonical decomposition of
\(m\theta\) has **one summand for each connected component of \(B\)**,
namely the restriction of \(m\theta\) to that component. To see
this, use
\[
 L(v)=\bigoplus_i P(b,i)^{\ell v_i},\qquad
 R(v)=\bigoplus_i P(a,i)^{v_i}.
\]
The presentations with isomorphisms on the single-component tests
again form a nonempty open, using the \(\ell\) projection arrows
in each copy. Hence all summands have precisely this indicated
shape for some \(v\). The same dimension difference is now
\[
 d(v,w)=(3\ell-\ell^2-1)
         \sum_{i,j} v_j w_i\dim_k e_i B e_j .
\]
The coefficient is one for both choices of \(\ell\). Thus in a
generic split the supports of \(v,w\) must be disjoint and there
must be zero path spaces between them in both directions. Since
all \(c_i>0\), such a partition gives a direct product decomposition
of \(B\). Conversely all presentations split over the connected
components. Applying the dimension argument within each component
gives the asserted formula.

In particular for connected \(B\) all positive integral combinations
in this TF class are generically indecomposable at every multiple.
Taking \(B\) to be a linearly oriented path algebra of type \(A_t\)
for \(t\ge2\) gives global dimension two. Indeed the simples of the
tensor product are tensor products of simples. Tensor their projective
resolutions to get the upper bound, and choose two nonprojective
simples to obtain a minimal resolution with nonzero term in degree
two. Both factors are split, so the radical of the tensor product
is the sum of the two induced radical ideals.

## Relation to earlier work

The [Clifford attempt](../../../results/homological-implications/campaign-28-boundaries/fresh/asai-iyama-clifford-boundary.md)
already used a degree-one Hom estimate and identified the need to
control all semistable modules. The present construction replaces
the localized chart by the Hom vanishing in (2), which applies to
every quotient in the weight torsion test. The bound on splitting
and the torsion comparison are symbolic and use no computation.
