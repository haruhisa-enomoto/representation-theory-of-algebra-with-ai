# Bicompact boundaries have no generic grains

Date: 2026-09-24T07:23:27+09:00
Agent: /root
Status: proved/agent

Let A be a finite-dimensional algebra over an algebraically closed field k,
in arbitrary characteristic. Use left modules and finite-dimensional
generators M,N for a bicompact torsion pair

    (t,f)=(T(M),F(N)).

Here T and F mean closure under extensions and quotients, respectively
extensions and submodules; they do not mean Fac or cogen. A weight theta
weakly separates the pair if theta(t)>=0 and theta(f)<=0. A grain means
an indecomposable pure-injective X with Ext^1_A(cogen X,X)=0. Generic
means infinite-dimensional, indecomposable and endofinite.

**Theorem.**

1. Every rational weak separator of (t,f) is rigid: it belongs to the
   two-term presilting fan. More precisely, for such theta the sum of
   the k-dimensions of the distinct simples of alpha(bar T_theta) is
   at most dim_k M+dim_k N.
2. The closed cosilting set attached to f contains no generic module.
   Thus every infinite grain in this set has a dense chain of
   pp-definable subgroups, is not Sigma-pure-injective, and has
   k-dimension at least dim_k(k^N).
3. After the faithful quotient B=A/ann(f), the definable category whose
   pure-injectives are the Ext-injectives of F=lim f is constructible.
   With M replaced by M/(ann(f))M, and S_B the sum of the simple
   B-modules, it is exactly

       D = {X in Mod B : Hom_B(M,X)=0,
                         Ext^1_B(N,X)=0,
                         Ext^2_B(S_B,X)=0}.                 (1)

   Here constructible means defined by the vanishing of one coherent
   functor, or equivalently finitely many such conditions.
4. If (t,f) is not functorially finite, removing the finitely many
   finite-dimensional points of Zg(D) gives a nonempty constructible
   definable category D_infty. It has no nonzero finite-dimensional or
   endofinite objects. Every nonzero pure-injective object of D_infty
   has k-dimension at least dim_k(k^N).

The faithful quotient preserves and reflects bicompactness and functorial
finiteness. The constructible categories in (3)--(4) can also be inflated
to Mod A. None of these statements supplies a finite-dimensional object
in D_infty, nor excludes its existence. No full campaign target is solved.

## Bounding the whole canonical semibrick

Write u=bar T_theta and W=W_theta. Weak separation says

    T_theta subset t subset u,       f subset bar F_theta.

For any torsion class u, use the ordinary canonical wide category

    alpha(u)={Y in u : ker(h) in u for every h:X->Y, X in u}.

It is wide and closed under submodules belonging to u. In particular,
if X is in u and Y is in alpha(u), then the image of any X->Y belongs
to alpha(u). The latter assertion also follows directly: composing a
map into the image with its inclusion into Y does not change its kernel.

For completeness W is contained in alpha(u). If X in u maps to Y in W,
its image I has theta(I)=0, because I is both a quotient of X and a
submodule of Y. For every quotient Z of the kernel K, the corresponding
quotient of X is an extension of I by Z. Its nonnegative theta-value
therefore gives theta(Z)>=0. Thus K is in u, as required.

Let C be a simple of alpha(u). Take its (t,f)-torsion sequence

    0 -> tC -> C -> fC -> 0.

The quotient fC belongs to u intersect f, hence to W and therefore to
alpha(u). Since alpha(u) is wide, tC is also an alpha(u)-subobject of
C. Simplicity gives either C in t or C in f. In the second case C is
in W and is theta-stable.

Suppose first that C belongs to t=T(M). Then Hom_A(M,C) is nonzero:
otherwise the torsion class {}^perp C would contain T(M), contradicting
the identity of C. Every nonzero M->C is surjective, since its image
is a nonzero alpha(u)-subobject of C.

