# Cluster-tilting objects over exterior dg algebras

Date: 2026-09-11T19:21:43+09:00
Agent: /root
Status: proved/agent

Independent audit: [2026-09-11-192143-exterior-dg-cluster-independent-audit.md](2026-09-11-192143-exterior-dg-cluster-independent-audit.md). The count proof is independent of the
classification source used in Section 6. No owner verification or
publication-novelty certification is claimed.

## Result

Let k be any field, r>=3 odd, and q>=2 even. Let

    E = exterior_k(x_1,...,x_r),  |x_i|=q,  d_E=0,
    L=qr,  d=L-1,  C=pvd E/per E.

Here the exterior relations are x_i^2=0 and x_i x_j=-x_j x_i, including
their characteristic-two interpretation. The displayed degrees are
cohomological degrees.

Every basic d-cluster-tilting object of C has exactly one indecomposable
summand. More strongly, every nonzero d-rigid object of C is isotypic,
meaning that all its indecomposable summands are isomorphic. Throughout,
d-rigidity means vanishing of Hom(X,X[i]) for 1<=i<=d-1.

Over an algebraically closed field of characteristic zero, the basic
d-cluster-tilting objects are precisely the shifts k[j], j in Z.
Every nonzero d-rigid object is a finite direct sum of one such shift.

E has a strict graded symmetrizing trace in degree L: use the coefficient
of x_1...x_r. Its ordinary Nakayama sign on a generator is (-1)^(r-1)=1,
and all cohomological degrees are even. Hence DE=E[L] as dg bimodules.
The established cobar/Koszul construction and cluster theorem identify C
with the generalized d-cluster category of a smooth connective L-CY dg
algebra with H^0=k; its canonical simple object k is d-cluster-tilting.
These are the source-checked construction ingredients of claim 161.

The first new host is the eight-dimensional exterior algebra with three
generators of degree two, giving d=5. In characteristic different from
two the primitive coproduct is not a dg coproduct on E with the usual
cohomological signs: the coproduct of x_i^2 would contain 2x_i tensor x_i.
The auxiliary parity used below resolves this issue.

This is a full result for this family, not a resolution of the universal
Hanihara-Iyama constant-summand conjecture.

## 1. Auxiliary parity and the quotient functors

First assume char k !=2. Give each x_i an additional odd parity. In the
symmetric category of complexes of super vector spaces the braiding on
homogeneous elements has sign

    (-1)^(cohomological_degree_product + parity_product).

The differential preserves parity. With this braiding E is a
cocommutative Hopf algebra object, with primitive generators, counit zero
on each generator and antipode x_i to -x_i.

Let D be the idempotent-complete singular category of dg super E-modules,
and let U:D to C forget parity. Equivalently use the skew group algebra
E#kC_2 for the automorphism sigma(x_i)=-x_i, and take the corresponding
idempotent completion of its singular quotient. Write 1 for the even
trivial module and f for the odd trivial module. Then f tensor f=1.

The tensor product descends to D, and D is a rigid symmetric monoidal
triangulated category. Here are the finiteness and quotient details.
The finite-model argument of claim 162 applies over the split semisimple
degree-zero part kC_2. Thus every finite-cohomology object has a model
with finite underlying vector space. Hopf untwisting identifies a free
E-module tensored diagonally with such an object with a free E-module
tensored with its underlying vector-space complex. This is perfect.
Consequently per E is a tensor ideal inside pvd E in the super category.
Finite vector-space duality, with the antipode, gives duals and preserves
perfect objects. These constructions extend to the idempotent completion.

Induction I:C to D and U are biadjoint and exact. They preserve perfect
objects because E#kC_2 is finite free over E on both sides. The counit
I U to id splits by averaging. For X in D there is the standard
regular-representation decomposition

    I U X = X direct_sum (f tensor X).                     (1)

All these adjunctions and splittings descend to the singular quotients
and their idempotent completions.

For right E-modules use LEFT tensoring by f. Its underlying E-action is
unchanged, so U(f tensor X)=UX coherently, using the fixed basis of f.
Right tensoring X tensor f instead twists the action by sigma and would
require a parity-operator identification. Equation (1) and biadjunction
give the composition-compatible decomposition

    Hom_C(UX,UY)
      = Hom_D(X,Y) direct_sum Hom_D(f tensor X,Y).          (2)

