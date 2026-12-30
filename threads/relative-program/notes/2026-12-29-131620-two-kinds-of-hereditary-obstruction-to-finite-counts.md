# Two kinds of hereditary obstruction to finite counts

Date: 2026-12-29T13:16:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [thick subcategory D and its functorial flag](2026-12-29-120620-a-thick-hereditary-subcategory-with-no-rigid-objects.md)
over an algebraically closed field k. Recall the setting. For a
sincere right module W with non-functorially finite left perpendicular
over a basic finite-dimensional algebra A, use

    X = {finite left modules N | Tor₁ᴬ(L,N)=0 for all L⊆W}.
    D = {N∈X | Y ⊗ N=0}

for the single test Y constructed there. A quotient here means an
ordinary module quotient belonging to X. D is thick, closed under
such quotients, and hereditary for the induced exact structure.
It has no nonzero rigid objects. Write

    r(N) = dim E(N)

where E is the exact vector space functor with natural automorphism
z from the pencil. Thus dim N = l r(N) with a fixed l>0. We call
r the rank in this note. All statements concern this particular
choice of D and tests. Several choices can arise for the same W.

## The dichotomy

Exactly one of the following occurs.

1. Some ordered pair of nonzero objects has zero first extension
   space. There are then |k| indecomposables of rank one, with
   first extensions zero in both directions between distinct
   members. A general presentation of rank m gives a sum of
   m rank-one objects for every m≥1.
2. For **all** M,N in D,

       dim Ext¹_D(M,N) ≥ r(M) r(N).

   For every sufficiently large integer m there are |k| distinct
   indecomposables of rank m, all simple in the exact category D.

In each case all the displayed families may be chosen **together**,
including all the ranks in case 2, so that every quotient in X
from any mixed sum with repetitions splits. The radical of their
additive closure has l-th power zero. In particular the second
case gives a family with unbounded dimensions and uniformly
nilpotent radical.

In the [extriangulated application](2026-12-29-123446-lifting-the-hereditary-exact-structure-and-bounding-the-kernel-on-maps.md)
these statements hold with the retained extensions in U outside
the objects forced by zero. In particular the lower bound also
holds for ambient extensions. In case 1 vanishing is only asserted
for the retained extensions. Every subset of the selected types,
together with S(0), is inflation-closed. In the exact case every
such subset is itself biclosed.

## 1. Why there are just two cases

The primitive integral weight θ of the construction satisfies the
hyperplane condition of the [theorem on multiples](2026-12-29-131620-presentations-determined-up-to-a-ray-by-semistability.md). Every
member of D of rank m has minimal presentation d:Pᵐ→Qᵐ with the
disjoint projective terms of that theorem. This follows from the
flags on the ordinary simples. Conversely for every large m the
general such presentation gives a member of D, by the incidence
estimate on W and Y. For any two such objects the
[extension calculation, §3](2026-12-29-120620-a-thick-hereditary-subcategory-with-no-rigid-objects.md#3-thickness-and-heredity)
gives

    dim Ext¹_D(coker d,coker f) = e(d,f).

If e(1,1)>0 the theorem on multiples proves the lower bound on all
objects. General maps are indecomposable for every m. On the open
where the tests hold so are their cokernels, by minimality.

Suppose e(1,1)=0. All general presentations are sums from rank one.
The tests therefore pass on a nonempty open at rank one since they
pass on sums at large ranks and are inherited by summands. The
operator z at rank one is a nonconstant scalar function. Otherwise
its constant value would occur on a general sum at every rank,
contrary to the additional test excluding any chosen scalar at
all large ranks. Two general independent rank-one inputs have
zero extensions in both directions. Choose |k| points with distinct
scalar values and all ordered pairs in these open conditions. First
shrink so the fibers of each required pair condition at an individual
point are dense open. This is possible by keeping a nonzero coefficient
of a polynomial defining a principal open in the pair condition.
At each subsequent choice fewer than |k| proper closed sets are to be
avoided in an affine open, possible by induction on the coordinate
number. Here and below this also works over a countable field.

For a quotient in X of sums of these objects the target belongs to
D. On E the map is a surjection of diagonalizable operators. Choose
a coordinate subsum giving a basis of its target in each eigenspace.
This subsum maps isomorphically to the quotient since E detects
isomorphisms by the flag. This proves the splitting in case 1.

## 2. No restriction to prime sizes in the second case

In fact for every sufficiently large m the characteristic polynomial
of z on a general rank-m presentation is irreducible separable over
the rational function field. The [determinant argument](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#3-the-operator-on-a-general-presentation)
shows at every large m that the kernel of each irreducible factor
evaluated at z is the entire space. For primes different from the
characteristic the polynomial is already irreducible separable since
z is generically nonscalar. To deduce the general assertion choose
two such distinct primes. All sufficiently large m are nonnegative
combinations of them. Take block sums of successful points at the
two sizes with **pairwise disjoint simple spectra**, using a new
point even for each repetition. Such choices exist since a constant
eigenvalue is excluded at each prime by irreducibility of degree
greater than one.

These sums witness simple spectrum at size m. More explicitly, on
the open where the tests hold the two connecting isomorphisms of
the pencil are maps of kernels and cokernels of constant rank,
with dim E=m. This uses injectivity on the negative representative
and surjectivity on the positive one, by testing the middle terms.
Thus the discriminant of their ratio is regular locally in bases,
including at the block sum. The generic polynomial is therefore
square-free, so the kernel property forces irreducibility.

Apply the [flag splitting theorem](2026-12-29-120620-irreducibility-over-a-function-field-forces-splitting-on-all-powers.md)
at every large size. It also works on finite mixed sums across
sizes with pairwise disjoint spectra. Indeed in its proof the
kernel on E first separates by individual eigenvalues. At a fixed
level of the flag, the graph equation is then read on the block
of a single point. Terms involving an off-diagonal block of the
graph map between different points cannot enter this equation,
since the action matrices preserve each point and the equation
at that level is linear in the graph map. The number of levels
is common. Thus the final projections give the splitting for the
mixed sum. Alternatively apply the stated proof to a finite list
of families, running the merging procedure on each in parallel.

Choose |k| points for every large size by indexing all choices
together in a well-order of cardinality |k| and avoiding the
earlier eigenvalues at each step. Distinct spectra force every
map between distinct choices to vanish on E. The same holds for
radical endomorphisms since they act nilpotently and commute with
a simple-spectrum operator. Thus radical maps strictly lower the
common flag, also in case 1. Each selected indecomposable is simple
in D by splitting of every quotient.

## 3. Larger closed subcategories

The same spectrum records whole hereditary subcategories, in either
case. For any subset Ω of k let D_Ω consist of the objects on which
all eigenvalues of z lie in Ω. It is thick in the ambient category
and closed under the allowed quotients. This follows from thickness
of D and exactness of E with z. A quotient is surjective on E by
the last layer. It is hereditary since it is extension-closed in
the hereditary D, so first extensions lift along deflations in
the second variable and Yoneda products of length two vanish. Each
nonzero member has a nonsplit self-extension in D_Ω by extension
closure. A nonzero D_Ω must have infinitely many indecomposable
types, since otherwise it would have enough injectives by radical
nilpotence.

Take unions of the disjoint spectra in the chosen list. This gives
an order embedding of the power set of the list into these thick
subcategories that preserves intersections. By the torsion radical
theorem their inverse images in the hull are inflation-closed,
and biclosed for exact input. The retained extensions restrict to
hereditary structures, since the corresponding exact subcategories
are extension-closed. Thus each individual label also identifies an
infinite subcategory with self-extensions.