For finitely many distinct such simples C_1,...,C_r, choose nonzero
maps M->C_i and combine them. The image of

    M -> direct-sum_i C_i

lies in alpha(u), and its projection to every C_i is nonzero. The target
is a semisimple object with distinct simple types in that abelian
category. Consequently the combined map is surjective, giving

    sum_i dim_k C_i <= dim_k M.                              (2)

Now suppose C belongs to f=F(N). Then Hom_A(C,N) is nonzero: otherwise
the torsion-free class C^perp would contain F(N), again excluding C.
A nonzero C->N is injective. Its image has theta-value zero, because
it is a quotient of the theta-stable C and a submodule of N in
bar F_theta. Stability forces its kernel to be zero.

For finitely many distinct such C_i, the image I of the combined map

    direct-sum_i C_i -> N

again has theta(I)=0, by the same quotient and submodule inequalities.
Its kernel is a W-subobject of the semisimple W-object direct-sum_i C_i.
Since each component map is nonzero and the simple types are distinct,
that kernel is zero. Therefore

    sum_i dim_k C_i <= dim_k N.                              (3)

Equations (2)--(3) apply to every finite subset, so alpha(u) has only
finitely many simple isomorphism classes, with the asserted dimension
bound. This counting argument itself works for every real theta over
an arbitrary field.

For rational theta, u is widely generated: u=T(alpha(u)), by Asai's
wide-generation theorem. Every object of alpha(u) has finite length
in that category, since its subobject chains are chains of finite
A-modules. Thus the finite sum of its simples generates u as a torsion
class. Hence u is compact. After scaling theta to an integral weight,
Asai's compactness theorem makes theta rigid. This final rigidity
implication uses algebraic closedness.

The extra step beyond the earlier finite-stable-wall argument is to
bound all simples of alpha(u), including those of positive theta-value.
Finiteness of theta-stables alone would not make u compact.

## Consequence for reduction by rank

The cone of weak separators is rational polyhedral. To see this,
it suffices to impose nonnegative values on the dimension vectors of
all quotients of M, and nonpositive values on all submodules of N.
There are finitely many such vectors. Quotients of finite sums of M
have filtrations by quotients of M, and submodules of finite sums of N
have filtrations by submodules of N, so these conditions also control
T(M) and F(N).

Consequently a nonzero real weak separator implies the existence of
a nonzero rational one. The preceding theorem makes it rigid. If the
torsion pair were a counterexample of minimum possible number of simple
module classes, its compatible nonzero two-term presilting object
would contradict tau-tilting reduction. When its module part U is
nonzero, the pair belongs to the reduction interval of U, and Claim 16
reduces the number of simples. If the module part is zero, its nonzero
shifted projective part P instead forces Hom_A(P,t)=0. The corresponding
nonzero injective then belongs to f, contradicting the dual exclusion
in the same claim. Thus a minimum-rank counterexample has no nonzero
real weak separator.

This sharpens, rather than refutes, the earlier necessary alternative
in Claim 74: the nonrigid weak-wall branch is now excluded. The case
with no nonzero weak separator remains open.

## Excluding generic grains from the cosilting boundary

Pass to B=A/ann(f), so B belongs to f. This is the canonical faithful
reduction of Claim 8: ann(f) is the torsion radical of the regular
module A. The small pair remains bicompact. Put F=lim f and let X be
an indecomposable Ext-injective of F. Such objects are pure-injective
and form its closed cosilting set.

Suppose X were generic, and set E=End_B(X). Every finite first syzygy
over B belongs to f, so Ext^1_B(f,X)=0 gives id_B X<=1. Thus

    theta(Y)=length_E Ext^1_B(Y,X)-length_E Hom_B(Y,X)          (4)

is an integral additive function on K_0(mod B). The groups have finite
E-length as subquotients of finite sums of X. For finite Y in t, Hom
vanishes, so theta(Y)>=0. For Y in f, Ext vanishes, so theta(Y)<=0.
The first part of the theorem therefore makes theta rigid.

