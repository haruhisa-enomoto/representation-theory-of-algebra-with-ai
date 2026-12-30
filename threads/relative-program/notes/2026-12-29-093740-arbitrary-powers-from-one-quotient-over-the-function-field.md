# Arbitrary powers from one quotient over the function field

Date: 2026-12-29T09:37:40+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a shorter proof of Lemma 2 when one count is finite and
the field k is algebraically closed, of any characteristic. It
replaces the [successive lifting of projections](2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md#lifting-projections)
by a single obstruction space. The number of distinct inputs may
be fixed in advance. **Their multiplicities remain unbounded.**

For a proof using just ordinary short exact sequences after choosing
the weight and a pencil, see [the snake lemma and trace argument](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md).

Take a basic finite-dimensional algebra A, a sincere finite right
A-module W with {}^⊥W not functorially finite, and set

    X = {finite left modules N | Tor₁ᴬ(Y,N)=0 for every Y⊆W}.

For every positive integer q there are arbitrarily many disjoint
lists of q pairwise nonisomorphic indecomposables in X, such that
every quotient in X of any sum within a list splits. Thus the
[ordinary quotient argument](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md#every-subset)
gives infinitely many inflation-closed families of any desired
finite size greater than r=|ind S(0)|. Here S(0) consists of the
objects forced by inflations into zero.

## One operator

Use the weight θ from [the two endpoints](2026-12-29-094803-two-endpoint-weights-on-a-common-stability-cone.md)
and the [finite tests](2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md#the-flags).
We recall precisely what is used. For the disjoint left projectives
of difference [P₁]−[P₀]=θ use m-fold multiples and a general
differential between them, with cokernel N. For all large m there
is a nonempty open on which N belongs to X, and we have the
following data for these N, sums of them and their quotients in X.

* A functor E=U ⊗_A − with a natural endomorphism z. For a single
  input dim E(N)=m. The data on the inputs are rational in the
  differential on constant-rank charts.
* On the tops of the two terms of a minimal presentation, each
  vertex multiplicity space has a fixed finite flag with every
  layer identified with E. Each lift of a quotient map respects
  the flags and acts by E of that map on each layer.

Indeed U[1] represents the unique simple in the Serre quotient
of the tilted heart, and z comes from a nonscalar endomorphism
there. The flags are the evaluations of composition series of the
ordinary simples, shifted as needed. Finitely many semistable tests
suffice to realize the maps and flags. They pass to all quotients
in X by the sign property of θ. Thus E detects isomorphisms by
the tops, also on summands by additivity.

Take m a sufficiently large prime different from the characteristic.
Over the rational function field of the differential the operator z
has **irreducible separable characteristic polynomial**. Here is
a quick deduction from the [determinant argument](2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md#a-determinant-argument).
The operator is generically nonscalar. Indeed if it is scalar λ at
one successful point, take its block sum with a successful point
where z−λ is invertible, possible by adding finitely many tests.
This gives nonscalarity at all large sizes.

Each monic irreducible factor of the characteristic polynomial
is invariant under simultaneous changes of basis in the m copies.
Apply a generic basis change, under which factorization persists
by pure transcendence, then specialize at the identity to identify
each factor. The kernel of that factor evaluated at z is thus a
nonzero equivariant rational subspace. Its dimension is divisible
by m by the determinant argument, hence it is all of E. The
minimal polynomial is therefore irreducible, of degree dividing
m and greater than one. This proves the assertion.

Now use q independent inputs and write N for their sum. Over the
joint function field F the q polynomials remain irreducible and
are distinct, since they depend on disjoint variables and k is
algebraically closed. Thus the E of the q inputs are simple F[z]-
modules. On a nonempty open of k-points z has simple spectrum
on E(N). We show that after shrinking this open, for every n,

    π : Nⁿ → M onto,   M in X,             implies π splits.         (1)

## Detecting failure by one vector

At a k-point, put K=ker E(π). A necessary and sufficient condition
for splitting is

    K = ∑ im E(f),         f:N→Nⁿ with π f=0.                         (2)

Necessity follows by taking the columns of a projection onto the
kernel. For sufficiency write N=⊕Nᵢ with indecomposable terms.
Their E-spaces are nonzero with disjoint spectra. Hence maps
between distinct terms induce zero on E. An endomorphism of Nᵢ
acts on E by a scalar, since its ring is local and its image
is contained in a diagonal algebra over k. Thus the right hand
side of (2) has the form ⊕ E(Nᵢ) ⊗ Kᵢ for subspaces Kᵢ⊆kⁿ.
Choose coordinate complements to the Kᵢ. The resulting subsum
maps isomorphically onto M after E, hence isomorphically by the
flags. This proves (2).

## Passing to the generic point with unbounded n

Suppose the bad points are dense. For each bad point y choose one
n_y and a failing surjection π_y. For any family of vector spaces
V_y take

    ⟨V⟩ = colim_O  ∏_{bad y in O} V_y,

over shrinking nonempty opens O. This is an F-vector space by
pointwise multiplication by rational functions where defined.
The operation is exact, commutes with fixed finite diagrams of
linear maps and takes an everywhere nonzero family of vectors to
a nonzero vector. For a rational family of fixed finite dimension
it commutes with tensoring by that family, using a rational basis.

It gives a surjection of A_F-modules

    π : N_F ⊗_F ⟨k^{n_y}⟩ → ⟨M⟩,

with N_F the generic sum. The subscripts on A denote scalar
extension. Equation (2) still **fails** for π. Indeed both sides
commute with the operation. For the right hand side use the image
of the evaluation map

    ker Hom_A(N,π_y) ⊗_k E(N) → E(N^{n_y}).

Hom from N is given by finitely many linear equations on the
images of a fixed number of basis elements, with rational
coefficients. The same applies to E, and the evaluation uses the
fixed finite dimension of E(N). Thus the quotient of the two
sides of (2) retains a nonzero vector.

However E(π) is an epimorphism of F[z]-modules from a possibly
infinite direct sum of the simple modules above. Choose a basis
of the multiplicity space and a maximal independent subfamily of
the nonzero simple images. The corresponding coordinate subsum
maps isomorphically after E. It maps isomorphically before E too.
Indeed take the chosen presentation lifts of π_y and their flags
through the same exact operation. Their terms remain sums of the
fixed indecomposable projectives, since these have finite dimension.
Tops commute with the operation by finite generation of rad A.
The source flags are the generic flags tensored with the
multiplicity space by rationality. Thus on the coordinate subsum
all maps on layers are isomorphisms, hence so are both maps on
tops. Even for infinite projectives
this implies isomorphism by nilpotence of the radical and splitting
the surjections. Taking cokernels proves the assertion.

This splits π, contradicting failure of (2). Necessity of (2)
still holds on infinite sums by using all columns of a projection.
This proves (1).

Finally one can choose indefinitely many q-tuples in the open
with disjoint spectra across the tuples. Each previously chosen
eigenvalue excludes only a proper closed subset by generic
irreducibility. Retain one indecomposable summand per input.
Arbitrary repetitions are covered by (1) by adding split
complements.

There is one detail in passing to first terms. We have only proved
compatibility **within** each list. Fix m once for all q. In a
list the modules giving the same first term are comparable as
submodules of its restricted Hom, by the [diagonal argument](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md#every-subset).
Their dimensions are distinct and at most m dim P₀. Thus we get
at least q/(m dim P₀)−r distinct first terms outside S(0) in that
list. Let q grow and select n−r at a time for any fixed finite n>r.
This proves the required infinitude, including the
[finite-count theorem without ambient AR duality](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md).
