# A cycle in a poset detects exactly when the twisted differential violates generalized ARC

Date: 2026-12-25T16:59:59+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give a family for which a graph decides whether
the first step of the construction works. One may
use **the whole diagram of a finite poset**. The
higher cohomology and the number of independent
cycles are unrestricted. One may also put the
differential on just some of the vertices. Even
the face poset of a simplex works this way.

## 1. The criterion

Take a finite poset P and any full subposet H.
Work with finite left modules over a field k. For
i≤j in H take λᵢⱼ∈k* with λᵢᵢ=1 and

    λᵢₖ=λᵢⱼ λⱼₖ                       (i≤j≤k in H).

Use the algebra R of diagrams Y of vector spaces
on P, with an additional square-zero differential
d_i at each i in H. Require only

    Y(i≤j) d_i = λᵢⱼ d_j Y(i≤j)       (i≤j in H).                      (1)

Thus a comparison in H may be a composite through
vertices outside H. Call the product of λ along
a walk in the comparability graph of H its transport,
using inverse factors for steps downwards.

**Theorem.** The following are equivalent.

1. Some closed walk in H has transport of infinite
   multiplicative order.
2. R violates the generalized Auslander–Reiten
   conjecture. Here this means a module U of infinite
   projective dimension with Extⁱ_R(U,U⊕R)=0 for
   all sufficiently large i.
3. There is a module M of infinite projective dimension
   with a one-dimensional space at each vertex of
   an induced cycle of length at least four in H,
   with [M,M] consisting of k in degrees zero and one,
   Ext^{>1}_R(M,R)=0 and

       Tor_i^R(Extʲ_R(M,R),M)=0                       for all i,j≥0.

   Here brackets denote all Ext including Hom. In
   particular I_R(M,M)=RHom_R(M,R)⊗ᴸ_R M is acyclic.