At the dg level this is just the even/odd decomposition of all underlying
E-linear maps; the quotient adjunction gives the same formula in D and C.

## 2. The two trivial parity objects form a cluster-tilting subcategory

Put P=add(1 direct_sum f). Since I(k)=1 direct_sum f and U I(k)=k^2,
the object I(k) is d-rigid. If

    Hom_D(I(k),Z[i])=0 for 1<=i<=d-1,

adjunction and cluster-tilting of k imply UZ belongs to add k. The split
counit makes Z a summand of I UZ and therefore an object of P. The other
orthogonality follows from the other adjunction. Thus I(k) is
d-cluster-tilting.

Formula (2) applied to k, together with End_C(k)=k, shows

    End_D(1)=End_D(f)=k,
    Hom_D(1,f)=Hom_D(f,1)=0.

The full tensor subcategory P is therefore the category of finite super
vector spaces, generated by these two trivial modules. It has the usual
faithful monoidal functor to ordinary finite vector spaces, which forgets
parity. This functor need not preserve the symmetry.

The odd parity of the top trace is irrelevant here: no untwisted
d-Calabi-Yau structure upstairs is asserted. Cluster-tilting of I(k)
was proved by adjunction from C.

## 3. Every downstairs rigid object has a parity lift

Claim 162 gives a finite graded zero-differential representative M for
every rigid object of C. Split that representative according to its
cohomological degree modulo q. On the component with residue epsilon,
assign to degree j the auxiliary parity

    (j-epsilon)/q modulo 2.                                (3)

Each generator raises degree by q and changes parity by one, so (3)
defines a super E-module structure. Its differential is zero. Thus every
d-rigid object has a lift X in D, without a restriction to particular
graded modules or to liftable mutation components.

For a d-rigid UX, formula (2) gives all parity versions of its rigidity:

    Hom_D(f^a tensor X,X[i])=0
      for a=0,1 and 1<=i<=d-1.                             (4)

## 4. The internal endomorphism algebra is separable

Let X be a lift of a nonzero d-rigid object. Tensor adjunction, symmetry
and (4) imply that the internal endomorphism object

    A=X tensor X^*

is orthogonal to I(k) in degrees 1,...,d-1. Hence A belongs to P.
By symmetry, X^* tensor X also belongs to P.

Evaluation ev:X^* tensor X to 1 is nonzero, since otherwise a duality
triangle identity would make id_X zero. As P is semisimple, ev has a
section s:1 to X^* tensor X. The usual multiplication on A contracts
its middle X^* tensor X. The map

    id_X tensor s tensor id_(X^*): A -> A tensor A

is a section of multiplication and is an A-bimodule morphism. Both
module identities follow by contracting the outer factors; they impose
no centrality condition on s. Thus A is a separable algebra object of P.

Apply the parity-forgetting fiber functor on P. It gives a separable
finite-dimensional ordinary algebra. This algebra is exactly

    End_C(UX).                                             (5)

To check multiplication as well as vector spaces, identify its parity-a
piece by tensor adjunction as

    Hom_D(f^a,A) = Hom_D(f^a tensor X,X).

Under (2) these are all parity components of the underlying endomorphisms.
For u in the first piece and v in the second, internal multiplication
acts by u(v(x)). Left tensoring f requires no crossing of parity factors,
so this is ordinary composition, without a signed cocycle. A separability
section remains a bimodule section under a monoidal functor. Therefore
(5) is a separable algebra over k, in particular semisimple.

## 5. Compatible indecomposables cannot be distinct

Suppose a downstairs d-rigid object contains nonisomorphic nonzero
indecomposable summands M and N. Choose lifts X and Y and apply Section 4
to X direct_sum Y. Since End_C(M direct_sum N) is semisimple, its two
nonisomorphic indecomposable blocks have zero cross morphisms:

    Hom_C(M,N)=Hom_C(N,M)=0.

The cross internal Hom X^* tensor Y belongs to P, as a summand of the
internal end object of X direct_sum Y. Its fiber is the corresponding
space Hom_C(M,N), so it is zero by faithfulness of the fiber functor.
Evaluation for X splits, as above. Hence Y is a retract of

    X tensor X^* tensor Y = 0,

a contradiction. This proves that every nonzero d-rigid object is
isotypic. In particular every basic d-cluster-tilting object has one
summand, over every field of characteristic different from two.

