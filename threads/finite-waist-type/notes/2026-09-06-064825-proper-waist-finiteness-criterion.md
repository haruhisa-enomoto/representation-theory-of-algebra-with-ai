# A finite criterion for algebras with finitely many modules having proper waists

Date: 2026-09-06T06:48:25+09:00
Agent: codex
Evidence: proved/agent; authoring-agent proof audit completed below

## Theorem and scope

Let A be a finite-dimensional algebra over an algebraically closed field k.
There is an explicit terminating algorithm deciding whether there are
finitely many isomorphism classes of finite-dimensional left A-modules
having a proper waist. A proper waist is a nonzero proper submodule
comparable, by inclusion, with every submodule.

The criterion consists of finitely many constructible-set dimension
inequalities, specified below from a structure-constant presentation of A.
Both the sets and their dimensions are computable by finite polynomial
operations. No enumeration of module isomorphism classes is required.
Exact computation assumes field arithmetic and equality for the
presentation coefficients; a computable coefficient subfield suffices.
The zero algebra has no nonzero modules and is handled by the vacuous
case; assume A is nonzero below.

This answers [ARS P9](../../auslander-reiten-smalo-book-problems/QUESTIONS.md#p9-finitely-many-modules-with-proper-waists)
in algorithmic form for every finite-dimensional algebra over an
algebraically closed field. It is not restricted to finite, tame, or wild
representation type. The arbitrary-Artin-ring classification remains
unresolved. No owner checking or publication novelty is asserted.

## 1. A finite length bound, with its provenance

Write p for the largest length of an indecomposable projective and e for
the largest length of an indecomposable injective. Auslander--Green--Reiten,
*Modules with waists*, Illinois J. Math. 19 (1975), 467--478,
Proposition 1.4 on pp. 469--470, prove that a module with a proper waist
has length at most

```text
length(M) <= p + e - 2.
```

Their Artin-algebra corollary is Corollary 1.5. The statement and proof
were checked against images of both pages. The exact source is the
owner's Benson copy at
`[local literature archive: an/auslander-green-reiten/modules-with-waists.pdf]`;
the reusable derivative is
`references/derived/text/auslander-green-reiten-modules-with-waists.txt`.

For clarity, the short argument is as follows. If 0<N<M is a waist,
lift a nonzero map from an indecomposable projective P to M/N. Its image
in M strictly contains N, so length(N)<=length(P)-1. Take a maximal
submodule N' of N. The simple submodule N/N' is a waist in M/N';
it is therefore the whole socle and is essential. Thus M/N' embeds in
its indecomposable injective envelope E, giving
length(M/N)<=length(E)-1. Addition gives the bound.

This bound is a literature ingredient, not a new campaign result. Its
role is to make the subsequent decision finite.

For the algorithm, use the same argument with vector-space dimension.
If p_k and e_k are the largest dimensions of indecomposable projectives
and injectives, respectively, it gives

```text
dim_k M <= p_k + e_k - 2 <= 2 dim_k A - 2.
```

Indeed, each strict quotient used above has dimension at least one.
Every indecomposable projective is a summand of A, and every
indecomposable injective is a summand of the k-dual of the opposite
regular module; hence both dimensions are at most dim_k A.

Take B=2 dim_k A-2, or the sharper p_k+e_k-2 when those dimensions
have been computed. Only dimensions 2<=n<=B need be considered. If
B<2, the answer is yes. No construction of a basic algebra or splitting
field is required; for a basic algebra over k the sharper bound is
exactly the literature length bound.

## 2. A computable incidence set for a proper waist

Fix a k-basis a_1=1,a_2,...,a_D of A with structure
constants c_(ij,l). Its n-dimensional module variety R_n has matrices
X_1,...,X_D subject to

```text
X_1=I_n,      X_i X_j = sum_l c_(ij,l) X_l.
```

For 1<=r<n introduce an n-by-r matrix N of rank r. Its column space
is an A-submodule precisely when

```text
rank [N, X_i N] = r   for every i.
```

These are polynomial rank conditions. Denote their constructible
incidence set, together with X in R_n, by Z_(n,r). The columns of N
record a basis for the candidate waist.

For a vector v in k^n define the cyclic-action matrix

```text
C_X(v) = [X_1 v, ..., X_D v].
```

Its column space is the cyclic submodule Av. The column space of N
is a waist if and only if

```text
v outside im N  =>  im N is contained in Av,     for every v.
```

Indeed, any submodule not contained in im N contains a vector outside
im N, and hence contains its cyclic submodule. The reverse implication
follows by applying comparability to Av. This is also the elementary
criterion in ARS XI, Proposition 4.6(a), printed p. 387.

Consequently failure of the waist condition is witnessed by a vector v
satisfying

```text
rank [N,v] > r,
rank [C_X(v),N] > rank C_X(v).
```

Each rank comparison is a finite Boolean combination of polynomial
equations and inequations. Project this bad incidence set along v and
subtract its image from Z_(n,r). Call the resulting set Y_(n,r).
Its points are exactly modules together with a framed proper waist of
dimension r.

Section 5 gives an explicit finite algorithm for this projection and
complement. In particular, this construction uses the actual image;
substituting its Zariski closure would change the answer.

## 3. The exact dimension inequalities

Let E_X:Mat_n(k)->Mat_n(k)^D be the linear map

```text
T |-> (T X_i - X_i T)_i.
```

Its kernel is End_A(M_X). For 1<=s<=n^2 define the constructible set

```text
Y_(n,r,s) = { (X,N) in Y_(n,r) : dim ker E_X=s }.
```

This adds just the rank condition rank E_X=n^2-s. Then the criterion is:

**A has finitely many isomorphism classes of modules with proper waists
if and only if**

```text
dim Y_(n,r,s) <= n^2 + r^2 - s
```

**for every 2<=n<=B, 1<=r<n, and 1<=s<=n^2.**

Empty sets automatically satisfy the inequality. The construction of
these sets and the dimension calculation are effective; thus this is a
finite test on the algebra, not a remaining module quantifier.

## 4. Proof of the orbit criterion

The connected group G=GL_n(k) times GL_r(k) acts by

```text
(g,h).(X,N) = ((g X_i g^(-1))_i, g N h^(-1)).
```

Its orbits on Y_(n,r) classify modules with a chosen waist of dimension
r. Any two waists in one module are comparable. If they have the same
dimension, they are equal. Thus a module has at most one waist of each
dimension, and at most n-1 proper waists in total. It follows that
finiteness of the desired module classes is equivalent to finiteness of
G-orbits on all the finitely many sets Y_(n,r,s).

Every automorphism of M_X preserves its waist of dimension r, by this
uniqueness. Because N has full column rank, the required matrix h is then
uniquely determined by g. The stabilizer of (X,N) is therefore
isomorphic to Aut_A(M_X). This is the nonempty open set of invertible
elements in the s-dimensional vector space End_A(M_X), so it has
dimension s. Every orbit in Y_(n,r,s) has dimension

```text
d = n^2+r^2-s.
```

We use the following elementary orbit fact. If a connected algebraic
group acts on a constructible invariant set W and every orbit has the
same dimension d, then W has finitely many orbits if and only if
dim W<=d. The forward implication follows from dimension of a finite
union. For the reverse implication, the closure of each orbit is
irreducible of dimension d, and hence is an irreducible component of
the closure of W. An orbit is open in its own closure. Two distinct
orbits cannot have the same closure, since their nonempty open subsets
of that irreducible closure would intersect. There are only finitely
many irreducible components, proving finiteness.

Apply this fact to Y_(n,r,s). Together with the length bound and the
finite list of waist dimensions, it proves both directions of the
criterion. No quotient variety or invariant-ring finite-generation
assumption is used.

## 5. Explicit elimination of the vector quantifier

Here are finite polynomial operations implementing Section 2. Write
every constructible set as a finite union of clauses

```text
f_1=...=f_m=0,    g!=0.
```

Several inequations are combined by taking their product. Intersections
and complements are computed by finite Boolean distribution. It remains
to project one coordinate y from a clause with other coordinates x.

Choose D_0>=max(1,deg_y f_i), and put E_0=deg_y g, discarding a clause
with g identically zero. For every specialization of x to k:

```text
there is y with all f_i(y)=0 and g(y)!=0
    <=> g(y)^D_0 does not belong to the ideal (f_i(y)) in k[y].
```

To see this, if some specialized f_i is nonzero, its common-root
polynomial h=gcd(f_i) has degree at most D_0. All roots of h are roots
of g if and only if h divides g^D_0, including multiplicities. This is
exactly membership in the principal ideal (h)=(f_i). If every f_i is
zero, membership fails precisely when g is a nonzero polynomial; over
the infinite algebraically closed field this is precisely when some y
avoids its roots. Constant f_i or a specialized zero g give the same
equivalence.

This membership question has a uniform coefficient bound. Set

```text
T_0=D_0 E_0,     b=max(T_0,D_0-1).
```

Whenever g^D_0 is in (f_i), it can be written sum_i u_i f_i with
deg u_i<=b. For a proof choose a nonzero f_0 of degree delta. If
delta=0 the assertion is immediate. Otherwise reduce all multipliers
for i!=0 modulo f_0, so they have degree below delta. The remaining
difference, divisible by f_0, has degree at most
max(T_0,D_0+delta-1). The multiplier for f_0 therefore has degree at
most max(T_0-delta,D_0-1)<=b. If every f_i is zero, membership can
only hold for the zero target and has the zero representation.

Form the coefficient matrix A(x) whose columns are the polynomials
y^j f_i(x,y), for 0<=j<=b, in the monomial rows of degrees
0,...,b+D_0. Let c(x) be the coefficient column of g(x,y)^D_0.
The projected clause is exactly

```text
rank [A(x),c(x)] > rank A(x).
```

To express this as clauses, for every possible rank q impose vanishing
of all (q+1)-minors of A and require one (q+1)-minor of [A,c] to be
nonzero. Adjoining one column increases rank by at most one, so these
conditions force rank A=q and rank [A,c]=q+1. Their finite union gives
the image. This description remains valid where leading coefficients
specialize to zero; no division by a parameter was used.

Apply this elimination one coordinate at a time. Along with finite
Boolean operations, it explicitly computes Y_(n,r,s).

For its dimension, a basic clause f=0,g!=0 is isomorphic to the affine
variety with ideal (f,tg-1). Compute a Gröbner basis of this ideal.
Its Krull dimension equals that of its monomial initial ideal; the latter
is the number of variables minus the smallest size of a variable set
meeting the support of every monomial generator. This is a finite
calculation. Take the maximum over the clauses. A unit ideal is empty.
These standard Gröbner dimension operations use neither factorization
of the module varieties nor an isomorphism oracle.

All operations terminate. For input over a coefficient subfield K of k,
the construction can be done over K with its geometric meaning over k.
Ideal membership and dimension are preserved by field extension; the
root argument is applied over the algebraically closed field k.

## 6. Implementation and mathematical checks

The reusable polynomial routines are in
[constructible_sets.py](../../../lib/constructible_sets.py).
They implement the exact projection above over QQ, Boolean operations,
and localized-ideal dimension. The
tests include a projection
with a missing point, leading-degree collapse, exclusion of a multiple
root, nilpotent equations with empty localization, and roots that exist
over C but not QQ. All eight tests pass.

The [P9 experiment](../../../experiments/finite-waist-type/proper_waist_finiteness.py)
constructs the waist locus for all dimension-(1,1) representations of
the one-arrow and two-arrow quivers. In the usual fixed-vertex-space
coordinates, the framed sink waist has parameter t!=0.
For one arrow with coefficient a the locus is a*t!=0, of dimension 2.
For two arrows with coefficients a,b it is t!=0 and (a,b)!=(0,0),
of dimension 3. The source-waist locus is empty in both cases.

Here the change-of-basis group has dimension
1^2+1^2+1^2=3, and the endomorphism dimension on either nonempty
waist locus is 1, so the orbits have dimension 2. Fixing the vertex
spaces replaces n^2 by sum_v d_v^2 in both the group and the dimension
comparison: allowing the idempotent decomposition to move adds
n^2-sum_v d_v^2 to both sides. Thus this is the same criterion.

For the one-arrow algebra the exact bound B is 2. The other
length-two dimension vectors give semisimple modules, which have no
proper waist. This is therefore a complete positive example. For the
Kronecker algebra the dimension excess already proves infinitude:
the modules with arrow coefficients (1,lambda), lambda in k, are
pairwise nonisomorphic and have a simple socle as proper waist.

QPA independently computes the full submodule lattices and endomorphism
spaces for all these dimension-(1,1) representations over F_3 and for
the two remaining length-two dimension vectors. All 16 module checks
agree with the symbolic predicates. The algebra length bounds were
also computed over QQ. See the
[computation record](../../../results/finite-waist-type/proper-waist-finiteness.md).
The proof, not the finite-field checks, covers arbitrary algebras and
algebraically closed fields.

The authoring-agent audit checked the distinction between module
classes and framed pairs, uniqueness of a waist of fixed dimension,
the stabilizer dimension, nonclosed constructible sets in the orbit
argument, exact projection rather than closure, specialization of
leading coefficients, the multiplier degree bound, localization,
the vector-space dimension bound, and the separation of coefficient and
geometric fields.

## 7. Literature boundary

The exact book question and its initial status audit are in
[QUESTIONS.md](../../auslander-reiten-smalo-book-problems/QUESTIONS.md) and [STATUS.md](../../auslander-reiten-smalo-book-problems/STATUS.md).
The length bound above is a checked literature theorem. ARS XI,
Exercise 16 on printed p. 404 also records boundedness, but boundedness
alone is not finiteness of isomorphism classes.

Green, *A note on modules with waists*, Illinois J. Math. 21 (1977),
385--387, was read from the Benson copy. Its main theorem treats the
shape of waist modules when the algebra is representation-finite;
its corollary concerns algebras for which every indecomposable is
simple or has a waist. These statements do not answer P9.

The current [author publication list](https://yunus.hacettepe.edu.tr/~keskin/Makale/Derya.htm)
still describes D'Este--Kaynarca--Keskin Tütüncü,
*Some Algebras With Finitely Many Modules Having Proper Waists*, as
submitted (2025). No public manuscript was located.

After local catalog and internal resolution searches, the command
`uv run python tools/reference_citations.py doi:10.1215/ijm/1256050749 --json`
completely paginated Semantic Scholar (18 results) and OpenAlex
(19 results), yielding 21 deduplicated leads. The checked source
neighborhood and exact-statement searches supplied no matching general
criterion. Citation coverage and the unavailable manuscript prevent a
certified publication-novelty claim.

## Canonical implications

Add Claim 1 and record P9 as resolved at `proved/agent` for
finite-dimensional algebras over algebraically closed fields, in
algorithmic form. Preserve the arbitrary-Artin-ring boundary. The
third union-campaign target is resolved at its allocated scope.