On the other hand, the endomorphism-length argument identifies

    F_theta=cogen_B X.                                      (5)

Here is why faithfulness of X itself is unnecessary. Its finite cogen
class is a torsion-free class by cogen-rigidity. The corresponding
torsion class is {}^perp X. Formula (4) is strictly negative on every
nonzero member of cogen X, and nonnegative on {}^perp X. These statements
also hold for their submodules and quotients, respectively. Comparing
the two torsion pairs proves (5), just as in the Euler-functional note;
the needed injective-dimension bound has already been obtained from f.

Since theta is rigid, F_theta is functorially finite. A grain with
functorially finite finite-cogen class is finite-dimensional, contradicting
that X is generic. This proves assertion 2 without assuming E-finiteness,
tameness, or commutative endomorphisms.

An infinite point of this closed cosilting set with no dense pp-subgroup
chain would have a generic point in its closure by the previously audited
Krause extraction argument. That point would still belong to the same
closed set, which we have just excluded. The pp-chain and dimension
consequences now follow from the established chain-condition and
countability tests.

## Finite equations for the Ext-injective spectrum

Still work over B, with B in f, and abbreviate the reduced generator
M/(ann(f))M to M. Since f=M^perp on finite modules,

    F=lim f={X in Mod B : Hom_B(M,X)=0}.                      (6)

Indeed Hom_B(M,-) commutes with filtered colimits; conversely every
finite submodule of an object of the right-hand class lies in f.

For an arbitrary B-module X, not assumed pure-injective, one has

    Ext^1_B(f,X)=0
       iff Ext^1_B(N,X)=0 and id_B X<=1.                      (7)

In the forward direction N and all finite first syzygies belong to f.
Dimension shifting and Baer's criterion give the two conditions.
Conversely, when id_B X<=1 the finite modules Y with Ext^1_B(Y,X)=0
are closed under submodules, extensions and finite sums. Containing N,
they contain F(N)=f. Finally id_B X<=1 is equivalent to the single
condition Ext^2_B(S_B,X)=0, by induction on finite length and the same
Baer criterion. Equations (6)--(7) give exactly (1), including for
modules that are not pure-injective.

Hom from a finite module and Ext^i from a finite module are coherent
functors over B. Their three vanishing conditions combine into one
coherent-functor condition. Thus D is constructible.

The pure-injectives in D are precisely the Ext-injectives of F. For
the nontrivial direction, consider an extension of any Y in F by a
pure-injective X in D. Every map from a finite module to Y factors
through a finite submodule of Y, which lies in f. Pullback there splits
by (7), so the extension is pure-exact. Pure-injectivity of X splits
it. The reverse finite Ext vanishing follows from the definition.
Moreover, a relative Ext-injective is pure-injective: its pure-injective
envelope and the pure quotient both belong to the definable category F,
so that embedding splits. Equivalently these are Prod C for a cotilting
B-module C inducing F.

Notice the essential limitation: (7) for an arbitrary X supplies
Ext-injectivity against finite f, not against all of F. The latter
conclusion used pure-injectivity. Constructibility does not make every
object of D an Ext-injective or a pure-injective.

## Removing the finite points

The finite indecomposables in D form a compatible tau-inverse-rigid
set, so there are at most the number of simple B-module classes.
Indeed every finite sum lies in f and is Ext-injective on f, hence
is tau-inverse-rigid. The standard bound on its indecomposable summands
gives the assertion.

Finite-dimensional indecomposable modules are open and closed points
of the Ziegler spectrum of an Artin algebra. Let V be this finite set
of points of D. The complement of Zg(D) is compact open, by
constructibility. Therefore

    Zg(D_infty)=Zg(D) minus V

is closed with compact open complement, defining a constructible
subcategory D_infty. If the original pair is not functorially finite,
this closed set is nonempty: otherwise its entire cosilting set would
be a finite set of finite modules, making f their finite cogen class.

