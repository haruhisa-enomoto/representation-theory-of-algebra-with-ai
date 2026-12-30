# Conditional deformation replacement for simple cuts

Date: 2026-10-04T19:23:17+09:00
Agent: Codex (GPT-6), constructing agent `/root/brick_nogap_structure`; lead integration.
Status: proved/agent for the statements proved below; not independently
audited or owner-checked. Universal coordinate descent remains open.
No new computation is used. The arguments are preserved at their constructing-agent evidence level.

The target is weaker than accessibility: for a brick dimension vector d
with total dimension greater than one, seek a brick of vector d-e_i for
some i. A sufficient route is to find a simple cut that is a degeneration
of another brick. This degeneration condition is itself stronger than
mere existence of a brick with the same vector.

Throughout k is algebraically closed and A is finite-dimensional. Finite
representation type is only needed where explicitly indicated.

## Exact criterion when End(N)=k x k

Let N=X direct-sum Y, where X,Y are nonisomorphic bricks and
Hom(X,Y)=Hom(Y,X)=0. The following are equivalent:

1. N lies in the closure of a brick orbit.
2. N lies in the closure of the brick locus of its dimension vector.
3. Ext^1(X,Y) or Ext^1(Y,X) is nonzero.

This applies exactly when End(N)=k x k: its primitive idempotents split N
into two Hom-orthogonal bricks.

For (3) implies (1), choose a nonsplit extension 0 -> Y -> E -> X -> 0.
Every endomorphism of E preserves Y, since its composite Y -> E -> X
vanishes. It induces scalars beta on Y and alpha on X. Compatibility with
the nonzero extension class forces alpha=beta. The kernel of the map from
End(E) to End(Y) x End(X) is Hom(X,Y)=0. Thus E is a brick.

In a vector-space splitting of E, multiply every off-diagonal extension
block by z. These matrices give A-modules E_z: products of two such
off-diagonal blocks are zero, and the remaining representation equations
are linear in them. For z nonzero, scaling one summand identifies E_z
with E; at zero one gets N. Thus N is a degeneration of E.

For necessity, suppose both cross-Ext groups vanish. Every formal
deformation over k[[z]] specializing to X direct-sum Y can be block-
diagonalized. Suppose all off-diagonal coefficients below order z^n have
already been removed. At order n each off-diagonal coefficient is a
1-cocycle for (X,Y) or (Y,X), computed with the original actions: all
lower off-diagonal terms vanish. Both cocycles are coboundaries.
Conjugation by 1+z^n F_n with off-diagonal F_n removes them and preserves
lower orders. The infinite product converges z-adically, producing a
direct sum of two free modules of the original positive ranks. Its
generic fiber cannot be a brick.

If N belonged to the closure of the brick locus, a curve through N
meeting that locus, followed by normalization and completion, would give
such a formal deformation with brick generic fiber. This contradiction
proves (2) implies (3); (1) implies (2) is immediate.

Hence a simple cut with End=k x k and a nonzero cross-extension supplies
coordinate descent even though the actual cut is decomposable.

## A larger directly integrable case

Let N be a direct sum of pairwise Hom-orthogonal bricks B_1,...,B_r.
Suppose the summands admit a partition I,J such that a connected bipartite
graph on all r vertices has edges among Ext^1(B_i,B_j) with i in I,
j in J. Set X=sum_{i in I} B_i and Y=sum_{j in J} B_j. Choose an extension
class in Ext^1(X,Y) nonzero on a spanning tree.

As above, endomorphisms of its middle term preserve Y and are determined
by the scalar on each summand. The nonzero extension components force
equality of scalars along each tree edge. Connectedness forces one
scalar, so the middle term is a brick. Scaling the extension gives a
degeneration to N.

Here the bipartition means one two-step extension, with every selected
Ext direction running from a quotient summand to a submodule summand.
A general connected directed Ext graph is insufficient. No Ext^2
vanishing is required for this two-step construction.

## A first-order test with an integration hypothesis

For R=End_A(N) and xi in Ext^1_A(N,N), define

    C_R(xi)={f in R : f_* xi = f^* xi},

where pushout acts on the submodule and pullback on the quotient.

If xi integrates to a formal deformation and C_R(xi)=k id_N, then the
generic fiber of that deformation is a brick. In particular the dimension
vector of N admits a brick. In representation-finite type, N belongs to
the closure of a single brick orbit.

To prove this, represent xi by a normalized derivation delta and let

    rho_z=rho_0+z delta+z^2 delta_2+...

be an integrating representation over k[[z]]. If F_z=f+z f_1+... is an
endomorphism, its constant term f lies in R. The coefficient of z in
F_z rho_z=rho_z F_z says f delta-delta f is inner. Thus f lies in C_R(xi)
and is scalar. Subtract it and divide by z; the result remains an
endomorphism. Iteration and completeness give End(N_z)=k[[z]]. Clearing
denominators then gives generic endomorphism ring k((z)).

The brick condition is the nonvanishing of a minor of the finite linear
system defining End. A brick point over k((z)) implies nonemptiness of
the brick locus over the algebraically closed field k, and the formal
specialization puts N in its closure. In finite type this locus is a
finite union of brick orbits; one of their closures contains N.

