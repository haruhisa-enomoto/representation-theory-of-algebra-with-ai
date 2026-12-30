# Can we decide in advance which modules will be counterexamples?

A guide starting with Auslander, Reiten and Smalø, 24 December 2026

Suppose I give you the algebra C=k[x]/(x²). It has just two
indecomposable modules, the simple and C itself. On the
simple, multiplication by x is zero. On C it is one Jordan
block of size two.

**I want the second module to give a counterexample, and
I want to exclude the first.** More ambitiously, I want
to know the entire list of indecomposable counterexamples
over the algebra we construct.

Here is one answer. Over every field there is a connected
finite-dimensional algebra B with a module M such that

* The nonzero modules with no maps or extensions to B
  are exactly the positive finite sums of copies of M.
* The indecomposable nonprojective counterexamples to
  Auslander–Reiten on the left are exactly
  M, ΩM, Ω²M, …, with no repetitions. On the right
  there are none.
* Every term in that list has stable endomorphism ring
  k[x]/(x²). In particular **no brick is a counterexample**.

There is a symmetric algebra for which the same list runs
in both directions. This time it is the list of indecomposable
nonprojectives with no positive self-extensions.

These are deductions from a general construction. We can
put any finite-dimensional algebra in place of C. Even the
category of **all modules** over C can become exactly the
category of modules with no maps or extensions to B, with
all extension groups preserved. Choosing only the projectives
of C gives the example above.

The new arguments have status `proved/agent`. They have
no independent audit or owner check. This guide explains
the ideas and gives some of the shorter proofs. The links
give the longer arguments.

## 1. Three vanishing questions

Use finite left modules over finite-dimensional algebras
over a field k. D denotes vector space duality. Write ΩM
for the kernel of a projective cover of M. Stable maps
are maps modulo those factoring through projectives, and
a brick is a nonzero module whose endomorphism ring is a
division ring.

Start with a nonzero module M over an algebra B.

| Vanishing for M | Why it matters |
| --- | --- |
| Extⁱ(M,B)=0 for all i≥0 | M has **infinite grade** and violates Strong Nakayama. In degree zero this includes Hom(M,B)=0. |
| Extⁱ(M,B)=0 for all i>0 | Apply Hom(−,B) to its projective resolution. The resulting sequence is exact in positive degrees. |
| Also Extⁱ(M,M)=0 for all i>0 | If M is nonprojective it violates Auslander–Reiten. |

Generalized Nakayama is the first test just on simples.
If B is symmetric, meaning B≃DB as a bimodule, B is injective.
The second test is then automatic. The assertion that a
nonprojective must have a positive self-extension in this
case is Tachikawa II for symmetric algebras.

Here is why an example of infinite grade is useful.
There are no nonzero maps from it to *any* projective.
Further, it has infinite projective dimension. A nonzero
last projective P in a finite minimal resolution in degree n
would give a nonzero Extⁿ(M,B). A map P→B including one
indecomposable summand into B cannot extend across the
last radical differential.

But a single example of infinite grade leaves us with a
problem. There could be many other modules satisfying
the second test. Testing self-extensions on modules of
infinite grade alone could miss a counterexample. This is
the reason the construction will keep track of entire
resolutions.

## 2. A short construction that puts C inside a counterexample

