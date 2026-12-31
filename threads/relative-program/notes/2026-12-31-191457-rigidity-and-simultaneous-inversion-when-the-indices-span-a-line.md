# A category of projective maps of rank one

Date: 2026-12-31T19:14:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional basic algebra over an algebraically
closed field k. Use finite right modules. A map f:P → Q of finite
projectives represents a complex in degrees −1,0. Put

    f(X) = Hom(f,X) : Hom(Q,X) → Hom(P,X),
    J(f) = {X | f(X) invertible},        D(H) = {f | H in J(f)}.

Use the homotopy category, so isomorphisms of projectives represent
zero. The index of f is [Q]−[P] in the split projective group.
Call D(H) of rank one if its indices span a line. Assume H sincere.
In this case the nonzero objects have indices on a single ray.
In fact opposite indices permitting inversion on H would give
equality of dimensions on each submodule of H, hence index zero
by a composition series. A map of index zero in D(H) is an
isomorphism by Fitting decomposition and sincerity.

Put

    J = {X | X inverts some nonzero object of D(H)}.

**Theorem.** In rank one either D(H) is the additive closure of
one rigid indecomposable or it has no nonzero rigid object.
In fact for nonzero f in D(H),

    f is rigid   iff   f is inverted by every X in J.                (1)

In the second alternative J admits simultaneous inversion of
every finite list by a nonzero object but no such object for the
whole class.

For the application let W be sincere. Suppose inversion on H and
injection on W are simultaneously attainable by one nonzero object,
and [H] is the composition vector of a submodule of a finite sum of W.
Call a left module admissible if W ⊗ d is injective on its minimal
projective presentation d. In the second alternative there are
arbitrarily long lists of distinct indecomposable admissible modules
of bounded length on whose mixed sums every surjection to an
admissible module splits.

We prove the result without pencils, endomorphism division rings of
infinite dimension or characteristic polynomials. The essential
point is that a certain length category has **one simple**. We use
it to identify both Hom-perpendiculars of J. We do not compute the
endomorphisms of that simple.

## 1. Both torsion pairs are determined by J

Let a be the primitive index on the ray and use the [trace
construction](2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md)
for the pair of disjoint projectives giving a. Here F and T mean
attainable injection and surjection on a module, allowing positive
multiples of the pair. Put U={}^⊥F. Simultaneous attainment on
finite lists gives

    J = F ∩ T,            T = U ∗ J,

since inversion on H is one more attainable condition. The notation
∗ puts the subobject first. J is wide.

