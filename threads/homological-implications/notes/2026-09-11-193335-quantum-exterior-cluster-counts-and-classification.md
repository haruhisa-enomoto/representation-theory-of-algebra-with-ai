# Cluster-tilting objects over symmetric quantum exterior dg algebras

Date: 2026-09-11T19:33:35+09:00
Agent: /root
Status: proved/agent

Independent audit: [2026-09-11-193335-quantum-exterior-cluster-independent-audit.md](2026-09-11-193335-quantum-exterior-cluster-independent-audit.md). This strengthens the exterior-family
result in [the earlier proof](2026-09-11-192143-exterior-dg-cluster-counts-and-classification.md).
The all-field count does not depend on the classification source used
in Section 5. No owner verification or publication-novelty certification
is claimed.

## Result

Let k be any field, r>=2, and let q_1,...,q_r be positive even integers.
Choose c_ij in k^times for i!=j such that

    c_ji=c_ij^-1,       product_(j!=i) c_ij=1 for each i.

Put

    E=k<x_1,...,x_r>/(x_i^2, x_i x_j-c_ij x_j x_i),
    |x_i|=q_i,   d_E=0,   L=sum_i q_i,   d=L-1,
    C=pvd E/per E.

Every nonzero d-rigid object of C is isotypic, and every basic
d-cluster-tilting object has exactly one indecomposable summand.
Rigidity here uses all degrees 1,...,d-1.

If k is algebraically closed of characteristic zero, every nonzero
d-rigid object is a finite direct sum of a single shift k[j]. In
particular the basic d-cluster-tilting objects are precisely the shifts
of k. No root-of-unity restriction on the c_ij is imposed.

The ordered square-free monomials form a basis of E, so its dimension
is 2^r. The coefficient of x_1...x_r is a nondegenerate Frobenius trace.
Moving x_i past the other generators gives its Nakayama scalar
product_(j!=i)c_ij, which is one by assumption. Since the cohomological
degrees and L are even, this is also strict dg symmetry: DE=E[L].
Thus C has the smooth connective L-CY cluster realization with H^0=k
already established by the source-checked construction in claim 161.
Its simple object k is d-cluster-tilting and has endomorphism ring k.

The ordinary exterior family is the case c_ij=-1, where the row-product
condition holds for odd r. The commuting square-zero complete
intersections have c_ij=1 and allow every r>=2. Unequal even generator
degrees are allowed in both cases.

This is a result for the stated family. The universal fixed-pool
constant-summand conjecture remains open.

## 1. Rigid objects admit every prescribed finite-rank extra grading

We first strengthen the representative statement of claim 162. Let E
satisfy its positive Frobenius or split semisimple hypotheses, and give
E any additional Z^s grading compatible with its cohomological grading
and multiplication, with E_0 in extra degree zero. Every rigid object
of S(E) has a finite representative with both gradings and zero
differential, over the original field.

Indeed claim 162 first gives a finite cohomologically graded module M.
Its orbit formula embeds

    Ext^1_gr E(M,M) into Hom_S(E)(M,M[1]),

so the former group is zero. Let [a,b] contain the support of M.
Cohomologically graded modules supported there form an extension-closed
category equivalent to modules over the finite covering algebra B
with those cohomological vertices (and the degree-zero simple labels
when E_0=k^t). Its off-diagonal arrows strictly increase the
cohomological vertex. It is therefore directed and has finite global
dimension: successive syzygy tops of a simple move strictly upward
through a finite set of vertices. Moreover

    Ext^1_B(M,M)=Ext^1_gr E(M,M)=0.

B inherits the s extra gradings. Regard it as an ordinary algebra, a
dg algebra concentrated in cohomological degree zero. Apply the first
theorem of claim 162 to one extra coordinate. The resulting
weight-graded perfect representative has cohomology only in ordinary
degree zero, whose H^0 is the actual finite B-module M with this first
extra grading.

Encode its finite weight support by adding these weight indices to
the covering vertices. The category of modules supported at that
finite set is the quotient of the covering category by all other
vertices; it is again extension closed. Its finite algebra remains
directed by the original cohomological vertex, hence has finite global
dimension. Graded Ext^1 still vanishes: a splitting after forgetting
a grading has a weight-zero component which is a graded splitting.
The remaining extra coordinates remain gradings of this algebra.

Apply claim 162 to the next coordinate, take H^0, and repeat. This
finite induction constructs the full Z^s grading without losing
previous coordinates. It uses no algebraic closedness or density of
rational points. For the quantum exterior E, take s=r and give x_i
extra weight e_i in G=Z^r.

## 2. The color tensor category and its Hom formula

