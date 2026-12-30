# Building a counterexample by deciding what syzygy should do

A guide for a reader of Auslander, Reiten and Smalø, updated 25 December 2026

With a unit of infinite order, including characteristic zero,
start with [the constant diagram on one cycle](../auslander-reiten-counterexample/CUBE.md).
[Why change a period by a two-extension?](../auslander-reiten-counterexample/ORDINARY-ARC.md)
gives the comparison with the proof using periods. The
construction below also treats arbitrary fields and the
other homological conjectures.

The [second guide](ONE-ORBIT.md) explains how to construct
an algebra on which one resolution accounts for every
indecomposable counterexample to Tachikawa II. A [third
guide](CHOOSING-EXCEPTIONS.md) explains how to prescribe a whole
category of exceptions. For a different starting point
one can [change the field](../auslander-reiten-counterexample/CHANGING-FIELDS.md) or [vary the multiplication
table](../auslander-reiten-counterexample/MOVING-THE-TABLE.md).

Start with a circle with one marked point and n other points.
Delete the last unmarked point. Repeat. The process lasts n
steps before only the marked point remains.

**Can this be the rule for taking a projective cover and then
its kernel?** If so, arbitrarily long finite projective
resolutions would follow from the existence of arbitrarily
large circles. We could start with a category of very simple
representations, specify an operation on it and build the
algebra whose syzygies perform that operation.

The answer is yes. Over every field the construction below
gives a **single finite-dimensional algebra with two simple
modules** and finite left modules L₀,L₁,… such that

    L₀ is nonzero projective,       Ω L_{n+1} ≃ L_n,
    pd L_n = n,                     c(n+1) ≤ dim L_n ≤ C(n+1)

for some constants c,C>0. On the right, every module of finite
projective dimension is projective. Two is the smallest
possible number of simple modules.

There is a second way to use the circle. **Insert** a point.
Now the first object is missing from the image. Under suitable
conditions, this gives an exact complex of projectives when
we take Hom into the regular module. This is how we get to the
Nakayama and Auslander–Reiten conjectures. A related
construction uses a whole category embedded inside itself to
reach the Gorenstein symmetry conjecture.

The new arguments here have status `proved/agent`. They have
no independent audit or owner check. The repository already
has refutations of these conjectures. The aim here is to
explain how to generate examples and to isolate the additional
properties we can control. I make no claim of priority.

The first four sections use only projective covers, matrices,
quivers with relations and the basic idea of tensor product.
The later sections recall the additional ideas they use.
Links lead to proofs, including the steps that use more
advanced methods. All dimensions are over the given field k.
Modules are finite-dimensional left modules unless specified.
Multiplication of paths is in composition order.

## 1. What would make the finitistic dimension infinite?

For a module M take a projective cover P→M. Its kernel is
ΩM, the first syzygy. Then take a cover of ΩM, and so on.
The projective dimension pd M is the first n for which ΩⁿM
is projective, if there is one. The little finitistic
dimension of A is

    sup { pd M | M is a finite A-module and pd M is finite }.

One module of infinite projective dimension contributes
nothing to this supremum. What we need is one algebra on
which we can stop after any prescribed number of steps.

Imagine a semisimple category with infinitely many simple
objects C₀,C₁,… and an exact operation T such that

    … → C₃ → C₂ → C₁ → C₀ → 0.

Here each arrow records applying T to an object. Distinct
simples have no nonzero maps between them. If a construction
X sends C₁ to a nonzero projective, C₀ to zero and satisfies

    Ω X(V) ≃ X(TV),

we can set L_n=X(C_{n+1}). The desired assertion about pd
then takes one line of induction.

Why use infinitely many simple objects as input? On a finite
length category with only finitely many simples, any exact
endofunctor kills all the objects that it eventually kills
within a common number of steps. Indeed each composition
factor of such an object must eventually be killed. Take
the maximum time for the finitely many simple types that
are killed, and use exactness again. This obstruction
disappears if we use an infinite-dimensional input algebra
with a **finite presentation**. A finite presentation means
finitely many generators and equations, while their products
can span an infinite-dimensional space.

There are two things to prove. We must describe the entire
list of circles by finitely many matrix equations. We must
then explain how a finite-dimensional algebra can implement
a prescribed operation by taking kernels.

## 2. A small example you can calculate by hand

First try a different rule. Start with any scalar λ and
replace it by λ². We will build a module X_λ with

    Ω X_λ ≃ X_{λ²}.

Use two vertices, 0 and 1. Put a loop d at 0, two loops
u₀,u₁ at 1, and two arrows z,x from 0 to 1. The only
nonzero products of two arrows are

    z d = u₀ z = c₀,       u₀ x = u₁ z = c₁,       x d = u₁ x = c₂.

Here c₀,c₁,c₂ name three independent paths modulo the
relations. Set every product of three arrows to zero.
Write e_i for the identity path at i.

At 0 put a vector v. At 1 put a basis w,r₀,r₁,r₂.
The only nonzero actions on these basis vectors are

    z v = r₀,              x v = r₂,
    u₀ w = r₁−λ r₀,        u₁ w = r₂−λ r₁.

Thus the radical of X_λ is spanned by the three r's and
the top has generators v,w. The cover is A e₀ ⊕ A e₁.
Its kernel contains d,c₀,c₁,c₂ in the first summand and

    w' = (x−λ² z, −u₁−λ u₀).

Why λ²? The two equations at w give the cancellation

    (r₂−λ r₁) + λ(r₁−λ r₀) = r₂−λ² r₀.

These five vectors are independent and fill the kernel since
the cover has dimension ten. Now apply the arrows to d,w'.
We obtain

    z d = c₀,              x d = c₂,
    u₀ w' = c₁−λ² c₀,      u₁ w' = c₂−λ² c₁.

Those are the defining formulas again with λ replaced by λ².
This is the calculation that suggested trying to prescribe
much more complicated operations.

The [general version](notes/2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md)
starts with any tuple of square matrices on a common space
V. Replace them by matrices of noncommutative polynomials
in the tuple, possibly acting on several copies of V. There
is a two-simple algebra with radical cube zero on which
**one** syzygy does this. The proof makes a separate position
for each partial word, as r₁ did in the example. One can
also recover the original tuple up to isomorphism from the
module, and indecomposability is preserved.

This example runs forever. Squaring zero still leaves a
one-dimensional space with an operator on it. For finite
resolutions the **space itself** must be allowed to disappear.

## 3. Two ways of walking around a circle

We want C_n to have dimension n+1. Give it one root vector
and n state vectors. Let W advance once around the cycle

    root → 1 → 2 → ⋯ → n → root.

The marked root is important. If we merely ask for an
invertible matrix, we get many other representations, and
the matrix by itself gives us no distinguished position
to delete.

Take **two copies of the states** and keep one common root.
Here are two ways to visit them for n=3, using a,b as the
names of the copies.

    root → a₁ → b₁ → a₂ → b₂ → a₃ → b₃ → root
    root → a₁ → a₂ → a₃ → b₁ → b₂ → b₃ → root