A sufficient integration hypothesis is Ext^2_A(N,N)=0. Here is the
obstruction calculation. Use the normalized bar complex, computing
Ext^*_A(N,N) as Hochschild cohomology with coefficients End_k(N).
After constructing through order n-1, the remaining term is

    O_n(a,b)=sum_{p+q=n; p,q>=1} delta_p(a) delta_q(b).

The coefficient of order n in associativity says O_n is a 2-cocycle.
Vanishing of Ext^2 supplies a normalized 1-cochain delta_n whose
differential is -O_n. It solves the next representation equation.
Induction gives the formal representation. Its primitive-idempotent
images remain free summands of their original ranks, so choosing bases
for them fixes the dimension vector. One may equivalently use the
relative bar complex over the semisimple vertex algebra.

Consequences:

* If R=k[epsilon]/(epsilon^2), Ext^2(N,N)=0 and some xi satisfies
  epsilon_*xi != epsilon^*xi, then N deforms to a brick.
* If R=k^r, Ext^2(N,N)=0 and the underlying cross-Ext graph of its brick
  summands is connected, choose xi nonzero on a spanning tree. Its
  commutator stabilizer is scalar, so N deforms to a brick. The edge
  directions need not form a bipartition, since Ext^2 vanishing handles
  integration.

These conditions are not asserted for every simple cut.

## Finite type does not eliminate the integration obstruction

Let A be the oriented three-cycle 1->2->3->1 modulo all paths of length
two. It is representation-finite over every field. At each vertex split
the outgoing kernel as the incoming image plus a complement, and choose
a complement to the kernel. The last complement maps isomorphically to
the next incoming image. This decomposes every module as a sum of the
three simples and the three one-arrow projectives.

For N=S_1 direct-sum S_2 direct-sum S_3, End(N)=k^3. The self-extension
class with nonzero components on all three Ext arrows has scalar
commutator stabilizer: its three vertex scalars must agree.

Nonetheless vector (1,1,1) admits no brick. Its arrow scalars satisfy
ab=bc=ca=0, so at most one arrow is nonzero, and every such representation
is decomposable. Taking all three arrows equal to z gives the indicated
first-order deformation, but its length-two products have nonzero z^2
coefficients that no higher corrections can remove.

Thus finite type and scalar first-order stabilizers do not imply
integrability. This is not a coordinate-descent counterexample: this
algebra has no larger brick from which vector (1,1,1) could be obtained.

## Application and selection boundary in the M7 example

Use the ten-dimensional algebra and M7 from the [inaccessible-brick construction](2026-10-04-183811-faithful-finite-type-brick-without-simple-cuts.md),
with vertex order (0,c,e,b), arrows u:c->0,v:0->e,w:c->b and x at0,
and relations x^2=xv=0. The quotient Q=M7/S0 has

    x=0, u=I2, v=(1,1)^T, w=(0,1)^T.

It splits into Hom-orthogonal bricks

    dimvec X=(1,1,1,0), dimvec Y=(1,1,0,1).

At the two two-dimensional spaces, X is k(1,0) and Y is k(1,-1).
The arrows v,w show that both cross-Hom spaces vanish. The deformation

    x_z=z[[1,-1],[1,-1]]

sends X to Y and kills Y. For z nonzero it is a nonsplit extension of X
by Y. Thus the exact k x k criterion explains the brick replacement
already constructed.

By contrast, no module of dimension vector (3,1,1,1), the vector of a
top-simple cut of M7, is a brick. This does not require the census.
Let X be its loop operator on V=k^3.

If X=0, the maps E:V/im(u)->ker(v) give endomorphisms supported at vertex0.
Both spaces have dimension at least two, so a nonzero such E exists.

If rank X=1, put I=im X, so I is contained in ker X and ker v. Choose
nonzero h in I and a nonzero functional phi annihilating span(im u,I),
which has dimension at most two. Then E(z)=phi(z)h is nonzero, satisfies
E^2=0, commutes with X, kills im u, and is killed by v. Set all its other
vertex components to zero. It is a nonscalar module endomorphism.
Since X^2=0 on a three-dimensional space, these exhaust the cases.

Consequently some simple-cut vectors cannot be repaired at all, even
though another coordinate works. The cut must be selected.

## Remaining gap and source boundary

No argument was found forcing a cut that meets the exact two-summand
criterion or the integrable-stabilizer test. The missing step is selection
of a coordinate and a component containing a brick. Finite orbit count,
first-order scalar stabilizers, and connected Ext graphs do not supply it.

For orientation, Zwara's finite-type theorem identifies the Hom order
with the degeneration order. It can test proposed replacements from a
complete Hom matrix, but does not produce a brick of the required vector.
Primary source: G. Zwara, "Degenerations for modules over representation-
finite algebras", Proc. AMS127 (1999),1313-1322, Theorem1 and its corollary,
p.1314. Local derivative:
references/derived/text/zwara-degenerations-representation-finite.txt, page2.


## Canonical implications

The two-summand criterion supplies a reusable sufficient construction for
coordinate descent and an exact test for whether a Hom-orthogonal sum of two
bricks can be a degeneration of a brick. The first-order criterion requires
integration, even in finite type. In the existing inaccessible-brick example,
one cut vector has no brick at all, so choosing the coordinate is essential.
These results do not prove universal coordinate descent or dimension no-gap.