There are no finite indecomposables in D_infty by construction, and no
generic points by assertion 2. Every endofinite module is a direct sum
of indecomposable endofinite modules, so D_infty has no nonzero
endofinite object at all. A nonzero Sigma-pure-injective object would
have an indecomposable Sigma-pure-injective summand; the extraction
theorem would give an excluded endofinite point in D_infty. Thus there
is no such object. The pure-injectivity dimension lemma now gives the
stated lower bound for every nonzero pure-injective in D_infty,
including a possible superdecomposable one.

Inflation from B to A preserves these purity conditions, endomorphism
rings and finite dimensions. The B-module condition is itself one
coherent vanishing condition over A; constructibility is transitive.
Thus the categories also have the stated interpretation over A.

## Evidence and remaining scope

- Sota Asai, *The wall-chamber structures of the real Grothendieck
  groups*, [arXiv:1905.02180v2](https://arxiv.org/abs/1905.02180v2),
  `source/chamber_structure_arXiv2.tex`, lines 1513--1545:
  wide generation of rational numerical torsion classes, its
  characterization by alpha, and the inclusion of W_theta in alpha.
- Sota Asai, *Bicompact torsion classes and conjectures on brick infinite
  algebras*, [arXiv:2604.04505v1](https://arxiv.org/abs/2604.04505v1),
  `source/bicompact_tors1_arXiv1.tex`, lines 852--914:
  compactness of bar T_theta forces rigidity for integral theta over
  an algebraically closed field. The official version histories of
  both Asai sources were checked on September 24.
- Angeleri Hugel--Sentieri, *Wide coreflective subcategories and torsion
  pairs*, arXiv:2304.00845v1, `source/arxiv-source.tex`, lines 437--484:
  the definition and closure properties of alpha.
- Kevin Schlegel, *Infinite tau-tilting theory*, arXiv:2606.23297v1,
  `source/preprint.tex`, lines 245--310: the closed set of relative
  injectives and the passage from finite Ext vanishing to large Ext
  vanishing for a pure-injective. Lines 808--822 give generic extraction
  in defined Krull--Gabriel dimension and also recall that this
  hypothesis implies tameness. The resulting Asai special case is
  already covered by Claim 71, so it is not counted as a new class here.
- Kevin Schlegel, *Constructible Subcategories and Unbounded
  Representation Type*, [arXiv:2507.22192v1](https://arxiv.org/abs/2507.22192v1),
  `source/main.tex`, Section `Constructible Subcategories`, lines 204--301:
  coherent vanishing, compact complements, transitivity, and Hom/Ext
  examples. The same source explicitly allows nonzero constructible
  categories with no finite-dimensional objects. Its Brauer--Thrall
  statements therefore do not exclude D_infty. The official version
  was checked on September 24.
- The [faithful-reduction note](2026-08-10-145050-faithful-reduction-and-reiten-ringel-towers.md),
  [rank-reduction note](2026-08-10-210857-tau-tilting-reduction-of-counterexamples.md),
  [Euler-functional proof](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md),
  [pp-extraction proof](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md),
  and [dimension test](2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)
  supply the previously audited inputs with their source locators.

The proofs above give a restriction on a bicompact boundary, not an
existence theorem for a generic grain there. Indeed such a generic grain
has now been excluded. A proof by large modules must therefore force a
finite point in D_infty using its extra cogen-rigidity, or establish a
chain condition incompatible with its existence. Finitely many coherent
equations alone have not supplied either implication.

## Canonical implications

Claim 74 gains rigidity of rational weak separators and exclusion of all
nonzero real weak separators for a minimum-rank counterexample. The
large-module package gives a constructible description of bicompact
cosilting boundaries and excludes their generic points without a global
E-finiteness hypothesis. The remaining Asai case has the explicit
nonzero constructible category D_infty above. The campaign remains
active and none of its eight full targets is resolved.