There is exactly one relabelling taking the first tour to
the second and fixing the root. Put this relabelling into
the data as another matrix. Asking that it intertwine the
two tours takes a fixed number of equations, whatever n is.

### The actual equations

Allow arbitrary vector spaces E at the root and B at the
states, and an invertible block matrix

    W = ( r  b )
        ( c  d )

on E⊕B. On E⊕B⊕B let W₁,W₂ act on E and the indicated
copy, leaving the other copy fixed. The consecutive tour
is W₂W₁. The alternating tour is

    R(a,s,t) = (r a + b t, c a + d t, s).

Take an invertible J on B⊕B. Require

    (1_E ⊕ J) R = W₂ W₁ (1_E ⊕ J).

Also require 1−J₁₂ and 1−(J⁻¹)₂₁ invertible on B.
Subscripts indicate blocks. On a cycle each subtracted
operator is nilpotent. One strictly increases a position
when nonzero, and the other strictly decreases it.
For any requested inverse we may introduce another letter
and write the two equations for an inverse. These data
therefore describe modules over a finitely presented
algebra Λ, with the two vertex projections onto E and B.

### Why the equations work

The root entry of the comparison says r²=r. The two
invertibility tests force the image of r to split off,
with W the identity there. This gives a direct sum of
copies of C₀. On what remains, r=0. Write c' for the
root-to-states entry of W⁻¹. Then b c'=1_E and

    B = ker b ⊕ im c'.