All R satisfy ordinary ARC. Both regular injective
dimensions are at most the longest chain length ℓ
in P, measured in strict steps. A module has finite
projective dimension if and only if every d_i has
zero homology. From position 2ℓ+2 in **each**
minimal resolution all projective terms are isomorphic
and the syzygies have the same dimension vector.
When 1 fails, every such sequence of syzygies is
eventually periodic. When 1 holds, the **same M**
in 3 gives an ordinary ARC counterexample over a further
algebra by the [cube](../../auslander-reiten-counterexample/notes/2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#5-making-b-from-a-module-with-a-line)
with indices 6,8. The [version using maps of
diagrams](../../auslander-reiten-counterexample/notes/2026-12-25-164307-maps-of-cubes-with-one-commutator-in-a-prescribed-submodule.md#1-the-construction)
also works with these indices.

Two consequences describe how general the input is.
Assume k has a unit of infinite order.

* For fixed H, some λ works precisely when the
  integral first homology of its order complex has
  positive rank. In particular one can take H=P
  for any such P.
* Allow H to vary inside a given P. Some H and λ
  work precisely when the comparability graph of
  P has an induced cycle of length at least four.
  In graph terminology this says it is not chordal.

When H itself is an alternating cycle, §5 recognizes
**all** the generalized failures by ordinary homology
and invertibility of the arrows.

These are criteria for (1). No assertion of necessity
is made for constructions of ARC by other means.

### Picking the cycle

Take a shortest closed walk with infinite-order
transport. It has no repeated vertices except at
its ends and no chord. Indeed a repeat or chord
would give two shorter walks whose transports multiply
to the original one. A finite product of elements
of finite order in k* has finite order. A triangle
is a chain of three comparable vertices and has
transport one. The same holds for immediate reversal.
Two consecutive edges cannot both go up or both
go down since this would give a chord. Thus the
vertices form an alternating cycle with no other
comparisons, also called a crown. Denote this
subposet by W. Its category algebra is hereditary,
the path algebra of the alternating cycle.

Conversely, on any such W taken as H one can put
q of infinite order on one edge and 1 elsewhere.
For fixed H the transport of closed walks factors
through integral first homology by the triangle
identities. If this finitely generated group has
rank zero the transports all have finite order.
For positive rank choose a surjection to ℤ, represent
it by an integer edge cocycle and exponentiate by q.
Concretely set the integers zero on a spanning forest
and use on each other edge the value on the cycle
it closes. The triangle equations are exactly the
relations needed. This proves both consequences.

## 2. Restriction to the vertices with a differential

Here is the homological fact that permits arbitrary
surrounding diagrams. Write A=kP, e the sum of the
idempotents in H and C=eAe=kH. Both algebras have
finite global dimension by resolving their simples
from the maximal vertices downwards. Write σ for
scaling the structure maps in H by λ. It is an
exact symmetry of C-mod with inverse scaling by λ⁻¹.
Let

    B=C⋉σ(C),                  R=A⋉(Ae⊗_C σ(eA)).

The bimodules use the right actions on the arguments.
The ideals have square zero. By induction and restriction
a structure map on Y for the second ideal amounts to
d:σ(eY)→eY. Requiring the ideal to square to zero
says d σ(d)=0, giving exactly (1). Also eRe=B.
Compare [the projective corner construction](2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#1-putting-the-differential-at-a-corner).
Here Ae need not be projective on the right. If H
is empty then R=A and all assertions not conditional
on 1 are immediate. Assume H nonempty.

### Finite projective and injective dimension

Write R_i for the diagonal algebra at i. It is k
off H and k[d]/(d²) on H. Both are self-injective,
by the scalar pairing or the pairing taking the
coefficient of d in the product. All blocks e_j R e_i
are projective as left R_j and right R_i modules.
To see this, note that there are no backward entries
by the tensor formula and that

    Re ≃ Ae⊗_C B,                     eR ≃ B⊗_C eA                       (2)

on the corner sides. These identities follow by
separating the two summands. For j in H the j-th
row of eR is free over the dual numbers. Its summands
are the row of eA and the same row with the twist,
interchanged in one direction by d_j. For i in H
use the column version of (2).

A module that is projective on all diagonal algebras
has projective dimension ≤ℓ. Indeed map onto it the
sum of the inductions of its vertex modules from
R_i. The kernel is again vertexwise projective by
splitting at each vertex. It can be nonzero only
strictly above a vertex in the original support,
since the diagonal term maps by the identity.
Repeat along strict chains. Conversely restriction
to every diagonal algebra is exact and preserves
projectives, so finite projective dimension requires
vertexwise projectivity. This is exactly zero
homology of the differentials by splitting the
spaces of cycles and boundaries over k. The same
argument on duals gives the corresponding injective
dimension statement. In particular both regular
bounds follow, and **simples off H have injective
dimension ≤ℓ**.

### The actual tails of minimal resolutions

Let P_j be the terms of a minimal resolution of an
R-module U. The last observation shows that for
j>ℓ **all projective generators lie in H**, by
testing Ext into the simple tops outside H. Thus
P_j≃Re⊗_B eP_j in this range. By taking cokernels
we get

    Ω_R^j U ≃ Re⊗_B eΩ_R^j U                        (j>ℓ).               (3)

Moreover, restricting this tail by e gives a minimal
projective resolution over B, since the surviving
projectives restrict to the corresponding B-projectives
and radical maps stay radical by rad B=e(rad R)e.

For a B-module V=(Z,d) there is an exact sequence

    0 → (σZ,−σd) → B⊗_C Z → V → 0.                                    (4)

Indeed the free module on Z is Z⊕σZ with differential
the identity from the first summand, twisted once,
to the second. In these coordinates the kernel is
the graph v↦(−d v,v). Restriction to C is exact
and takes B-projectives to C-projectives. After
ℓ+1 syzygies over B the underlying module is therefore
C-projective since gl.dim C≤ℓ by the same chain
argument with vertex algebras k. Also there is no
B-projective summand. Indeed B has the same regular
bound by the argument for R applied on H. At any
index i>ℓ the projection of an i-th syzygy onto
a projective summand would therefore extend to
the preceding projective, contradicting minimality.

From this point on (4) is a projective cover. Its
kernel has no projective summand since changing
sign and twisting is an equivalence. A surjection
from a projective which is not a cover would have
an extra projective in its kernel. Consequently,
writing m=2ℓ+2 and eΩ_R^m U=(Z,d), we obtain

    Ω_R^{m+r} U ≃ Re⊗_B (σʳZ,(−1)ʳσʳd)                     (r≥0).        (5)

The projectives are Re⊗_C σʳZ, all isomorphic since
σ fixes the vertex projectives up to isomorphism.
By (2) the underlying A-modules in (5) are Ae⊗_C σʳZ,
also all isomorphic. Only the differentials need
continue to change.

If all closed transports have finite order, a
single power of σ is naturally the identity.
Indeed take a common multiple of the orders on
fundamental cycles for a spanning forest.
Transport for this power is a ratio of vertex
scalars, obtained along the forest. Doubling the
power absorbs the sign too, and the vertex change
of bases also intertwines the differentials.
Thus (5) gives actual eventual periodicity.

If Ext from U to U⊕R eventually vanishes, any fixed
syzygy sufficiently far out has zero positive
regular Ext and still has eventually zero self-Ext,
by dimension shifting. A stable period then forces
that syzygy to be projective. Indeed the stable
identity would otherwise yield nonzero extensions
at arbitrarily high multiples of the period. Here
Extⁱ(G,G) equals stable Hom from ΩⁱG to G for i>0
when G has zero positive regular Ext, by shifting.
This proves 2 implies 1.

### Why the intermediate algebra satisfies ARC

One may use the [growth forced by
rigidity](../../auslander-reiten-counterexample/notes/2026-12-08-165907-geometric-rigidity-bounds-the-number-of-small-syzygies-of-an-auslander-reiten-witness-over-any-field.md)
(proved/agent) and bounded dimensions. Here is
also a direct proof for this family.

Suppose U has Extⁱ_R(U,U⊕R)=0 for all i>0.
Put G=Ω_R^m U as in (5), V=eG. Then G has the
same vanishings by dimension shifting in both
arguments using the regular vanishing. Moreover

    Extⁱ_B(V,V)=Extⁱ_R(G,G)

since the minimal resolution of G uses only generators
in H, where restricting it gives the resolution of V
and the same Hom complex. In particular V is rigid.

The finitely many λᵢⱼ generate a finitely generated
abelian group. Raise them to a common power b so
that the resulting group is free abelian. Express
λᵢⱼ^{2b} as monomials in a free basis of the latter
group. Substituting independent variables T₁,…,T_r
for the basis gives scalars μᵢⱼ(T) satisfying all
triangle identities, since they hold on exponents.
Twist V by these multipliers, leaving d unchanged.
Over k(T) this gives a module V(T) specializing to
V at T=1.

In fact V(T) is isomorphic to V after extending k(T)
to the fraction field of the formal power series at 1.
To see this, make the matrices agree with their
constants by successive basis changes. If they
already agree below degree l≥1 in T−1, then in
each monomial of degree l the difference satisfies
the derivation rule for a first-order deformation
of a representation, by multiplying the matrices.
It therefore defines a self-extension by using
that difference as the off-diagonal entry of a
two-by-two block representation with diagonal V,V.
Since Ext¹_B(V,V)=0 the extension splits, so the
difference is a commutator with a change of basis.
The change equal to the identity plus the appropriate
matrix times the monomial corrects that coefficient.
Their successive products converge in the power
series ring to an invertible basis change. The same
argument works with any number of variables, including
the trivial case of no parameters.

Now twist the isomorphism by σ^{2b}. On the variable
side this just rescales the variables by the chosen
basis elements. To make this last comparison precise,
isomorphism after extension implies isomorphism over
k(T) when T is nonempty. The space of intertwiners
is the solution of linear equations, and an invertible
one exists over the infinite field k(T) if the
determinant on that space is not identically zero.
Thus the substitution can be made on the rational
isomorphism. We get V≃σ^{2b}V over that field.
For no parameters the assertion already holds.
By (5) G acquires a positive period after field
extension, so the stable identity argument forces
projectivity. Vanishing of Ext persists under this
extension, and projectivity descends by the linear
equations splitting a projective surjection. Thus U
has finite projective dimension. Its last minimal
projective would detect positive regular Ext unless
U itself were projective.

## 3. The representation from the cycle

Assume 1 and use W from §1. Put f equal to the sum
of its vertex idempotents, D=fAf=fCf=kW, and q
equal to the transport of the chosen walk. Put a
line at every vertex of W with nonzero edge maps
and total transport u. Call this D-module Z_u,
choosing for example one edge to carry the entire
transport. The usual quiver calculation gives

    [Z_u,Z_v] = 0 for u≠v,                 [Z_u,Z_u] = k in 0,1 only.

Indeed the matrix from vertex scalars to edge
scalars is square. Removing one edge identifies
all scalars after rescaling. The missing equation
is multiplication by the difference of transports.
The quiver is hereditary. Moreover σ restricted to
the cycle changes u to qu.

Use **u≠1**, for example u=q. Extend the diagram
freely to P, and give it zero differential on H,

    M = Af⊗_D Z_u,                 X = Cf⊗_D Z_u,             eM=X.       (6)

We verify that the necessary inductions agree with
derived induction. The verification is also a way
to draw the representation at all the other vertices.

At v in P the right D-module e_v Af is the constant
right diagram on the down-set of cycle vertices
≤v, extended by zero. Evaluate the induced quiver
resolution of Z_u there. Its edge column has one
copy of k for each edge with both ends in that
down-set, its vertex column one for each vertex.
The differential identifies the two ends of each
edge with the specified nonzero ratio. Indeed
having the upper endpoint in the down-set suffices
for both endpoints to be there. For a proper subset
we get a forest and the columns are independent
by removal of leaves. For the full cycle they are
independent since u≠1. This proves

    Tor_{>0}^D(Af,Z_u)=Tor_{>0}^D(Cf,Z_u)=0.

The module (6) thus has one dimension per component
of that forest at v, and zero if the whole cycle
is below v. The maps are induced by inclusion of
down-sets with the given ratios. This explains
the choice u≠1 even when the whole poset has a
maximum. Inside H no vertex can lie above the whole
cycle, since the triangle identities for λ would
then make q=1. Consequently induction to C is
underived on **every** Z_v, v∈k*. In particular
X has projective dimension at most one. Its
twists σⁿ X are the inductions of Z_{qⁿu}. This
follows by twisting on the induced projectives,
or by adjunction to restriction to W. Induction
on these modules preserves all Ext and Hom by the
resolution and f(Cf⊗_D−)=1.

### All the tests on one projective resolution

Let Q₁→Q₀ be the two projectives just used over C,
with cokernel X. In degree n≥0 take

    ⨁_{r+i=n} Re⊗_C σʳQ_i,                 i=0,1.

Use precisely [the differentials of the twisted
resolution](2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#2-both-tests-from-one-projective-resolution).
Along i take the projective presentation with sign
(−1)ʳ. To decrease r by one, identify the summand
Ae⊗_C σʳQ_i with the ideal summand at r−1, and
kill the ideal summand at r. These are R-linear
maps by (2), induced from the corresponding B-maps.
The differential squares to zero. Over A the pairs
of identities give contractible complexes, leaving
the presentation Ae⊗_C Q. That is the induced
presentation over A already checked for (6).
This proves exactness without assuming induction
exact on all modules.

Mapping to M kills the maps decreasing r. Thus

    Extⁿ_R(M,M) = ⨁_{r+i=n} Extⁱ_C(σʳX,X).

This is the claimed pair of lines since q has infinite
order. For any R-projective J we also have

    Extⁱ_R(M,J)=Extⁱ_C(X,σ eJ₀),

where J=R e_j has J₀=A e_j and we use sums and
summands. Indeed eJ=B⊗_C eJ₀ by (2). Mapping the
resolution into J reduces by adjunction to mapping
the original B-resolution into this induction. Its
second summand at r=0 computes the indicated group,
and modulo that subcomplex the first summands at r
cancel the second summands at r+1 by σ. In particular
the groups vanish for i>1. This also works for
J=Re⊗_C T with T projective over C, using eJ₀=T.

Finally take the resolution itself as the list
of projective targets. The maps decreasing r
now act by zero in Ext, since they kill the
second summand just used. For each r≥0 and
each i the row is therefore a sum of pairs

    Extⁱ_C(X,σʳ⁺¹Q₁) → Extⁱ_C(X,σʳ⁺¹Q₀).

Each pair is an isomorphism in every degree by
[X,σʳ⁺¹X]=0. These are the Tor tests in 3 since
evaluation identifies Extⁱ_R(M,−) on projectives
with tensor by Extⁱ_R(M,R). The acyclicity of
I_R(M,M) follows too, by truncating the regular
dual above degree one and taking cohomology
first there and then in the resolution direction.
Equivalently one may use the ordinary exact rows
directly. Finally M has infinite projective
dimension by its nonzero differential homology
on W. This proves 3 and hence 2. There is a line
at every vertex of W, so the asserted cube applies.

## 4. The single exception to commutation

For the version with [maps of cubes](../../auslander-reiten-counterexample/notes/2026-12-25-164307-maps-of-cubes-with-one-commutator-in-a-prescribed-submodule.md#1-the-construction)
one can attach the source using any tree obtained
by removing one edge of W. Define the R-module P₀
by one generator at each vertex of W and just the
tree relations of Z_u on these generators. No
differential relation is imposed on the generators.
They give a surjection P₀→M.

We claim that pd P₀≤1. The resolution to check has
one projective R e_j for every retained edge i→j
mapping to the vertex projectives by the relation
column. Use the two summands of R f as a right
D-module, namely Af and Ae⊗_C σ(Cf). The latter is
a right twist of Af by the inverse of the scaling
used for the left modules. This follows by moving the automorphism
of C across the tensor and using eAf=Cf. Thus at
every vertex the calculation is again on a forest,
possibly with changed nonzero ratios. This proves
injectivity. Testing into M gives exactly the tree
equations, so [P₀,M]=k generated by the surjection.

Its kernel is generated by the missing edge relation
and the differentials on the chosen generators.
Indeed (1) propagates the latter to all vertices
of H reached by the generators, and (6) has no other
relations. Thus the differences around the source
squares must obey these same conditions, with indices
6,8 as before.

### An example

Let P consist of nonempty subsets of {1,2,3}, ordered
by inclusion. Take H to consist of the proper ones.
It is an alternating cycle of length six. Put q=2
in characteristic zero on one comparison, 1 on
the others, and choose the direction of travel to
encounter that comparison upwards. Use these same
six labels for the module with differential zero.
It has a line at each of the six vertices and zero
at the maximum. The six columns at the maximum are
independent because 2−1=1.

If instead H=P, every possible choice of λ has
trivial transport around every closed walk. Indeed
λ is obtained from the vertex labels for comparison
to the maximum. Thus (1) on **all seven** vertices
cannot give a generalized counterexample. The same
statements hold with any infinite-order unit over
any field admitting one.

## 5. Every generalized failure on one crown

Suppose H itself is an alternating cycle and q, the
transport around it, has infinite order. Given an
arbitrary R-module U take the diagram Z on H of the
homology spaces ker d_i / im d_i. Arrows act on
these quotients by (1). Then

    U violates generalized ARC
       ⇔ Z≠0 and every arrow of Z is an isomorphism.                      (7)

Thus all the failures are recognized by the local
systems on this cycle, over the original field
and with no restriction on the rest of P.

First, applying e to a projective resolution of U gives
short exact sequences of diagrams with differentials.
The middle terms have zero homology since they are
vertexwise free at H. The connecting isomorphisms give
the homology of eΩ_R^j U as σʲZ. Indeed view a twisted
differential on Y as the complex with successive terms
σY,Y,σ⁻¹Y and their translates. This also checks the
direction of the twist. Take G,V as in §2. For all i>0,

    Extⁱ_R(G,G) ≃ Extⁱ_B(V,V)
               ≃ Hom_C(σⁱZ,Z) ⊕ Ext¹_C(σ^{i−1}Z,Z).

The first equality follows from (3) on the tail. For
the second, the [hereditary calculation](2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#3-every-high-syzygy-in-the-hereditary-case)
identifies Ω_B V stably with Ω_B of the homology
of V given zero differential, and computes all positive
self-extensions there. Here V has zero positive regular
Ext since it is a sufficiently high syzygy over B.
Thus shifting once preserves its positive self-Ext,
and the common twist σᵐ on its homology cancels.
The eventual vanishing test for U is the same as for
G by dimension shifting with the finite regular bound.
Infinite projective dimension is exactly Z≠0.

Suppose both Hom and Ext¹ from σʳZ to Z vanish at
a common r. The usual matrix for quiver maps must be
square and onto. For v_i=dim Z_i, squareness says

    0 = Σ_i v_i² − Σ_{i→j} v_i v_j = ½ Σ_{i→j} (v_i−v_j)²

as integers. Thus all dimensions agree. If an arrow
map A is singular, every entry in its component of
the matrix image has the form A f−c g A with c≠0.
It induces the zero map ker A→coker A. Since both
spaces are nonzero this contradicts surjectivity.
This proves necessity in (7).

Conversely, choose bases along a spanning tree for
a nonzero Z with all arrows invertible. Then Z is
specified by one invertible return matrix T, acting
on a space of the common dimension. For σʳZ this
matrix becomes qʳT. Hom from σʳZ to Z is the space
of solutions of T f=f(qʳT). It is zero precisely
when the spectra over an algebraic closure are
disjoint. Indeed for disjoint spectra the relatively
prime minimal polynomials force zero. For a common
eigenvalue compose a left eigenvector of qʳT with
a right eigenvector of T, then use invariance of
matrix rank under field extension. Squareness gives
the same vanishing test for Ext¹. The finitely many ratios
of nonzero eigenvalues allow only finitely many
times r since q has infinite order. This proves (7).

All internal proof references above have status
proved/agent.