The classes in J span the hyperplane a=0. More precisely, take any
nonzero h in D(H) and sum the distinct simple factors Bᵢ of H in
J(h). They are also its factors in J. Indeed a submodule of H is
in J(h) exactly when it has value zero under a, by injectivity on
restriction. The same is true for J. The classes of the Bᵢ already
span the hyperplane. For one proof, if b=[R]−[L] vanishes on these
classes, choose isomorphisms Hom(R,Bᵢ) → Hom(L,Bᵢ). Realize
them by [adjoining equations](2026-12-31-185635-the-two-closures-of-a-category-defined-by-inverting-maps.md#1-completing-an-injection)
using h. Here there is just one input and no prescribed first
column. Each step of a word adds a copy of h. The resulting map
has index b+m[h], and it inverts all Bᵢ, hence H. So b is
proportional to a, as asserted.

The tilted heart

    C = F[1] ∗ U

has nonnegative integral size a by alternating cohomology, with
zero part J[1]. Thus J[1] is Serre and L=C/J[1] is length.
Its class group is the ordinary class group modulo the classes
of J, by the bounded heart and Serre quotient formulas. So L
has exactly one simple s with multiplicity function a.

We claim

    U = {}^⊥J,       F = Filt Sub J,       T = Filt Fac J.          (2)

There is an ordinary simple B of positive value since a kills
sincere H and is nonzero. Then B belongs to U by the torsion pair.
For 0 ≠ X in F with Hom(X,J)=0, the image of X[1] in L is nonzero.
It maps nontrivially to the image of B by taking a simple quotient
of the first and a simple subobject of the second. This is
impossible. In the Serre quotient formula we cannot shrink X[1]
by a quotient in J[1] by the Hom assumption, or divide B by a
subobject in J[1] by degrees. The map would already be a map
X[1] → B in C, necessarily zero.

Thus F ∩ {}^⊥J=0. The torsion decomposition gives the first two
assertions of (2). Ordinary duality with projective duality gives
the third, since evaluation is dualized and the two requirements
are exchanged.

## 2. When one map suffices

For a two-term complex f write C_f=coker f. Recall that

    Hom(f,f[1]) = coker f(C_f)

in the homotopy category by lifting through the projectives.
If f is inverted by all of J then C_f belongs to U by (2),
and f(X) is onto throughout T by closure under quotients and
extensions. In particular f(C_f) is onto. This gives rigidity.

Conversely a rigid f and all its powers have open orbits for
the two changes of basis by the [linear equations for the
orbit](2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md#1-the-cokernel-of-a-projective-generator).
Hence f attains every attainable rank request on the ray.
One can take a common multiple of the two sizes and add
identities to agree on terms. This proves (1).

In this case U=Fac C_f. Indeed F=(C_f)^⊥ by simultaneous
optimality, and Fac C_f is extension-closed by the surjectivity
of f(C_f) and lifting across extensions. Consequently C is
length by [bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
The simple classes of J are independent, since J[1] is Serre.
The Bᵢ from §1 therefore exhaust its simple types. Every
nonzero object of D(H) is inverted by all these Bᵢ by the
submodule test, hence by all of J. Thus every object is rigid.
There is just one indecomposable type by independence of the
indices of mutually rigid indecomposables, or by comparing
open orbits of sums of two such objects with equal indices.

## 3. Obtaining a single tensor functor

Now assume the second alternative. Take an ordinary simple of
negative value. It belongs to F and the image of its shift in L
has a simple quotient. Lift that quotient in C. It has form R[1]
with R in F since F[1] is closed under quotients in C. Thus

    a(R)=−1.

Finitely many modules in J together with R generate the regular
module A under shifts, cones and summands. Indeed any two lifts
of s agree up to maps with kernel and cokernel in J[1], by the
fraction formula in L. Lift composition series in L, and use
boundedness of the heart. Generation of A uses only a finite list.
Include also enough objects of J to express R by (2) as filtered
by submodules of sums of those objects.

Find H′ in J containing this list and H as summands, with
[H′]=b[H] for some positive integer b. Indeed the Bᵢ span the
hyperplane and each occurs positively in [H]. Express the list
as a rational linear combination, subtract it from a sufficiently
large multiple of [H], and clear denominators, repeating the
list too if necessary.

For a left projective presentation d inverted by H′ under
tensor product, R ⊗ d is injective by the chosen filtration.
On cokernels of such presentations

    E = R ⊗ −

detects isomorphisms. Lift a map to presentations and tensor the
mapping cone. It is acyclic on H′ and, if E of the map is an
isomorphism, on R. Thus it is acyclic on A by the generation
above. The argument works also after extending scalars and with
infinite sums of projectives as terms. Those terms are flat,
and all the generating triangles are used only in the right
module variable.

## 4. Two blocks have no common summand

Use disjoint projectives P,Q with a=[Q]−[P]. Fix a sufficiently
large r invertible in k. There is a nonempty open of maps
f:Pʳ → Qʳ with f(H′) invertible and f(W) injective by simultaneous
rank attainment. Put d=f* using projective duality. Then

    dim E(coker d) = r

by a(R)=−1 and injection on R.

For two such maps f and g minimize the dimension of the space
of chain maps g → f, before dividing by homotopies. This is a
nonempty open condition. They cannot share a nonzero summand u.

Indeed both complexes are minimal by disjointness of the terms.
Use actual direct decompositions, and start with the chain map
g → f which is the identity on u and zero elsewhere. Replace f
by f+tδ, varying just the differential of that summand by any δ.
The chain map extends to a solution of

    (f+tδ) v(t) = w(t) g

regular at t=0, by keeping the free coordinates of the solution
fixed and using the same maximal minor. Comparing linear terms
on the summand gives δ=w′u−uv′ with suitable endomorphisms of
its two terms. This says Hom(u,u[1])=0, contrary to the second
alternative. Consequently we may impose pairwise disjointness
of indecomposable summands on any finite tuple by these open
conditions.

## 5. All repetitions

Apply [simultaneous splitting](2026-12-31-181035-moving-several-blocks-together-and-splitting-all-their-quotients.md)
with H′ and E to q such blocks, increasing q to be invertible
in k if needed. The block argument uses the two scalars in
k(s,t) and specialization by Fitting's lemma. By §4 the blocks
can be taken pairwise without common summands.

Their left cokernels have the same property. In fact the
presentations are minimal, since their terms are disjoint
and a redundant relation projective would contradict injectivity
on sincere W. A common summand of the modules would therefore
give a common summand of the presentations.

If M is an admissible quotient of a mixed sum, then H′ ⊗ M=0.
Thus H′ gives surjection on its minimal presentation. The same
composition vector is realized by a submodule of a sum of W,
giving injection on the presentation. Equality of the dimensions
therefore gives bijectivity on H′. This is precisely the allowed
target in the splitting theorem. Choose an indecomposable from
each block. Their lengths are uniformly bounded since r was
fixed before q.

## Canonical implications

For the missing-end proof it suffices to produce an H as above
with D(H) of rank one and no nonzero rigid object. Once it is
found there is no need for a pencil to distinguish blocks or
to generate the regular module. The construction uses the
rank torsion pairs and their tilted heart. No hereditary
hypothesis on A or the ambient category enters.