This displays the state just before the root. Using that
copy of E as the recovered root and ker b as the states
gives the shorter representation. Reinserting the state
is inverse to this operation. The [change of coordinates
in the proof](notes/2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md#4-insertion-and-deletion-on-the-whole-category)
checks the comparison matrix too. In particular the
underlying space after deletion is B, and the maps are
natural on all intertwiners. Taking the space at a vertex
is exact.

Could we finish with E=0 and some states still left?
Then d is invertible, and J must give a similarity between

    ( 0  d )      and      ( d  0 ).
    ( 1  0 )               ( 0  d )

On a nonzero finite-dimensional space this is impossible.
The square of the first matrix is the second. The even
and odd parts of any polynomial annihilating the first
must vanish separately, by looking at diagonal and
off-diagonal blocks. So its minimal polynomial has twice
the degree of that of d. The second matrix has precisely
the minimal polynomial of d.

Consequently every nonzero finite-dimensional input loses
dimension. Splitting off the length-zero part and repeating
shows that **every finite module is a direct sum of the
C_n**. On arbitrary modules the splitting and deletion give
an equivalence

    Λ-Mod ≃ k-Vect × Λ-Mod.

Here the two factors record the removed copies of C₀ and
the shortened module. In this example each finite simple
is even projective and injective. The operation T on the
second factor will produce the unbounded resolutions.
[Full proof](notes/2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md)

## 4. How one syzygy implements a rule

Here is the general result used for the circle. Suppose
R is a finitely presented algebra and T is given by tensoring
left R-modules with a fixed bimodule that is finitely generated
projective as a right R-module. In matrices this has a concrete
meaning. Start with r copies of V, take the image of a fixed
idempotent matrix over R acting there, and give this image
its new operators by fixed matrices over R. The idempotent
condition guarantees a direct summand and the construction
is exact. In the circle example r=1 and the idempotent is
the projection onto the state space.

There is a finite-dimensional algebra A, independent of V,
and an exact construction of A-modules M(V). Write X(V)
for the fourth syzygy of M(V). Then

    Ω X(V) ≃ X(TV),                   dim X(V) is comparable to dim TV.

Comparable means bounded above and below by fixed positive
multiples, even when TV=0. If t is the last index for which
T^t V≠0, the projective dimension of M(V) is 2 when t=0
and t+3 when t≥1. If no iterate of a nonzero V is zero, the
projective dimension is infinite. One may use two simples
with radical eighth power zero or three with radical fifth
power zero. There is a [separate construction](notes/2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md)
with 43 simples and radical fourth power zero. None of
these counts bounds the total dimension of the algebra by
a small number.

Taking R=Λ and V=C_{n+1}, we obtain t=n+1. Thus

    L_n=X(C_{n+1})    has pd (n+1)+3−4=n,       Ω L_{n+1}≃L_n.

This proves the claimed failure of the little finitistic
dimension conjecture from a rule on a semisimple category.
For the lower bound on the number of simples, a basic
finite-dimensional algebra with only one simple is local.
A last nonzero differential in a minimal resolution of
positive finite length would be an injection between free
modules with all entries radical. It kills a nonzero element
of the last nonzero radical power in a source summand, a
contradiction.

### Why a finite presentation is enough

Here is the architecture of the proof. First arrange that
all equations have degree at most two, by giving names to
intermediate products. Write x₀=1 and x₁,…,x_m for the matrices.
Consider a quiver with arrows a_i from 0 to 1 and b_j from 1
to 2, one of each per matrix, including the identity.

For every equation ∑ f_{ij} x_i x_j=0, record its coefficient
array. Include the equations x_i x₀=x₀ x_i. Use independent
arrays as coordinates for the paths from 0 to 2. In the
coordinate for f, give the path b_j a_i the value f_{ij}.
This defines an ordinary algebra Γ with three simples and its
projectives P₀,P₁,P₂. Now form the sequence

    P₂ ⊗ V  →  P₁ ⊗ V  →  P₀ ⊗ V,

using the sum of b_j with coefficients x_j, then the sum of
a_i with coefficients x_i. The products of the differentials
are zero precisely by the matrix equations. At vertex 2,
a vector (v₀,…,v_m) in the middle kernel has v_i=x_i v₀
by the extra equations. These are exactly the vectors in
the image on the left. Checking the other two vertices is
immediate from x₀=1. Thus these three terms already form a
resolution of their cokernel. The input matrices can be read
back from the kernel of the joint map by the first arrows.

### Where the rule enters

Take a Γ-bimodule I and put A=Γ⊕I, multiplying by the
prescribed bimodule actions and with I²=0. Each projective
A e_i consists of a copy of P_i and an extra part I e_i.
Apply the same two matrices of differentials to the extra
parts. We can choose I so that their homology gives two
copies of the output, one in degree zero, one in degree
one. They have two different labels. We use the product
ring R×R as input to distinguish them. On the next
application only the first label feeds the rule.

This is the main technical step. One copy is easy to put
at the end of a presentation. To place a representation
**in the middle**, give the source a free choice of maps
out of a projective and the target a free choice of maps
into an injective. Impose the target equations by taking
a kernel and identify the source vectors by taking a
quotient. The [three-term formula](notes/2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#middle-homology)
does this with fixed modules and varying differentials.
Extra exact sequences complete the coefficient spaces
to free modules. [Simultaneous linearization](notes/2026-12-24-025647-lifting-three-term-complexes-through-a-presentation.md)
replaces products by linear equations, keeping the two
differentials composable with product zero.

To see how the lengths arise, resolve each output by its
three projectives. Attach those terms to the previous
ones by maps into I. The new maps compose to zero because
I²=0. Each new resolution accounts for exactly the homology
left by the previous extra parts. Here are the nonzero
columns before the input disappears.

| Input | First copy occupies degrees | Second copy occupies degrees |
| --- | --- | --- |
| V | 0,1,2 | none |
| TV | 1,2,3 | 2,3,4 |
| T²V | 2,3,4 | 3,4,5 |
| TʲV for j≥1 | j,j+1,j+2 | j+1,j+2,j+3 |

Every map is radical, so this is minimal. The last entry
of the table gives t+3. From degree five onwards the table
with its maps repeats one step earlier for TV. This proves
the assertion about X(V). Finally one can identify vertices
0 and 2 by allowing just enough extra paths for the new
spaces in the resolution to occur in identity pairs.
[Proof including the two-vertex multiplication and resolution](notes/2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md)

### Can other long resolutions appear by accident?

There is a way to control every finite resolution. Add
two very simple tests which vanish on the three-term
resolutions above. In the resolution of any module of
finite pd, failing a test would put a simple of infinite
pd into a syzygy as a direct summand. That is impossible.
The tests force the constant coefficients in the recovered
column to be invertible. This is exactly what makes the
kernel at vertex 2 a graph again.

As a result, any sufficiently late part of any finite
resolution gives a terminating input to T. Each further
step applies T. In particular there is a uniform bound on
finite projective dimensions if and only if there is a
uniform bound on the number of steps among terminating
finite inputs. The corresponding statement holds separately
for arbitrary modules. This answers the question of extra
long resolutions, without classifying the modules themselves.
[Proof for all resolutions](notes/2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md)

Here is a distinction this explains. Replace deletion by
taking **two copies** of the shortened module. Arbitrarily
long finite resolutions still exist. But if a sequence of
nonzero finite modules continued backwards forever under
this rule, the dimension of any one would be divisible by
every power of two. The converse using the two tests proves
that no infinite sequence of actual finite syzygy predecessors
of a nonzero projective exists in the new algebra. With one
copy we built such a sequence explicitly. Both algebras
have infinite finitistic dimension.

### A small change giving a much harder question

A circle can store an integer. It has n unmarked points
when the integer is n. In addition to deleting a point
we can insert one, and we can tell whether we are at zero.
Indeed in §3 the projection to the part of length zero
is a fixed idempotent. All these operations are exact
tensor operations, so we can use any of them in T.

Take two circles by using two commuting copies of the
algebra in §3. Allow finitely many control states by
taking a finite product of copies of this tensor product.
A simple representation is specified by the control state
and two lengths n,m. It has dimension (n+1)(m+1).
In one state we can increase n and go to another state.
In a second we can branch according to whether m=0,
decreasing m if it was positive. At a halt we send the
representation to zero.

Here is a small example with two states, “run” and “halt”.
While n>0, decrease it by one, keeping m fixed. At zero
move to halt. The configurations from (2,0) are

    run(2,0) → run(1,0) → run(0,0) → halt(0,0) → zero.

For the module M at the start of §4 the construction
gives projective dimension 6, three plus the number of
arrows to the halt configuration. Continuing to allow
increments as well gives far more freedom. A fixed
two-counter program can simulate an arbitrary computation
by encoding its input in the first counter. For instance,
several counters can be stored in the exponents of
different primes in one integer. Increment multiplies
by a fixed prime and a test with decrement uses quotient
and remainder, using the second register as spare.

For the resulting **one fixed algebra with two simples**,
there is no algorithm to decide whether the projective
dimension of an input module is finite, even on the
specified inputs with matrices over the prime field.
Nevertheless for some constant c, on the test modules
and on every module of finite pd,

    dim Ωⁱ M ≤ c(i+1)² dim M.

In the input operation this is just the bound on the
product of two counter sizes, each increasing by at most
one per step. Thus even a polynomial bound on the sizes
of all intervening syzygies does not bound the running
time by a computable function of the initial size.
[Two counters and projective dimension](notes/2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md)

One can also see individual steps with one fixed target
Y of dimension three. Mark some control states. With
δ_j=1 when time j is marked and zero otherwise, and
δ_{−1}=0, the construction gives

    dim Extⁱ(M,Y)=δ_i+δ_{i−1}.

The dimensions recover the whole record by successive
subtractions. With three simple modules even the quiver
of configurations and its paths can be seen in a full
subcategory closed under extensions, kernels and cokernels.
[Recovering the computation in Ext](notes/2026-12-24-141130-a-computation-as-a-wide-subcategory-and-as-binary-ext-dimensions.md)

## 5. What would make Auslander–Reiten fail?

The Auslander–Reiten conjecture for A asks whether a finite
module U with

    Extⁱ_A(U,A)=0     and     Extⁱ_A(U,U)=0         for every i>0

must be projective. There is a particularly convenient way
to make both vanishings. Find a nonzero **injective simple**
U with

    Hom_A(U,A)=0     and     Extⁱ_A(U,A)=0         for every i>0.       (∗)

We call the condition in (∗) infinite grade. Injectivity
gives all the self-extension vanishings. Hom(U,A)=0 rules
out projectivity, since every nonzero projective embeds
in some finite sum of copies of A.

This would also refute two conjectures about A.

* Strong Nakayama asks that every nonzero module have a
  nonzero Hom or Ext into A in some nonnegative degree.
* Generalized Nakayama asks this for every simple. For a
  simple U its injective envelope occurs in the minimal
  injective resolution of A precisely when one of the
  groups in (∗) is nonzero. Indeed the differentials in
  that resolution kill the socles.

For Kronecker the [ordinary construction](../auslander-reiten-counterexample/ORDINARY-ARC.md) in
characteristic zero gives a counterexample by taking two
syzygies. That example also satisfies [the extra dual test](../auslander-reiten-counterexample/notes/2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#two-arrows-with-no-appeal-to-translation-theory)
for [passage to (∗)](../auslander-reiten-counterexample/notes/2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md#6-from-the-comparison-to-ordinary-modules).
Here we work directly towards (∗) over arbitrary fields.
Recall that the finite resolutions came
from a rule with a last step. For (∗), arrange a rule
which goes forward forever, recovers its input on taking
a step back, and **has nothing before the first term**.

### Why that condition makes a dual resolution exact

It is useful to understand the pattern of maps before
looking at the matrices. Begin with a list E₀,E₁,… and
an operation F with F E_i=E_{i+1}. Suppose there is a
backwards operation G with a natural correspondence

    maps from G X to Y   ≃   maps from X to F Y.

Such a pair is called an adjoint pair. Suppose also that
G E₀=0 and that the natural maps G F E_i→E_i are
isomorphisms. For an object C we then have

    maps from E₀ to F C = 0,
    maps from E_{i+1} to F C ≃ maps from E_i to C.

These formulas are the point. Form the square-zero extension
as before, with C the regular object of the auxiliary algebra
and F C the added part. In the dual of the resolution the
terms come in two columns, maps into C and maps into F C.
The first term in the second column is zero. Every remaining
term there pairs isomorphically with the preceding term
in the first column. Hence the dual complex is exact.

For the actual theorem this argument must work for extension
groups too, and the objects are allowed to be complexes.
One uses the complex of all maps, whose cohomology gives
the usual Hom and Ext groups for modules. A pairing is good
enough if it induces isomorphisms on all these cohomology
groups. There is a short [dimension-shifting proof](../auslander-reiten-counterexample/notes/2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#1-the-regular-dual-by-dimension-shifting).
For each Y on the orbit use the exact triangle linking the
induced object to Y and FY. Restrict a map into the regular
module to the original algebra and project to the added part.
In each degree the kernel of this operation vanishes if it
vanished one degree lower at FY. Start in negative degrees
where all these groups are zero. At Y=E₀ the added part
receives no maps, proving (∗).

### Why the construction needs complexes

The insertion rule of §3 really has a backwards operation.
But there is a problem with putting it unchanged on an
algebra with finitely many simples. Suppose the operations
act linearly on a finite-dimensional space of classes, and
the first class v lies in the image of every power of G,
while Gv=0. The descending sequence of images of G stabilizes.
On the stable image G is surjective and hence invertible.
Therefore v=0.

For modules the class records the multiplicity of each simple
composition factor. A nonzero module cannot have zero class.
For a complex the class is the alternating sum of the classes
of its cohomology modules. Two equal contributions in
consecutive degrees cancel. A nonzero complex **can** have
zero class. This explains why there is a step between a
circle and the ordinary module we want.

### What is proved for circles

The insertion used for this proof is a **variant** of §3.
The bare permutation gives the two tours again. To control
the extensions we use extra matrix entries and relations
whose values on the chosen cycles are specified in the
[construction](notes/2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md#1-the-rule).
One can describe the same representations with the last
state displayed separately. This gives the backwards step.
The origin is distinguished by a test that disappears
under this step. A finite diagram of complexes implements
the adjunction and the cancellations above. The lifting
from the two descriptions to a finite diagram is one of
the substantial parts of the proof and uses earlier work
in the repository.

One can see exactly how asymmetric the hypotheses are.
The resulting E₀ has a nonzero map to its own shift by
three. For n>0 there are no maps from E₀ to any shift of
E_n, while the space of maps from E_n to E₀ shifted by
two has dimension n². Thus the first object is allowed to
have self-extensions, and there can be many extensions in
the reverse direction. We get a nonzero complex of infinite
grade with positive self-maps still present.
[The two orders and the extension calculation](notes/2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md)
· [What is needed to perform the lift](notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md)

In characteristic zero one can make the comparison with
a single matrix equation. One scalar in it must avoid
the eigenvalues of a list of integer matrices whose rows
are differences of two coordinate rows. Over the complex
numbers every such eigenvalue has absolute value at most
two, by looking at a coordinate of largest absolute value
in an eigenvector. Thus 3 works over the rationals. The
[one-equation proof](notes/2026-12-24-142341-one-comparison-equation-and-a-scalar-test-for-losing-the-first-term.md) explains the extension calculation
and why this test is sufficient. The earlier variant
above works over every field.

### A different starting point in characteristic zero

If the main question is how to **find** a rule for (∗),
I would start here. Recall the Kronecker quiver with two
arrows from P to Q. Add an arrow back for each one. Write
a₁,a₂ for the forward maps and b₁,b₂ for the return maps.
Seek representations satisfying

    b₁a₁ + b₂a₂ = t I_P,          a₁b₁ + a₂b₂ = (t+1) I_Q.

Why the difference of one? Summing traces gives

    t dim P = (t+1) dim Q.

So if the two dimensions differ by one, say (n+1,n),
we should take t=n. The representation at n=0 is just
(k,0). Can we build all the others without solving a new
system each time?

Write A=(a₁,a₂) and B=(b₁,b₂)ᵗ. Whenever t+1 is
invertible, AB=(t+1) I_Q splits off Q from P⊕P. Take
the other summand K=ker A. Write i for its inclusion
and p for its projection, so

    ip = I − BA/(t+1).

Use (K,P) as the next pair of spaces. The two components
of i are the new forward arrows. The two components of
(t+1)p are the return arrows. The first relation now
reads (t+1)pi=(t+1)I_K. For the second, sum the diagonal
blocks of (t+1)ip. The answer is

    2(t+1) I_P − (b₁a₁ + b₂a₂) = (t+2) I_P.

So taking the complement advances t by one. For example,
the first step gives (k²,k) with the coordinate projections
and inclusions. The next kernel has dimension 2·2−1=3.
The inverse operation takes the complementary summand
again. It requires the **new** parameter to be invertible.

Here is what turns this example into a construction.

* Allow t to act as an endomorphism commuting with every
  arrow. We have a single quiver algebra. The same formulas
  give an equivalence between all its modules where t+1
  is invertible and all its modules where t is invertible.
  In particular they work on arbitrary extensions. The
  [proof](../auslander-reiten-counterexample/notes/2026-12-25-001333-a-doubled-kronecker-reflection-gives-the-origin-for-arc.md) exchanges the two new
  arrow labels to include a weighted version.
* The backwards step starts by inverting t. Any module
  with Q=0 has t=0. It therefore becomes zero, including
  our entire starting representation. On all subsequent
  terms t is invertible in characteristic zero.
* The [passage to a finite diagram](../auslander-reiten-counterexample/notes/2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md)
  uses four copies of the pair of vertices. It needs a
  check on normal forms for paths, performed once for
  the algebra. A further [localization just at Q](../auslander-reiten-counterexample/notes/2026-12-25-002010-inverting-the-parameter-at-one-vertex-suffices-for-a-single-copy.md)
  lets us keep this diagram and add the same three-vertex
  auxiliary as before by tensor product. The adjunction
  acts on complexes over a directed algebra on 8·3=24
  vertices. The final ordinary algebra can be much larger.

This replaces the calculations comparing extensions for
two orders around a circle. We still need to lift the
operations to finite complexes, cancel the dual resolution
and carry out §6. In characteristic p the displayed rule
fails when t=p−1. The weighted version works if the field
has a unit of infinite multiplicative order. The circle
construction continues to work over every field.

### Any acyclic quiver of non-Dynkin type

There is a much wider source of examples. Take **any finite
connected acyclic quiver of non-Dynkin type** and choose any
source p. Work first in characteristic zero. The elementary
operation is to reflect at a sink. Replace its vector space by
the kernel of the map into it from the sum of its neighbors,
counting one copy per arrow. Reverse the arrows using the
coordinate projections of the kernel. Visit each vertex once
in sink order, ending at p. The orientation returns to the
original one. This is the positive Coxeter functor.

For instance, take four leaves pointing into a center c, and
choose one of the leaves as p. Start with just k at p. Reflect
at c, then at the four leaves with p last. At c the first
kernel is k. At p the new kernel is zero. At each other leaf
it is k. Here are the first few full turns.

    turn     c     p     each other leaf
      0      0     1            0
      1      1     0            1
      2      2     2            1
      3      3     1            2

Why does this help with ARC? There are two questions. Can we
keep going forever? Can we arrange that the backwards operation
kills everything supported at p? For the second we need control
on extensions, beyond knowing this list of dimensions.

Double the arrows as before. At each vertex i require the signed
sum of walks out and back to act as a central parameter z_i.
Give each edge opposite signs at its two ends. Start with z_p=0
and all other z_i=1. When z_i is invertible, the outgoing maps
give a splitting of the signed incoming row after division by z_i.
Take the complementary summand. This gives the reflection on
the original arrows and tells us what to do on all reverse
arrows. The parameter at i changes sign. Each neighbor adds
the old value of z_i once per edge. On the star this gives

    stage                  c     p     each other leaf
    start                  1     0            1
    after c               −1     1            2
    after all the leaves   6    −1           −2
    after c again         −6     5            4

Only the value **about to be used** needs to be invertible.
The [quiver argument](../auslander-reiten-counterexample/notes/2026-12-25-110518-the-coxeter-functor-of-any-non-dynkin-quiver-gives-a-missing-predecessor.md#1-a-numerical-fact-about-ordinary-reflection)
shows that this value is always a positive integer. It is the
sum of dimensions away from p in a representation obtained by
reflecting a sink simple backwards. Non-Dynkin type makes that
representation survive and prevents it from being supported
at p. Going backwards from the start would require inverting
z_p first. All the walks at p factor through the other vertices,
so this inversion kills every representation supported at p.

This gives both requirements of §5. The same quiver supplies
the infinite sequence and the reason the first term is lost.
The [finite layers](../auslander-reiten-counterexample/notes/2026-12-25-110518-the-coxeter-functor-of-any-non-dynkin-quiver-gives-a-missing-predecessor.md#4-the-finite-layers)
and the passage through complexes in §6 do substantial work
when we ask to keep this particular Coxeter action. For the
Auslander–Reiten conclusion alone there are shorter routes.
One uses a [Kronecker pair inside a tree](../auslander-reiten-counterexample/ORDINARY-ARC.md#7-which-inputs-work).
Another takes [any projective at a vertex](../auslander-reiten-counterexample/ORDINARY-ARC.md#10-starting-from-a-graded-self-injective-algebra)
and uses a grading. Both give ordinary algebras directly.

If the field has a unit s of infinite order, there is also a
[multiplicative construction](../auslander-reiten-counterexample/notes/2026-12-25-111005-multiplicative-middle-convolution-from-any-non-dynkin-quiver.md).
The same positive integer m now asks us to invert sᵐ−1.
At the initial vertex the inverse would have to invert 1−1.
This works even in positive characteristic. Here the proof
uses [diagrams retaining homotopies for their equations](../auslander-reiten-counterexample/notes/2026-12-25-110848-finite-directed-models-for-diagrams-with-central-parameters-and-equations.md)
to control higher extensions.

### Two copies of the hereditary algebra

Can we start with the Coxeter functor alone? Work in
characteristic zero. Let I be the simple at the source p
and Y its first Coxeter iterate. Resolving I gives

    dim Hom(I,Y) − dim Ext¹(I,Y) = dim Y_p − ∑_{p→j} dim Y_j = −1.

The last equality follows from the last reflection at p.
Yet if the backwards operation G of §5 killed I and F took
I to Y, adjunction would give Ext¹(I,Y)=0. The **first step**
already needs extra information.

For a representation M attach a number z_i to each vertex and
consider the linear functional on End(M) given by

    f ↦ ∑ z_i trace(f_i).

Require this functional to be zero. On a vertex simple S_p
this asks just that z_p=0. On an indecomposable with only
scalar endomorphisms it asks that the row z kill its dimension
vector. It is natural to move this row by the inverse of the
matrix moving the dimension vectors. This keeps the pairing
constant.

On the Kronecker quiver with p the source, start with z=(0,1).
After m full turns the row is (−2m,2m+1). It kills (2m+1,2m),
the dimension vector of the m-th iterate. The first coordinate
becomes nonzero and stays nonzero. Only the starting point lies
on the hyperplane z_p=0.

Here is what it costs to make this work for extensions too.

1. Take two copies of the hereditary algebra. Between the two
   copies put a map of representations and a witness that the
   trace condition holds for this map. The precise meaning of
   the witness is a homotopy. Start with the identity between
   two copies of I. The [trace calculation](../auslander-reiten-counterexample/notes/2026-12-25-113707-two-hereditary-blocks-and-the-trace-of-a-coxeter-iterate.md#2-the-trace-parameters)
   lets the derived Coxeter functor act on both copies at once.
   It is invertible everywhere.
2. Construct an operation which kills that initial diagram
   and acts as the identity wherever z_p is invertible.
   Test all vertices away from p, and test the kernel and
   cokernel of the comparison map at p. All give zero on
   the initial diagram. Once z_p is invertible, the only
   diagram passing all the tests is zero. Indeed on p alone
   the trace condition forces the comparison map to be zero
   while the tests require it to be invertible. The
   [proof for complexes](../auslander-reiten-counterexample/notes/2026-12-25-113707-two-hereditary-blocks-and-the-trace-of-a-coxeter-iterate.md#5-the-only-generation-check)
   shows how to build all projectives from the tests,
   allowing direct summands.
3. The [three extra vertices](../auslander-reiten-counterexample/notes/2026-12-25-113414-cutting-off-one-fibre-of-an-orbit-by-clearing-denominators.md#2-the-three-vertices)
   handle direct summands and the alternating-class obstruction
   described above. The only denominators to clear are powers
   of z_p. Follow the resulting operation by an inverse
   Coxeter step. This gives exactly G as required in §5.

The method works more generally. Take a split algebra with
arbitrary relations whose arrows strictly increase in some
vertex order. Suppose a derived autoequivalence given by a
bimodule complex has infinite order on the group of dimension
vectors with alternating signs for complexes. In characteristic
zero [a matrix argument](../auslander-reiten-counterexample/notes/2026-12-25-113852-an-infinite-orbit-on-the-grothendieck-group-suffices-in-characteristic-zero.md) finds a power
of that operation and a coordinate that starts at zero and
never returns. That is enough for the same construction.

### A Kronecker pencil in characteristic zero

We can avoid step 3 and the whole search for a backwards
operation in this case. I would use this route to see how
the hereditary algebra contributes to both extension tests.

Take the Kronecker input above. In a **second** Kronecker
quiver put a line at each vertex. Use the two entries of
the moving row as its arrows. The first few pairs are

    (0,1),    (−2,3),    (−4,5),    (−6,7),    … .

What is the point of the second quiver? A homomorphism
from the pair z to the pair w consists of scalars a,b
with aw−bz=0. A self-extension has two off-diagonal arrow
entries, modulo changes of basis. More generally the
cokernel of (a,b) ↦ aw−bz gives Ext¹ between the two
pairs. Thus different points of the projective line have
**neither Hom nor Ext** between them. Heredity takes care
of all higher degrees. At one point there is just the
identity and one self-extension x, which infinitesimally
moves that point.

Tensor the original representations with these pairs.
The vanishing at distinct points takes care of all the
comparisons between different times. We have to do
something about x. Use the same two copies and the same
trace condition as above. At the initial point the first
entry of the row is zero. A nontrivial first-order motion
makes it nonzero to first order. Thus x cannot lift through
the trace condition. More precisely the extension
calculation gives

    before the trace condition       degrees 0 and 1,
    after the trace condition        degrees 0 and 3.

Why 3? To impose the equation we keep a homotopy for it.
The space of possible errors has two classes, one scalar
u and one multiple xu. The variation of the equation sends
x to u. This uses up both of them. The class xu contributes
in degree 1+2, one extra degree for the homotopy and one
for the obstruction to lifting a map. This is the same
graded answer as for the three-sphere in the join proof.

Now add a square-zero element of degree −1. Resolving
its simple quotient produces a polynomial variable t
of degree two. We can change the equation by a term
involving that element. The entire remaining calculation
is, up to signs,

    x t^m  ↦  u t^m,             t^m  ↦  m xu t^{m−1}.

Every error is hit and just the constants survive. Here
characteristic zero matters even if all the points stay
different. In characteristic p the term tᵖ would survive.
[The equation, its homotopy and the calculation](../auslander-reiten-counterexample/notes/2026-12-25-115911-a-kronecker-pencil-removes-the-lifting-step-in-characteristic-zero.md#3-one-triangular-algebra)

We now have a complex Y with only scalar self-maps in
all degrees together, moving under an invertible operation T.
Here is how to get the regular vanishing too.

* Use T, shifted in degree, as the square-zero ideal of
  a larger algebra R. Give Y zero action by the ideal,
  obtaining M. Its resolution sees Y, TY, T²Y and so on.
  All later terms give zero maps to Y. For the regular
  dual the ideal supplies **one extra step**. Pairing
  that dual with M now compares time zero to times
  1,2,3,… only. This pairing vanishes.
* Take endomorphisms of R⊕M, with the opposite multiplication
  for left modules. There is one new simple at M.
  Factoring through the old projectives is measured by
  exactly that zero pairing, so the new simple has only
  scalar self-maps. Its restriction to the old corner
  is zero. Adjunction now says that it has no maps into
  the regular module in any degree.
* Pass to an ordinary algebra using the change of generator
  in §6 and add one source. This gives the one-dimensional
  injective simple. [The two ring operations](../auslander-reiten-counterexample/notes/2026-12-25-115112-a-moving-exceptional-object-gives-infinite-grade-without-lifting-a-predecessor.md)

The [bound for this route](../auslander-reiten-counterexample/notes/2026-12-25-115911-a-kronecker-pencil-removes-the-lifting-step-in-characteristic-zero.md#7-a-bound-for-the-ordinary-output)
is **16 simple modules at most** for Kronecker and **4n+8**
for an n-vertex Euclidean quiver, so 28 for the four-leaf star.
These numbers count simples of the final ordinary algebra.
They give no small bound on its vector space dimension.
For other hereditary inputs the same bound applies over a
field where a suitable two-dimensional invariant space of
rows exists. A finite extension and descent suffice in
general, with a cost in size. The [pencil argument](../auslander-reiten-counterexample/notes/2026-12-25-115911-a-kronecker-pencil-removes-the-lifting-step-in-characteristic-zero.md#6-finding-the-pencil)
applies also to the split directed algebras above.

### Varying the algebra while keeping the same orbit

Work in characteristic zero. Take six arrows in each direction
and choose any nonzero x. Use

    ∑ b_j a_j = t I_P,         ∑ w_j a_j b_j = (t+1) I_Q,
    w = (1, 1, x, x⁻¹, −x, −x⁻¹).

Why these weights? They add up to two and come in reciprocal
pairs. Put A=(w_j a_j) and B=(b_j)ᵗ. Again take the other
summand K of P⁶. For the new arrows use the components of i
and (t+1)p as before, interchanging the two indices in each
reciprocal pair. When we sum the weighted diagonal blocks
of (t+1)ip, the identity contributes 2(t+1) I_P. The
coefficient of each b_j a_j in the subtracted term is the
product of the paired weights, hence one. So the new second
relation is again (t+2) I_P.

We still visit t=0,1,2,… . The dimensions now start

    (1,0) → (6,1) → (35,6) → (204,35) → ⋯ .

We can add as many blocks (y,y⁻¹,−y,−y⁻¹) as we want. The
same rule works for every choice, since the new blocks
contribute zero to the sum. In positive characteristic the
first pair can be replaced by s,s⁻¹ with s of infinite
order, using 1+s t in the second relation and t′=s(1+s t).

**Can a change of basis erase x?** In the eight-vertex
diagram the two relations give two bilinear forms, one
unweighted and one weighted. Comparing them recovers the
weights as eigenvalues up to common scaling and permutation.
Their product is one, so even the scaling has only finitely
many possibilities. The [argument with path spaces](../auslander-reiten-counterexample/notes/2026-12-25-004940-reflection-with-independent-weights-and-a-fixed-parameter-orbit.md#reading-the-parameters-in-the-ordinary-diagram)
explains why the changes of basis at different layers agree
up to scalars.

The [ordinary algebras](../auslander-reiten-counterexample/notes/2026-12-25-005452-ordinary-counterexamples-in-arbitrarily-many-independent-parameters.md)
still have that diagram algebra as a quotient obtained by
deleting vertices. There are only finitely many choices of
vertices to delete. Thus even if we forget which simple is
our counterexample, only finitely many parameter tuples can
give the same algebra. On a nonempty open set one multiplication
table with regular entries works throughout. The proof does
not specify the open set explicitly.

The number of simple modules can [stay fixed](../auslander-reiten-counterexample/notes/2026-12-25-005643-bounded-degrees-in-the-lift-and-one-number-of-simples.md)
as we add more parameters. The algebra dimensions grow. The
main point of the bound is that adding arrows increases the
sizes of matrices without forcing longer complexes.

### Why a longer list of scalar parameters cannot fix this

Suppose we try to replace t by several commuting parameters.
Assume the two regions are defined by inverting functions of
these parameters, and the equivalence moves their values by an
invertible change of coordinates given by fractions. Start with
one set of simultaneous eigenvalues over an algebraic closure.
The initial values lie outside the region where we can go
backwards. Every later set of values lies inside. A repetition
would let us go backwards to a repetition of the initial values,
which is impossible.

Over an algebraic extension of a finite field the initial
values and the coefficients of the fractions belong to one
finite field. Hence all the values stay in one finite set.
This contradiction is independent of how fast the dimensions
grow. The [precise statement](../auslander-reiten-counterexample/notes/2026-12-25-002342-the-field-obstruction-for-finitely-many-central-parameters.md)
also covers modules where the parameters have Jordan blocks.
It explains one advantage of the circle construction. There
the inverse step tests matrices whose sizes grow with n.

## 6. How to remove the self-extensions

Here is the statement that makes the weaker input useful.

**Transfer theorem.** Start with any nonzero bounded complex
of finite modules whose complex of maps into the regular
module has zero cohomology in every degree. One can construct
a finite-dimensional algebra over the same field with a
one-dimensional injective simple satisfying (∗).

The conclusion concerns a **new algebra**. The hypothesis
also works over a differential graded algebra with finite
total cohomology in nonpositive degrees. Such an algebra
allows elements of different degrees and has a differential
squaring to zero and satisfying the graded product rule.
This extra generality is needed in the construction in §5.

For the Coxeter construction using a hyperplane we already
have a test giving a line. The initial simple gives k at p.
On the three extra vertices, two of four basis vectors in
a two-term test cancel.
A square-zero operator sends one remaining vector to the other.
Thus we have a free module over the graded dual numbers.
Tensoring with their simple quotient gives k. The
[calculation](../auslander-reiten-counterexample/notes/2026-12-25-113414-cutting-off-one-fibre-of-an-orbit-by-clearing-denominators.md#4-the-orbit-and-the-output)
lets us start directly at step 3 below.

For the general theorem the first two steps supply such a
test from scratch.

1. **Allow arbitrary maps on one factor.** Start with the
   complex M of infinite grade. Take two copies and tensor
   them over k. On one factor evaluate a test by tensoring
   over the algebra with a finite complex of projectives.
   The evaluation is a graded vector space. Add arrows that
   act on this space by specified linear maps. The other
   factor still gives zero maps into projectives. Using
   either factor in this way gives enough linear maps to
   isolate a line at the highest degree of a test.
2. **Make the line generate.** There may be cohomology
   below that line. Give it the structure of an ideal C
   with C²=0 and adjoin a unit. Arrange that the vector
   on the line, multiplied by the elements of C, generates
   exactly the rest of the test. In effect the test is now
   the free module of rank one over k⊕C. Tensoring with
   the quotient k leaves a single line. This operation
   allows the original alternating class to be zero.
   [Linear algebra of these two steps](../auslander-reiten-counterexample/notes/2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md)
3. **Cancel the self-maps except scalars.** Suppose the
   graded space of self-maps is E. The line test gives a
   map ε from E to k sending the identity to 1. Take pairs
   of maps agreeing on the line. The difference map is

       (a,b) ↦ (a,a) − (b, ε(b)1).

   This hits any pair (u,v) with ε(u)=ε(v). Take a=v
   and b=v−u. The kernel consists of (c1,c1) with c in k.
   This calculation works separately in every degree, even
   when positive self-extensions continue indefinitely.
   [One comparison of maps](../auslander-reiten-counterexample/notes/2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#2-one-comparison-for-all-self-maps)
   realizes this difference as the map computing endomorphisms
   and extensions while retaining infinite grade.
4. **Get an ordinary module.** Add a source whose projective
   has the preceding object, suitably shifted, as its radical.
   Mapping into that projective tests exactly the scalar
   calculation in step 3. The resulting simple has infinite
   grade. A [change of generator](../auslander-reiten-counterexample/notes/2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#3-keep-the-source)
   removes the negative degrees of the algebra one at a time.
   In each step the projective on the opposite side at the
   source remains a single line. Its dual gives the desired
   injective simple throughout.

The construction needs no bound on the self-extensions of
the starting complex. There is also an ordinary module test
for exactly when such a complex exists over a given A.
Take a right module M of **positive finite** projective
dimension. Its transpose Tr M is the cokernel of

    Hom_A(P₀,A) → Hom_A(P₁,A)

for its minimal presentation P₁→P₀→M→0. Ask whether

    Extⁱ_A(Tr M,A)=0                 for all i>0.

Existence of one such M is equivalent to existence of a
nonzero bounded left complex of infinite grade. If the
least positive pd among these M is n, the least width of
such a complex is n−1. Width means the highest minus the
lowest degree of nonzero cohomology. This is a reformulation
over the original algebra. The circle construction supplies
an independent way to produce an input.
[Proof and the correspondence on maps](notes/2026-12-24-112944-a-stable-category-of-finite-projective-dimension-detects-complexes-of-infinite-grade.md)

## 7. Reading the same resolution on the other side

Once we have the injective simple U of §5 over an ordinary
algebra A, the next step is entirely familiar. Take its
minimal projective resolution and put P*=Hom_A(P,A).
Condition (∗) means exactly that the second line is exact
as far as it goes, including its first term.

    ⋯ → P₂  → P₁  → P₀  → U → 0
    0 → P₀* → P₁* → P₂* → ⋯

Keep the two directions of this diagram in mind.

* On the left put Z_n=ΩⁿU. Each is another nonprojective
  Auslander–Reiten witness. For example the vanishing into
  projectives passes to syzygies by dimension shifting.
  To compare the positive self-extensions, use both long
  exact sequences for 0→ΩZ→P→Z→0. For i>0 they give

      Extⁱ(ΩZ,ΩZ) ≃ Extⁱ⁺¹(Z,ΩZ) ≃ Extⁱ(Z,Z),

  where the second isomorphism uses the vanishing into P.
* On the right put M₀=P₀* and take successive cokernels
  in the second line. More explicitly M_{n+1}=Tr Z_n.
  We obtain short exact sequences

      0 → M_n → P_{n+1}* → M_{n+1} → 0.

  Minimality says the last arrow is a projective cover.
  Thus ΩM_{n+1}≃M_n and pd M_n=n. This is a second
  construction of infinite finitistic dimension. In §4
  we obtained it directly, without (∗).

There is a stronger interpretation. Let P be the sum of
all indecomposable projective right modules, taking one
representative of each type except P₀*. A classical tilting
module has finite pd, no positive self-extensions and a
finite exact coresolution of A by summands of sums of the
module. A complement for P is an indecomposable module that
one can add to P to give such a tilting module.

The list M₀,M₁,… is **the entire list of complements**
for this P. There is exactly one in each projective
dimension. The module P itself is an example of a
projective Wakamatsu tilting module that is not tilting.
One allows an infinite coresolution for the Wakamatsu
condition, requiring exactness also on applying Hom(−,P).
The second line of the diagram supplies the infinite
part. All its terms after P₀* are sums of summands of P,
because the right projective dual to the omitted left
projective is simple.

Why is the list exhaustive? In the proof one keeps the
part of a projective resolution at the omitted label
and discards the other projectives. The result is a
complex of vector spaces. For candidates with no positive
Ext into P, it remembers all maps modulo those through P
and all positive Ext. Over a field a bounded complex of
vector spaces splits, up to homotopy, into its cohomology
spaces in their degrees. Its indecomposable possibilities
are one copy of k in one degree. This accounts for the
single index n. For a general source algebra in place of
k, the same argument keeps complexes of its projectives.
[The grade cutoff and all complements](notes/2026-12-24-122038-the-grade-of-a-quotient-counts-how-many-degrees-lift-to-modules.md)

## 8. What is the connection with Gorenstein symmetry?

Gorenstein symmetry asks if the injective dimension of
the regular module is finite on the left exactly when
it is finite on the right. Here is the common input that
I find most useful.

Imagine embedding a category of projective complexes inside
itself, preserving all maps, including maps with shifts.
Suppose there is a nonzero object Y in the larger category
of complexes with finite total cohomology such that **there
are no maps from any object of the image to any shift of Y**.
This is a precise sense in which Y has been missed. Merely
exhibiting an object outside the image gives less information.

In the proof one takes the dual of the bimodule describing
this embedding and uses it as a square-zero ideal. The
calculation of maps then makes the dual of the regular
module a perfect right complex, meaning it is represented
by a bounded complex of finite projective right modules.
For an ordinary algebra that is exactly finite injective
dimension of the left regular module. The missed object,
after vector-space duality, supplies a nonzero left complex
of infinite grade. The right regular injective dimension
must be infinite. Otherwise the dual of the regular module
would also be perfect on the left, and the complex would
have no maps even to shifts of the injective cogenerator.
That would force it to be zero.

Now we have two conclusions from the same input.

| Construction | What it produces |
| --- | --- |
| Take the shifted dual as ideal and pass to an ordinary algebra | Finite left and infinite right regular injective dimensions |
| Apply §6 to the complex of infinite grade | A one-dimensional injective simple violating Auslander–Reiten and both Nakayama conditions over a further algebra |

The same circles, used to label matrices rigidly, supply
a [self-embedding over every field](notes/2026-12-24-111228-a-three-slot-multiplication-table-for-gorenstein-symmetry-over-every-field.md)
to which the repository's Gorenstein symmetry lifting
argument applies. Here rigid means that first-order changes
of the representation satisfying the equations can be
removed by changing bases. The lifting argument is essential.
It turns a construction on a module category into one
preserving all shifted maps and constructs the required
missed object. [The two deductions and the role of the
missed object](notes/2026-12-24-130107-one-missed-representation-for-two-homological-constructions.md)

There is a reason to keep the two output algebras distinct.
If the images of the projective generators span all
projective classes over the rationals, the missed complex
has alternating class zero, by pairing with those generators.
On the first algebra there can then be no nonzero **module**
of infinite grade. Nevertheless §6 applies to the complex.
We have no implication here that an arbitrary failure
of Gorenstein symmetry gives an Auslander–Reiten witness
over the same algebra.

In fact the distinction between modules and complexes can
be changed by tilting. There are [connected algebras in
one derived equivalence class](notes/2026-12-24-113833-all-nine-left-and-right-nakayama-possibilities-in-one-derived-equivalence-class.md) with
all nine pairs of the following three possibilities,
chosen independently on the left and right.

1. No nonzero module has infinite grade.
2. A nonzero module has infinite grade, but no simple does.
3. A simple has infinite grade.

Derived equivalence means equivalence of the bounded
derived categories, where complexes with the same
cohomology via a quasi-isomorphism have been identified.
The example shows how much depends on which complexes
are regarded as modules in degree zero. Auslander–Reiten
fails on both sides throughout this class.

## 9. What does looking at infinity add?

The [earlier guide](READING-GUIDE.md) studies how to
measure an infinite family of representations by finite
tests. The construction here gives a reason to do so even
when the projective dimension is already known exactly.

For each nonzero module M keep the list

    h_M(Y) = dim Hom(M,Y) / dim M       for every fixed finite Y.

Call this its normalized Hom profile. Convergence means
convergence of each number in the list. A projective cover
is controlled by Hom to the simples. And applying Hom(−,Y)
to its kernel sequence gives

    dim Hom(ΩM,Y) = dim Hom(P_M,Y) − dim Hom(M,Y) + dim Ext¹(M,Y),

where P_M is the cover. Using an injective copresentation
of Y expresses the last term by further Hom dimensions.
So taking a syzygy also acts on these lists, normalizing
again as long as the resulting size is nonzero.

The circles already have interesting limits. Look at the
last binary digits of the length parameter n. Fixed matrix
tests on the cycle can read any prescribed finite number
of these digits. Conversely the limiting ranks of all
the tests are determined by these digits as n tends to
infinity. A possible limit is therefore an infinite
string of binary digits extending to the left, specified
by agreeing residues modulo 2,4,8,… . This is a 2-adic
integer. On this boundary deletion becomes subtraction
of one. Although every finite cycle disappears in the
end, the operation on the boundary is invertible.
[The binary tests and the limiting ranks](notes/2026-12-24-115023-exact-deletion-becomes-the-dyadic-adding-machine-on-rank-limits.md)

The same idea with extra matrices has a much stronger
consequence. Even with [just two simples](notes/2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md),
the limits of the normalized Hom profiles of **one**
sequence of modules of pd n with ΩM_{n+1}≃M_n can contain
a copy of every compact metric space with an invertible
continuous dynamics. Precisely, for any such space and
homeomorphism there is a homeomorphic copy among the
limits on which one normalized syzygy is that
homeomorphism. Each finite module in the sequence
still has its prescribed projective dimension.

There is a [second version](notes/2026-12-24-122801-one-injective-simple-and-all-the-tilting-complements-on-the-other-side.md)
on the actual dual pair Z_n,M_{n+1} in §7, using a
larger algebra. All modules on both lists are absolutely
indecomposable, meaning they stay indecomposable over
every extension field. All have zero positive self-Ext.
The normalized dimension vectors converge on both
lists. Yet the two sets of Hom profile limits still
contain every compact metric homeomorphism, with time
reversed on matching transpose pairs. Thus the sizes at
the individual vertices alone can miss even the difference
between a fixed point and a shift on infinite binary
sequences.

## 10. Where I would take the theory

I would use **the possibility of taking a step back**
as the organizing question.

* For the finitistic dimension problem there is now a
  general realization theorem. Exact operations on
  representations given by finite matrix equations turn
  into syzygy. A last step, arbitrarily far away, gives
  the finite projective dimensions.
* For Auslander–Reiten the additional datum is recovery
  of each previous term on all shifted maps and loss
  of the first. The adjunction then explains the exact
  dual resolution. The transfer theorem explains how
  to remove the self-extensions.
* For Gorenstein symmetry it is the embedding of a whole
  category, together with a missed object, that allows
  the same example to feed both constructions.

There is now a second answer for Auslander–Reiten. For the
Kronecker pencil one invertible operation and the vanishing
between distinct times suffice. The ideal shifts the regular
test by one step. The remaining work is to make the initial
object exceptional and to pass to an ordinary algebra.
For [a moving brick](../auslander-reiten-counterexample/ORDINARY-ARC.md) these two tasks can be
done together with ordinary extensions. In characteristic p
[the mixed product forces the obstruction](../auslander-reiten-counterexample/ORDINARY-ARC.md#8-why-the-divided-difference-costs-more)
at the p-th power. We can bypass that comparison altogether
by [using the same module three times](../auslander-reiten-counterexample/ORDINARY-ARC.md#9-can-we-finish-without-any-more-powers).
The final calculation then works in every characteristic.
For the motion of a Kronecker point we still need a field
with a unit of infinite order.