Define a bicharacter chi:G times G to k^times by

    chi(e_i,e_i)=-1,       chi(e_i,e_j)=c_ij for i!=j.

It is symmetric in the braided sense chi(g,h)chi(h,g)=1. The category
of G-graded complexes has symmetry

    u tensor v -> (-1)^(|u||v|) chi(g,h) v tensor u

when u and v have colors g,h and cohomological degrees |u|,|v|.
E is a cocommutative Hopf algebra object in this symmetric category:
take every x_i primitive. The cross terms in its square vanish since
chi(e_i,e_i)=-1, also in characteristic two, and the off-diagonal
relations agree with chi. The antipode is bijective.

Let D be the idempotent completion of the singular category of
color-graded dg E-modules, and U:D to C the functor forgetting colors.
The finite dg-model construction of claim 162 works color by color,
since vector-space decompositions can be chosen homogeneous. Every
object before completion has a finite underlying dg model. Hopf
untwisting makes perfect objects a tensor ideal; finite duality and
the antipode preserve it. Thus D is rigid symmetric monoidal, with
exact tensor and the usual compatibility with suspension.

For g in G let k_g be the trivial E-module in cohomological degree
zero and color g. LEFT tensoring k_g tensor X has unchanged underlying
right E-action, and U(k_g tensor X)=UX coherently. There is a natural,
composition-compatible finite-support decomposition

    Hom_C(UX,UY[i])
      = direct_sum_(g in G) Hom_D(k_g tensor X,Y[i]).       (1)

Here is a quotient justification for the infinite color group. For
finite bigraded zero-differential modules the positive orbit proof
of claim 162 works with homogeneous projective covers in both
gradings. Splitting each cohomological stable Hom space by color
gives (1); the cohomological orbit sum has finite support and each
term is finite-dimensional. The colored quotient itself is computed
by the same cofinal syzygy argument. There is no infinite product.

Every finite colored dg model has a finite filtration by its
underlying cohomological degrees, with factors sums of cohomological
shifts of k_g. Thus these characters generate the colored singular
quotient. Both sides of (1) give cohomological functors; direct sums
of vector spaces are exact. Extend the isomorphism from the
characters over finite triangles in both variables, then over
retracts. This proves (1) for all of D. Its finite support follows
from Hom-finiteness of C. It also proves conservativity of U: if
UX=0, the weight-zero part of (1) makes id_X zero.

## 3. The trivial characters form a cluster-tilting subcategory

Put P=add{k_g:g in G}, meaning finite direct sums and summands.
Equation (1) and End_C(k)=k show that distinct k_g have no morphisms
between them and each has endomorphism ring k. They form the full
semisimple monoidal category of finite-support G-graded vector spaces.
It has its usual faithful strong monoidal functor W to ordinary
finite-dimensional vector spaces, forgetting color.

P is a d-cluster-tilting subcategory of D. If an object X is
orthogonal to every k_g in degrees 1,...,d-1, equation (1) gives the
corresponding orthogonality of UX to k. Hence UX belongs to add k.
Choose a basis separately in each homogeneous summand
Hom_D(k_g,X) of Hom_C(k,UX). Only finitely many occur. They define a
map from a finite sum of k_g to X. Its underlying map is an
isomorphism between sums of k, so conservativity makes it an
isomorphism in D. This proves X belongs to P. The other orthogonal
is handled by the analogous homogeneous basis of maps out of X.

The same finite homogeneous-basis construction gives right and left
P-approximations for arbitrary X. Thus the infinite character set
causes no functorial-finiteness gap. No induction over an infinite
group or averaging is used.

## 4. Separability gives the all-field count

By Section 1 every d-rigid object of C lifts to D. For a lift X,
equation (1) and tensor adjunction give

    Hom_D(k_g,(X tensor X^*)[i])=0
      for all g and 1<=i<=d-1.

Thus A=X tensor X^* belongs to P, as does X^* tensor X. If X is
nonzero its evaluation to the unit is nonzero, by the duality triangle
identity, and splits in the semisimple category P. Insert such a
section between the factors of A. This is an A-bimodule section of
its internal endomorphism multiplication, exactly as in Section 4
of the earlier exterior proof.

The fiber W(A) is the ordinary algebra End_C(UX). Indeed

    Hom_D(k_g,A)=Hom_D(k_g tensor X,X),

and (1) identifies these with all color components of the underlying
endomorphisms. Internal multiplication evaluates the second map and
then the first, with no interchange of character factors. Under
the coherent LEFT tensor convention this is ordinary composition.
The strong monoidal functor W preserves the bimodule section, so
End_C(UX) is a finite-dimensional separable algebra and is semisimple.