In characteristic two E itself is a connected nonnegative graded
cocommutative dg Hopf algebra with DE=E[L]. Claim 161 proves the same
isotypy and count directly. This completes the all-field result.

If k is algebraically closed and char k !=2, an indecomposable M has
local endomorphism ring, and (5) makes that ring separable and semisimple.
It is therefore k. The one-dimensional fiber makes X tensor X^* equal
to 1 or f; its nonzero algebra unit excludes f. Hence X tensor X^*=1,
and the lift is tensor-invertible in D. The next section identifies these
lifts at characteristic zero.

## 6. Classification in characteristic zero

Assume k is algebraically closed of characteristic zero, and take a finite
graded super representative X=M for a nonzero indecomposable d-rigid
object. Let A=M tensor M^*, with its finite grading and zero differential.
Section 5 shows its image is 1 in D.

The positive graded orbit formula applies compatibly with parity. This
can be obtained by taking the parity components of the equivariant
connected calculation of claim 162. Alternatively, the covering algebra
E#kC_2 is uniformly graded Frobenius: each projective socle has the same
top-degree shift L, although its Nakayama automorphism may permute the
two simples. Minimal covers and injective envelopes have the same support
inequalities as in the proof of 162, so that proof gives the same orbit
formula. Symmetry of the cover is not needed for this calculation.

With F=Omega(1) on graded super stable modules, orbit isomorphism to 1
and the local-endomorphism argument imply that the projective-free
graded part of A is F^n k for some n in Z. Graded super duality sends
F^n k to F^-n k and fixes A up to isomorphism: the latter follows from
symmetric double duality of M tensor M^*. The support inequalities make
F act freely on nonzero graded indecomposable isomorphism classes.
Consequently F^n k=F^-n k forces n=0. Thus

    M tensor M^* = k direct_sum P

as graded super modules for a graded projective P. In particular M is an
endotrivial supermodule after forgetting the integer grading.

Andrew J. Talian's *On endotrivial modules for Lie superalgebras*,
[arXiv:1306.2582v3](https://arxiv.org/abs/1306.2582v3),
`source/arxiv-source.tex:1095-1113,1872-1877,1947-1953`, identifies the
relevant principal-block problem with the exterior algebra on r odd
generators, and classifies its endotrivial supermodules as syzygies of
the even or odd trivial module, up to projective summands. The hypotheses
are algebraic closedness and characteristic zero. Left/right conversion
uses the bijective antipode, preserving projectives and syzygies.

It follows, after forgetting parity, that M is stably isomorphic to
Omega^a k for some a. This stable isomorphism respects the integer
grading up to one shift. Indeed decompose it and its inverse into their
finitely many homogeneous components. The weight-zero part of their
composite writes id_M as a finite sum of homogeneous composites.
The stable degree-zero endomorphism ring of the indecomposable graded M
is local, so one composite is a unit. It gives a graded stable isomorphism
between M and one shift of Omega^a k; both are indecomposable. Therefore

    M = Omega^a k(s) in graded stable modules,
    M = k[s-a] in C.

All shifts of k are d-cluster-tilting. Together with the isotypy result,
this proves the classification in the statement. This source-dependent
classification is not used by the all-field count proof.

## Scope of the campaign conclusion

The exact target remains Hanihara-Iyama's constant-summand conjecture,
[arXiv:2508.12836v2](https://arxiv.org/abs/2508.12836v2),
`source/correspondence.tex:1755-1757`, already recorded in the final
paragraph of the 12:20 Hopf note before the fixed-pool restriction.
The same-day forward-citation report remains the current target check.

This note closes the indicated exterior family. Its proof requires a
parity-compatible Hopf tensor structure and lifting of rigid objects to
that cover. It does not apply to an arbitrary graded symmetric algebra,
or to a general nonformal positive Koszul dual. Neither count nor
classification here completes the active free goal.

Talian's theorem is a known classification ingredient, not a prior
settlement of the dg cluster statement inferred without comparison.
No exhaustive novelty claim for this result is made. The versioned source
was filed with the repository helper. No computation or data file was
produced.

## Canonical implications

Record the all-field count and the characteristic-zero classification.
The exterior family above no longer supplies a possible unequal-count
example. The universal conjecture, free goal and resolution counts are
unchanged.
