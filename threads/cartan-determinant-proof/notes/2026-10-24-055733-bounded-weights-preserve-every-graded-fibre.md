# A dimension-only bound for weights representing a graded fibre

Date: 2026-10-24T05:57:33+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Let A be a finite-dimensional algebra over a field k, J its radical, and
assume a semisimple subalgebra E of A maps isomorphically onto A/J. This
includes every split basic algebra, with E spanned by its primitive
idempotents. Put d=dim_k J. Consider any finite multiplicative filtration
F with F^0 A=A and F^1 A=J.

Theorem. If d>0, there is another such filtration G whose radical basis
weights lie between 1 and

    N(d)=ceil(6^(d/2)),

and an isomorphism gr_G A ~= gr_F A of ungraded E-algebras. It preserves
the primitive-idempotent blocks. No finite-global-dimension hypothesis is
needed. If d=0 the filtration and conclusion are trivial.

## 1. Encode the multiplication actually retained in the fibre

Choose a basis of E in degree zero and an F-adapted k-basis x_1,...,x_d
of J. If desired in the split basic case, choose the latter separately
in the primitive-idempotent blocks. Let w_i>=1 be the filtration degree
of x_i. For every nonzero structure coefficient c_ab^c in

    x_a x_b = sum_c c_ab^c x_c,

where E-basis elements are also allowed as indices and have weight zero,
multiplicativity says

    w_c-w_a-w_b >= 0.                                      (1)

The multiplication of gr_F A retains exactly those terms where equality
holds in (1). All terms with a strictly positive difference disappear.

Form a polyhedron P in d real variables v_i by imposing v_i>=1 and,
for every such coefficient, imposing the equality

    v_c-v_a-v_b=0

if the original term survives, and the inequality

    v_c-v_a-v_b>=1

if it disappears. Variables belonging to E mean zero and are omitted.
The original integer vector w belongs to P, so P is nonempty. Every
integer vector of P gives a finite multiplicative filtration with exactly
the same retained structure coefficients. Identifying the corresponding
initial basis elements gives the asserted ungraded algebra isomorphism.

## 2. Compress the weights without changing a product

The functional sum_i v_i has a minimum on P: intersect with a nonempty
sublevel set determined by the original w; the coordinates are all at
least one, so this sublevel is compact. A vertex of the minimizing face
is a vertex of P. At that vertex v, choose d linearly independent active
constraints. They have the form

    M v=b,

with integral coefficients, b entries zero or one, and M nonsingular.
Each row has squared Euclidean norm at most five. Indeed a multiplication
row has coefficients +1,-1,-1, with the two negative coefficients
possibly combining to -2; omitting zero-weight variables or coinciding
indices can only reduce this bound. A positivity row has norm one.

Cramer's rule gives v_i=det(M_i)/det(M), where M_i replaces column i by b.
Each row of M_i has squared norm at most six, since this replacement adds
at most one to its previous squared norm. Hadamard's inequality therefore
gives

    |det(M_i)| <= 6^(d/2).

Set h=|det M|, a positive integer, and v'=h v. Then v' is integral,
1<=v'_i<=N(d), and v' still belongs to P: zero equalities remain zero,
and every lower bound one is multiplied by h>=1. The filtration defined
by v' proves the theorem.

The bound concerns an isomorphic ungraded fibre. It need not preserve
its original internal degrees, the inclusion relation between F and G,
or the specific Rees basechange defects. Those are different data.

## 3. Consequence over a finite field

Over k=F_q, with the semisimple complement E fixed, there are at most
q^(d^2) ordered bases of J. For each basis, enumerate radical weights in
{1,...,N(d)}^d and retain those satisfying (1). This gives a finite list
containing, up to ungraded E-algebra isomorphism, every associated graded
algebra of a filtration F as above. Its crude size is at most

    q^(d^2) N(d)^d.

This is a finite candidate reduction, not a practical recommended census.
No bound on the global dimension of a candidate is assumed, and the
argument does not decide finite global dimension for every candidate or
prove that one of them has finite global dimension. It does show that
unbounded integer weights by themselves are not an essential obstruction
to searching for a Cartan-preserving positive graded replacement.

A target with finite global dimension still needs a finite resolution
certificate, such as the [source-minor criterion](2026-10-24-055733-source-minors-certify-strict-weighted-degeneration.md) on a [stabilized source complex](2026-10-24-055733-stabilized-source-resolutions-and-rees-cancellations.md). Its stabilization length and multiplicities remain uncontrolled.
The field-free CDC goal is not resolved by this finite reduction.

No computation or data output is used.