Use an algebra K with a one-dimensional injective simple S
of infinite grade. The [first guide](REALIZATION.md#5-what-would-make-auslanderreiten-fail)
explains how to produce one, starting from the operation of
inserting a point into a cycle. Broadly, the next term of
a list recovers its predecessor, but the first term is
absent from the image. In the dual resolution the recovery
maps cancel consecutive terms and the missing first term
leaves no contribution at the end. The construction has
a substantial finite realization step.

For now use only the two properties of S stated above.
Take A=K⊗ₖ C, and for each C-module U take

    F(U)=S⊗ₖ U,

with the two factors acting separately. This is just U
as a vector space. The action of K is by the character of S.

Resolve S and U separately. Tensor the resolutions over k
and in degree n sum the terms with degrees adding to n.
This gives a projective resolution of F(U). The tensor
product formula for complexes of vector spaces gives

    Extⁿ_A(F(U),A)
      ≃ ⊕_{i+j=n} Extⁱ_K(S,K) ⊗ₖ Extʲ_C(U,C) = 0,

    Extⁿ_A(F(U),F(V))
      ≃ ⊕_{i+j=n} Extⁱ_K(S,S) ⊗ₖ Extʲ_C(U,V)
      ≃ Extⁿ_C(U,V).

The second formula uses injectivity and End(S)=k. It
includes ordinary maps at n=0. We have proved something
quite useful already. Every nonzero projective U of C
becomes a counterexample for A. Every nonzero module U
with no positive self-extension works as well.

For the dual numbers C=k[x]/(x²) take U=C. Its nonzero
endomorphism given by multiplication by x squares to zero.
It survives even among stable maps because F(U) has no
maps to projectives. But **we have not excluded a brick
elsewhere over A**. That requires the next step.

## 3. What attaching a sink can do to a resolution

Take a finite right A-module V and adjoin a new vertex c
by the matrix algebra

    B = ( A    0 )
        ( V    k ).

A left module consists of an A-module X, a vector space W
at c and a map V⊗_A X→W. There is a simple projective
at c. Write e for the old idempotent, so e+c=1.

Each old projective P becomes a projective with components

    P,                    V⊗_A P,

and identity structure map. Indeed it is Be⊗_A P. Turn
a projective resolution P• of X into a complex of these
new projectives. On the old vertices it is the original
resolution. At c it is the complex V⊗_A P•.

This gives the basic test. If V⊗_A P• is exact, the new
projectives resolve (X,0). If X has infinite grade over A,
then (X,0) has infinite grade over B. To check that, use

    Hom_B(Be⊗_A P,B) ≃ Hom_A(P,eB) ≃ Hom_A(P,A).

The same adjunction preserves all extensions between
modules which pass the test. More generally, if the only
homology at c is in degree zero, we obtain a module with
that homology at c. This can force it to have a proper
nonzero submodule supported at c.

Now start at the **other end**. Suppose a B-module Y has
zero positive Ext into B. In particular it has zero
positive Ext into the projective at c. If the old
component is X and the new one is W, this compares

    V⊗_A P•  →  W

using the structure map in degree zero. To see the
comparison, map the induced projective complex to Y.
The map gives an isomorphism on homology on the old
vertices. What is left is supported at c, and maps from
old induced projectives to the new simple are zero.
Mapping into that simple therefore reads the dual of the
difference between the two complexes at c. In particular
the homology of V⊗_A P• must vanish sufficiently far out.

This gives us two tasks when choosing V.

1. Make the tensor test exact on the modules we want.
2. Arrange that even **eventual** exactness forces the
   resolution to come from the ones we understand, once
   we disregard its first finitely many terms.

The second task is the main difficulty.

## 4. How to exclude all the other resolutions

Here are the choices. The reason they work is a comparison
of two rates of growth. We can make the resolution of S
grow much faster than anything needed to resolve a module
over C.

Use K with the extra properties in [the isolation construction](notes/2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md).
The [second guide](ONE-ORBIT.md) explains the construction
of this K. Precisely, write p for the vertex of S, so
pK=k p and S=D(pK). One can arrange both of the following.

* If a K-module has zero Ext into K in sufficiently high
  degrees, its resolution, after removing finitely many
  terms, consists of sums of shifted copies of the
  resolution of S. On the right all such resolutions end.
* The dimension of the top of projective number n in the
  resolution of S is at least γ bⁿ for n≥1, for some
  γ>0. Choose b>dim C.

For intuition about the second requirement, over a local
algebra with b loops and all products of loops zero,
the first syzygy of the simple is b copies of the simple.
This gives the growth bⁿ. The actual construction uses
a source and a sink as well to keep the required dual
vanishing and to get the first assertion.

Write C₀=C/rad C and use the following direct sum as V.

    V_* = DA ⊕ (DK⊗ₖ C₀) ⊕ ((1−p)K⊗ₖ C₀).

Apply the tensor test of §3 to F(U). The factor DK applied
to the resolution of S gives the dual of its complex of
maps into K, hence is exact. The factor (1−p)K just reads
(1−p)S=0. Thus every module from §2 passes all three tests.

Here is more detail on the converse. We will use a little
language for working with resolutions. A bounded complex
means one with only finitely many nonzero terms. We use
cohomological indices so projective resolution terms go
to the left and P⁰ is at the cover. A module is a complex
in degree zero. In the bounded derived category Dᵇ we
identify complexes by maps inducing isomorphisms in all
cohomology degrees. Maps from U to V[i], where [i] moves
the target i places left, are exactly Extⁱ(U,V) for modules
and i≥0. One computes maps by using a projective resolution
of the source, up to chain homotopy.

A complex represented by a bounded complex of projectives
is called perfect. If we disregard perfect complexes, we
are studying what remains arbitrarily far out in a resolution.
The resulting category is the singularity category. This
is one precise meaning of representation theory at infinity.
Two modules with isomorphic sufficiently high syzygies are
the same there. Taking Ω acts by [−1], since the intervening
projective in the projective cover sequence disappears.

Return to a complex over A passing all three eventual
tests. The DK test, also using a composition series of C,
puts its restriction to K into the first assertion about K.
Copies of shifts of S are detected by taking all derived
maps from S. They have a C-action because the K and C
actions commute. This provides a complex U over C and an
evaluation map

    S⊗ₖ U → the given complex.

After taking this map into account, the part still to
explain is perfect over K. Call this remaining complex Z.
The last question is whether Z is perfect over A.

Here is where the two rates enter. Tensor Z over C with
a projective resolution of C₀ and view the result as a
complex over K. There are two bounds on what one can see
far to the left in this complex.

* Z can be represented by finitely many terms projective
  over K. Resolving C₀ by successive free covers over C
  costs at most a constant times (dim C)ⁿ in degree −n.
  This still bounds the sizes after reducing the K-projective
  terms modulo the radical.
* The last test in V_* forces all cohomology sufficiently
  far left to consist of copies of S. Even one such copy
  splits off in that range, by injectivity. If it occurs in
  degree −m, it contributes at least γ b^{n−m} after
  resolving over K and reducing modulo the radical in
  degree −n for n>m.

These are incompatible. Once the cohomology terminates,
the DK test and the first assertion about K apply again.
Any remaining infinite resolution would give the very
same contradiction. We have proved perfection over K
after the tensor test by C₀. This detects perfection over
A by reducing a minimal resolution modulo the radical of A.

This is the key argument in the [proof with the three
tests](notes/2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#3-what-the-first-three-tests-detect-on-the-left).
The proof arranges that the semisimple quotient of K is
separable, so the tensor product of the two semisimple
quotients really is the semisimple quotient of A, even
over an imperfect field. The right side uses a separate
[argument on finite parts of the dual resolution](notes/2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#4-what-the-tests-detect-on-the-right).

## 5. A choice between all modules and just the projectives

We can add more summands to V_*. Here are particularly
useful choices.

| Additional summand | All modules of infinite grade over B |
| --- | --- |
| None | A copy of all finite C-modules |
| pK⊗ₖ DC₀ | A copy of all finite projective C-modules |

In both cases the copy preserves all maps and Ext groups.
With no addition, the copy of U is (F(U),0). With the
extra summand, the new component is obtained from applying
DC₀⊗_C− to the resolution of U. This gives the dual of
the maps to C₀. Every differential is zero for a minimal
resolution, since its entries are radical. So unless U
is projective we see a nonzero term in negative degree.
If U is nonzero projective we see just a nonzero component
at the sink in degree zero. This proves the reason for the
second row, including why **no simple** of B has infinite
grade there.

To get the word “all” here there is a last point about
the finite start of a resolution. Maps **out of** a
complex of infinite grade already vanish on perfect
complexes in every degree. So its maps in the derived
category are unchanged on passing to the singularity
category. In particular two such objects which agree
at infinity are isomorphic already. The growth comparison
identified all possible objects at infinity, and induction
produces a representative of infinite grade for each.
The two rows follow on asking which representatives are
actual modules.
[The precise passage back to modules](notes/2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#5-passing-to-the-sink)

## 6. What about modules with zero positive regular Ext?

We still have to allow Hom(M,B)≠0. Let Z be the complex
of infinite grade associated to a tail as above. A module
with that tail and zero positive regular Ext, up to
projective summands, exists exactly when

    Z has no cohomology in negative degrees.

Indeed take a minimal projective resolution Q• of Z and
use the module coker(Q⁻¹→Q⁰). Negative cohomology zero
says that the part ending in Q⁰ really resolves this
module. Removing the higher terms leaves the part of the
dual complex computing positive regular Ext exact.
Conversely, compare Z to such a module. The difference is
perfect and its dual is concentrated in degree zero in
cohomology. The minimal projective complex for that
difference must start in degree zero or later, by looking
at the last term of its dual. This forces the stated
condition on Z.

For these modules all stable Hom and positive Ext can be
read directly on the complexes U over C. Here is one
reason. If Ext¹(M,B)=0 then taking syzygy gives an
isomorphism on stable maps out of M. Both sides equal
Ext¹(M,ΩN) for target N, by the two projective cover
sequences. If all positive regular Ext vanish we can
repeat as far as we wish. So passing to the tails loses
none of these stable maps. Dimension shifting gives the
claim for positive Ext.
[The cutting argument](notes/2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#6-from-the-derived-category-back-to-syzygies)

In the second row of §5 the last calculation is especially
simple. Boundedness at the sink already requires U to be
perfect. The degrees of its minimal projective complex
are read off at the sink. Thus the list of projective-free
Auslander–Reiten witnesses is given exactly by

    nonzero bounded minimal complexes U of C-projectives
    in degrees ≥0 with no maps U→U[i] for i>0 up to homotopy.

Complexes satisfying the last vanishing are called
presilting. No resolution of the large algebra B is now
needed to decide which of those complexes give examples.

## 7. Finishing the example of the dual numbers

Over C=k[x]/(x²) every finite projective is free. Suppose
a nonzero minimal complex of free modules has first term
in degree l and last term in degree u>l. Take the map
from the first term to the last with one entry 1 and
all other entries zero.

    Uˡ  →  Uˡ⁺¹  →  …  →  Uᵘ
     ╰────────── 1 ──────────╯

Give the map degree u−l. It is a chain map. There is
no incoming differential at its source or outgoing one at
its target. It cannot be null-homotopic, since every
entry obtained from a homotopy is in the radical (x).

Therefore all our complexes are concentrated in a single
degree. An indecomposable one consists of one copy of C
there. In degree zero it gives the module M of the opening
example. Putting C in degree j≥0 gives Ωʲ M. The degrees
distinguish them and the stable endomorphism rings are
End_C(C)=C. A division ring can have no such nonzero
quotient. This finishes the claim about bricks.

The proof worked for every finite-dimensional local
algebra. To prescribe the stable endomorphism ring D₁
take C=D₁ᵒᵖ since we use left modules. To prescribe
several orbits, one for each local algebra D_i on a
finite list, take C to be the product of their opposites.
The resulting B is still connected because the DA
summand of V connects each block to c.
[The local calculation](notes/2026-12-24-152749-prescribing-all-indecomposable-witnesses-by-local-endomorphism-rings.md#1-a-list-of-local-algebras)

## 8. What changes for a symmetric algebra?

A symmetric algebra cannot itself have a module of
infinite grade except zero. Every nonzero module maps
to the regular module, which is also the dual of the
regular module. The useful replacement is to watch
whether a specified projective appears arbitrarily far
out in the resolution.

Here is a summary of the symmetric construction. Replace
the last scalar vertex by the local algebra with two
loops and radical square zero, acting through its scalar
quotient on V. Call the triangular algebra H. Form
H⊕DH with product

    (a,f)(b,g)=(ab,ag+fb).

Evaluation of the second component at 1 is a symmetric
trace. At the extra vertex add sufficiently many new
loops, each squaring to the same element of the socle,
with distinct loops having zero product and with all new
loops killing the old radical on both sides. This is
still symmetric. The [growth calculation](ONE-ORBIT.md#6-what-the-long-resolution-looks-like)
in the second guide explains why modules whose resolutions
keep visiting that vertex now have exponentially large
self-Ext. In particular **none** can be counterexamples.

There is a real complication for the other modules.
For the projective choice in §5, the remaining stable
objects are parametrized by pairs

    U a bounded minimal complex of C-projectives,
    ξ a linear functional on Hom(U,U[−2]).

Here we allow all degrees, and Hom is up to homotopy.
The functional records extra choices of maps in the
DH component of the resolution. We can always use
ξ=0. For any ξ, a degree i map on U can have an
obstruction to lifting to the stable module, but the
obstruction lies in

    D Hom(U,U[−i−2]).

These facts follow from the [calculation of maps in the
symmetric algebra](notes/2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#3-all-stable-objects-with-a0).
Here is an immediate use. In §7 the degree u−l map
always lifts, because no map to a shift by l−u−2
is possible between the indicated terms. Thus the
same proof forces a complex with just one term.
There is then no choice of ξ. We get the list in the
introduction with j now any integer. Negative powers
of Ω use cokernels of injective envelopes, possible
here because injectives are projective.

The functional can matter even in a very small example.
Let C be the quiver algebra of one arrow 1→2, with
projectives P₁,P₂ at the indicated vertices. Take

    U=P₂ ⊕ P₁[2].

There is one scalar to choose for ξ, since
Hom(P₂,P₁)=k. The stable endomorphisms and the first
self-extensions of the object of scalar a are respectively
the kernel and cokernel of

    k² → k,             (u,v) ↦ a(u−v).

There are no higher positive extensions. Thus a=0
gives a self-extension and a=1 gives an indecomposable
counterexample. This is the ordinary calculation for a
linear map between two lines, reappearing inside the
symmetric stable category. With several arrows the
whole Kronecker calculation occurs.
[The calculation with two projectives](notes/2026-12-24-152749-prescribing-all-indecomposable-witnesses-by-local-endomorphism-rings.md#2-why-the-functional-can-matter-when-there-are-two-projectives)

## 9. Separating five questions on each side

Here is another way to use the construction. A module is
Gorenstein-projective if it occurs as a cycle in a doubly
infinite exact complex of finite projectives which stays
exact after applying Hom(−,B). A side is CM-free if only
projectives occur this way.

Consider the following five assertions on one side.

| Name | Assertion |
| --- | --- |
| Weakly Gorenstein | Every module with zero positive Ext into B is Gorenstein-projective. |
| Generalized Auslander–Reiten | If Extⁱ(M,M⊕B)=0 for i>n, then pd M≤n. |
| Auslander–Reiten | The preceding assertion for n=0. |
| Strong Nakayama | There is no nonzero module of infinite grade. |
| Generalized Nakayama | There is no simple of infinite grade. |

Assume the algebra is CM-free on both sides. On each side
the first assertion implies the second by taking the n-th
syzygy. It also implies the fourth, since a nonzero
projective maps to the regular module. The second implies
the third, and the fourth implies the fifth.

**All combinations allowed by these implications occur.**
There are ten possibilities on one side. One has five
yes answers. If the first answer is no, choose independently
among three possibilities for each of the two remaining
pairs. On connected algebras there are therefore one
hundred possibilities for the two sides. Even the two
singularity categories and the number of simples can be
kept fixed throughout, up to equivalence of the categories.

Here are some of the choices behind the proof. Allow
only cohomologies which are sums of a particular simple T
over C. This is a tensor test too. At every unwanted
vertex v require that vC⊗_C− be zero, so the vector
space there must vanish. To make a nonzero result recur
arbitrarily far into the test, use the row

    (K/rad K) ⊗ₖ vC.

The resolution of S has nonzero tops at every step.
Thus a nonzero unwanted component at v produces tensor
homology arbitrarily far out.

Try the three following inputs.

| C and T | What happens to positive self-extensions |
| --- | --- |
| The field and its simple | T has none. |
| The two-cycle 0→1→0, killing just the two-step path starting at 0, T at 0 | T has just one, in degree two. |
| The same cycle with a loop at 1, all length-two paths killed, T at 0 | T has self-extensions in every degree at least two. |

The second case makes the difference especially clear.
The minimal resolution of T has projectives at 0,1,0
in degrees 0,−1,−2. Applying Hom(−,T) gives the calculation
in the table. Even a bounded complex with cohomologies
sums of T has a positive self-map if nonzero. For lowest
and highest cohomology degrees l,u it has

    Hom(X,X[u−l+2]) ≃ Ext²(HˡX,HᵘX) ≠ 0.

To see why, decompose the calculation into contributions
from the cohomology groups by truncating one degree at
a time. The global dimension is two, so this highest
possible degree can come only from the two extreme groups.
The long exact sequences give the isomorphism. In the
third case, returning paths with arbitrarily many loops
supply high maps even after building arbitrary complexes
from T. The proof needs a little more than the table.
[All three calculations](notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#1-three-small-inputs)

Independently, decide what appears at the sink. No
component gives a simple of infinite grade. A nonzero
component in degree zero gives a module of infinite
grade with a proper submodule at the sink. A copy in
degree −1 forces the simultaneous presence of two degrees
in the induced complex, so there is no nonzero module
of infinite grade. The last option uses the cokernel of
an embedding of pK into an injective in place of pK
in a row. Tensoring the injective with the resolution
of S gives an exact complex, shifting the answer one
place left.

These choices explain the two independent pairs.
For the opposite side take another copy of the
construction turned around. Join the two algebras by
a bimodule projective on both sides, supported away
from the vertices used by the selected modules.
[The full proof including the join and CM-freeness](notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#2-how-to-use-the-inputs)

## 10. From finitely many tests to infinitely many

Suppose a and b are two arrows from one vertex to another.
One simple requirement is that a act by an isomorphism.
It identifies the two spaces, so b now describes a single
operator T. We can ask for T−λ to be invertible. We can
even ask for f(T) to be invertible for every nonzero
polynomial f over the prime field. This last condition
quantifies over infinitely many tests.

We can still use a finite algebra. The idea is to prepare
the matrices of the tests successively along a resolution,
repeating every one infinitely often. The resolution then
has eventually zero tensor homology exactly when all tests
pass. The construction in [the second guide](ONE-ORBIT.md)
explains how a finite list of matrices can execute a
program and how a differential reads its output. A
[general version for maps of projectives](notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#3-precise-output-allowed-in-the-second-test)
is what is needed here.

In particular this theory lets us ask two further kinds
of question. How large is the smallest counterexample?
And over which fields can one exist? The [guide on
changing fields](../auslander-reiten-counterexample/CHANGING-FIELDS.md) works these out
beginning with a two-dimensional example.

The question I would keep in mind is how to recognize
the same distinctions intrinsically on a given algebra.
For instance, which features of its projectives determine
whether checking bricks can ever be sufficient? Prescribing
the answers in examples does not yet give such a criterion.