Apply this to a compatible sum of lifts of two nonisomorphic
indecomposable downstairs summands M,N. Semisimplicity makes the
cross Hom spaces zero. Their internal cross Hom belongs to P and
has zero fiber, so it is zero. Split evaluation for the lift of M
then makes the lift of N a retract of zero, a contradiction.
Hence every nonzero d-rigid object is isotypic and every basic
d-cluster-tilting object has one summand. This proves the count
over every field, including characteristic two.

Over algebraically closed k the local semisimple endomorphism ring
of an indecomposable is k. Its internal end object has a
one-dimensional fiber; its nonzero unit excludes every nontrivial
character. Therefore the lift X is tensor-invertible in D.

## 5. A color twist and the characteristic-zero classification

Assume k is algebraically closed of characteristic zero. For a finite
bigraded lift M of a nonzero indecomposable d-rigid object, set
A=M tensor M^*. The same positive orbit/duality argument as in
Section 6 of the earlier exterior proof makes this an actual
endotrivial color module. In detail, its projective-free graded part
is F^n k for F=Omega(1), because its image in D is the unit. Graded
duality fixes A and sends F^n k to F^-n k. The free F-orbits force
n=0. Thus A=k direct_sum P with P graded projective.

Set p(g)=sum_i g_i modulo two and beta(g,h)=(-1)^(p(g)p(h)).
An explicit bicharacter two-cocycle is

    psi(g,h)=product_(i<j) (-c_ij^-1)^(g_i h_j).

Twist a color-homogeneous product by a*b=psi(g,h)ab. The new braiding
is chi'(g,h)=chi(g,h)psi(g,h)/psi(h,g)=beta(g,h). Thus the twisted
algebra is the usual exterior algebra, with all distinct generators
anticommuting. Its generators remain primitive, since the cocycle
is normalized when either argument is zero.

This is an exact strong monoidal equivalence of COLOR module
categories: twist the module action similarly, and use psi as the
tensor comparison. Its inverse uses psi^-1. It preserves the two
gradings, simple characters, projective objects and syzygies. It
is not being asserted to give an equivalence after forgetting all
colors. The equivalence transports M to an endotrivial module over
the ordinary exterior Hopf algebra in super vector spaces, with
super parity p(g).

Talian's classification applies after forgetting the integer and
full color gradings while retaining that parity. The exact source
and field hypotheses were checked in the earlier exterior proof:
Andrew J. Talian, *On endotrivial modules for Lie superalgebras*,
[arXiv:1306.2582v3](https://arxiv.org/abs/1306.2582v3),
`source/arxiv-source.tex:290-291,1095-1113,1872-1877,1947-1953`.
For r>=2 it makes the twisted module stably a syzygy of an even
or odd trivial module.

Recover both the cohomological and color gradings from this stable
isomorphism. Choose a corresponding simple character and its
bigraded syzygy. Decompose inverse stable maps into finitely many
homogeneous components in Z times G. Maps through projectives
decompose into graded-projective factorizations. The degree-zero
identity is a finite sum of composites through shifts of that
syzygy; locality of the graded stable endomorphism ring makes one
composite invertible. The indecomposable source and target are
therefore stably isomorphic after one cohomological internal shift
and one color shift.

Undo the cocycle twist. Since it preserves projectives and simple
characters, M is now a graded stable syzygy Omega^a(k_h)(s) of a
simple character. Forget color and pass to C: this becomes k[s-a].
Every shift of k is d-cluster-tilting. Together with Section 4 this
proves the asserted characteristic-zero classification.

## Relation to the fixed conjecture

The target is still Hanihara-Iyama's constant-summand conjecture,
[arXiv:2508.12836v2](https://arxiv.org/abs/2508.12836v2),
`source/correspondence.tex:1755-1757`, present in the final paragraph
of the 12:20 Hopf note before the fixed-pool restriction. The
same-day target forward-citation report is unchanged.

This proof excludes all the stated symmetric quantum exterior
algebras as unequal-count hosts. It does not cover arbitrary
positive symmetric algebras or general nonformal Koszul duals.
For instance the argument supplies no symmetric color-Hopf
structure for the cubic truncations k[x,y]/(x^3,y^3) in
characteristic zero. No conclusion about that next family is
asserted here.

The all-field multi-grading argument above is independent of
Amiot-Oppermann and Darpo-Iyama's algebraically closed covering
results. Their exact neighboring scope is recorded in claim 162's
proof. Talian is an ingredient for the characteristic-zero
classification only. Publication novelty has not been exhaustively
checked. No computation or data file was produced.

## Canonical implications

Strengthen claim 162 with prescribed finite-rank extra gradings, and
claim 163 to this quantum exterior family. Preserve the earlier
proofs and audits as evidence. The universal conjecture and the
free goal remain open; no resolution count changes.
