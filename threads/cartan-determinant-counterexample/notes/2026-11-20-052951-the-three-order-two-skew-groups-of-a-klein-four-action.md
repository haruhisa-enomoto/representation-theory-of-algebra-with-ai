# A Klein-four determinant and its three order-two skew groups

Date: 2026-11-20T05:29:51+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

This concerns a strict action on an ordinary split finite-dimensional algebra. The construction at the end has infinite global dimension.

Let G=⟨h,s⟩ be the Klein four group. Let A be split basic, with G permuting a complete system of primitive idempotents indexed by X. Use C(x,y)=dim e_x A e_y. For each real character χ let dχ be the determinant of C on the χ-space of Q^X. The trivial character gives the usual normalized orbit determinant. A negative G-fixed determinant together with positive unit determinants for the full matrix and all three involution-fixed matrices is equivalent to dχ=−1 for all four χ. Indeed the determinant fixed by each involution is the product of the trivial factor and its one other trivial-on-that-involution factor.

## A tame reduction

Suppose char k differs from two and A has finite global dimension. On the h-fixed vertices form the integer matrix

    T_h(x,y)=dim(e_x A e_y)^(h=+1) − dim(e_x A e_y)^(h=−1).

It commutes with s. Write u_+,u_- for its determinants on the positive and negative s-spaces. Empty determinants equal one. If all four dχ=−1, the following alternatives hold.

* If u_+u_-=−1, a split algebra of finite global dimension has ordinary Cartan determinant −1.
* If u_+=u_-=+1, a split algebra of finite global dimension and ordinary determinant +1 admits an involution with fixed determinant −1.
* In the other case u_+=u_-=−1. The order-two skew group itself again has four negative multiplicity determinants under its two commuting involutions.

Here is the calculation. Form D=A⋊⟨h⟩. It has finite global dimension. Indeed each D-module is a direct summand of the induction of its restriction, by averaging, and induction takes A-projectives to D-projectives. The nilpotent ideal (rad A)D has split semisimple quotient. Each free pair {x,hx} contributes a 2×2 matrix algebra and each fixed x contributes k×k. The complementary involution s acts strictly on D and commutes with the dual involution ε fixing A and negating h.

Choose one vertex of the basic Cartan matrix for every free pair and two, (x,+),(x,−), for each fixed x. On both the projective and simple Grothendieck groups, restriction sends a free-pair basis element to the sum of the two old basis elements and both fixed signed basis elements to the old vertex x. For projectives use De_x on a free pair, and De_x(1±h)/2 on a fixed vertex. For simples the same formula follows in the residue algebra. These restriction matrices are identical and intertwine Cartan maps. Restriction is therefore an s-equivariant rational isomorphism from the ε-positive sector onto (Q^X)^h with its original Cartan map. On the ε-negative sector take the differences of the two signed vertices. At fixed x,y the dimension of the corner between signs σ and τ equals the dimension of the στ eigenspace of e_xAe_y. The contributions at free pairs cancel. This identifies the ε-negative matrix with T_h and the induced s action with the permutation on X^h.

In particular u_+ and u_- are integer units. Their product times the determinant on (Q^X)^h is the ordinary unimodular Cartan determinant of D. The individual factors are integers, since their rational subspaces have invariant full integral lattices. Under the four-negative hypothesis the ordinary determinant of D is u_+u_-. Its s-fixed determinant is −u_+, and its sε-fixed determinant is −u_-. The anti-determinants are respectively −u_- and −u_+.

These involutions are strict on D even though some residue blocks are matrix algebras. For a strict involution on a basic Morita representative one may extend scalars by √−1. Choose one representative indecomposable projective per primitive class and an equivariant structure on their direct sum. A two-element orbit uses the chosen transport and its inverse. At a stable fixed-site signed primitive the idempotent is fixed. At a free h-pair whose representative is sent to its partner, transport between the two projectives uses the unit h. Its square in the equivariance condition is +1 for s and −1 for sε. Multiplying the latter transport by √−1 gives square +1. Endomorphisms of the resulting projective generator give the strict basic realization, with the same action on simple labels. This argument treats each required involution separately.

Consequently an example which escapes both an ordinary negative unit and a positive-determinant quadratic example must satisfy u_+=u_-=−1 for each of the three h. Every order-two subgroup must be the exact stabilizer of a vertex. Indeed the s-anti-space of X^h is zero unless some s-pair is fixed by h, and such a pair has stabilizer exactly ⟨h⟩. This conclusion also allows globally fixed and free vertex orbits. If X^h is a single s-pair {x,sx}, its matrix T_h has form [[a,b],[b,a]], so a+b=a−b=−1. In particular the integer trace on e_x A e_x is −1, and that on e_x A e_sx is zero. The radical of e_x A e_x has integer trace −2 and dim e_x A e_x≥3. A basis of this diagonal corner containing e_x and permuted without signs by h cannot have the required trace.

There is a free-subgroup reduction in characteristic two as well. If h acts freely on X, D has just one split simple per h-pair and has finite global dimension: its semisimple residue is the induction of one old simple from each pair, and each such induced simple has a finite resolution by induction of an old projective resolution. More explicitly the induced simple at x restricts to the two distinct h-conjugate old simples and is simple in D. Restriction identifies the Cartan matrix over Q with the original h-fixed sector just as above. The ordinary determinant of D is then +1, and s fixes a sector of determinant −1. No averaging or dual sign is needed.

## A quasi-hereditary exclusion in every characteristic

Suppose that the only moved G-orbits are three pairs, one for each order-two stabilizer. Any number of globally fixed vertices is allowed. Such a split quasi-hereditary A cannot have all four dχ=−1. Each nontrivial χ is supported on the single difference e_x−e_sx from its pair. Thus C(x,x)−C(x,sx)=−1 at each moved pair. No x in such a pair is a heredity vertex: one would have e_x A e_x=k and a nonzero radical return at sx arising by the injective product through x of maps in both directions. Those maps have equal positive dimension, while the sx-corner is scalar by equivariance. The first vertex of any split heredity chain must therefore be globally fixed. Removing a fixed vertex in a heredity chain subtracts the outer product of its incoming and outgoing dimensions. This is constant on each pair-by-pair block. All three differences stay −1 after its removal, and the G action descends. Repetition rules out a full chain. The same proof excludes any collection of distinct pair types and multiplicities for which no moved pair has C(x,x)−C(x,sx)=1, provided there are no free vertex orbits. Subtracting a fixed heredity pivot preserves each such difference.

## Induction and an explicit six-vertex carrier

Conversely, given an actual smooth quadratic example with both its involution factors −1, take the product of two copies of the algebra. Let h act as its old involution on both, and s exchange the copies. The χ-space of the product Cartan map identifies with the old χ|⟨h⟩-space and has the same determinant. If desired, make the example connected by adding a common scalar sink by the triangular extension [[B,B],[0,k]], where B is the product and the off-diagonal B is its regular left module. Every old vertex maps to the new vertex, the global dimension remains finite by the projective boundary module, and the added fixed diagonal unit preserves all four determinants.

The trace alternatives allow a strict finite-dimensional carrier at the minimal six vertices, even when all three skew tests are imposed. For each h choose the pair X_h=G/⟨h⟩. Put the Cartan block [[3,4],[4,3]] on each X_h, and put a constant F_ij/2 on every entry between different pairs i,j, where

    F = [[7, 4,22],
         [12,7,38],
         [2, 2, 7]].

The two-by-two leading block M has determinant one and the last column above 7 is M(2,2)^t. Therefore the last Schur complement is 7−(2,2)(2,2)^t=−1. The pair-sum matrix is F and the three other sectors are the individual scalars 3−4=−1. The resulting 202-dimensional radical-square-zero algebra is given by this many basis arrows off the diagonal and two radical arrows on each vertex. Define its signed arrow action by inducing the following stabilizer representations on each orbit of ordered endpoints. At (x,x) take two sign lines for the pair stabilizer. At (x,sx) take two trivial and two sign lines. The stabilizer at cross-type endpoints is trivial. Extending the action to span the permuted idempotents gives a strict action. For char k≠2 all three T_h are −I₂. The old algebra is singular, since a radical-square-zero loop gives an infinite branch in the simple syzygies.

One can also subdivide every radical arrow once to remove all arrows within vertex orbits. Use one distinct midpoint per physical basis arrow, let G permute those midpoints by the underlying arrow permutation, and place the old scalar sign on the first half of each arrow. Impose the old zero products as the corresponding four-arrow relations. The old full corner is unchanged. The right projective radical at every midpoint is the projective at its exit vertex via the second half-arrow. Subtract from each midpoint row the full row of its exit vertex. This is an equivariant unipotent row operation and leaves an identity block on the midpoints, with the original Cartan matrix on the old block. For each integer trace matrix the same row operations apply only at h-fixed midpoints. The second half-arrow has no sign, its exit is h-fixed and multiplication identifies the corner traces in the radical row with those at the exit. The row operations commute with s. All four ordinary determinants and all six additional h-trace determinants are consequently preserved. Restriction to the old corner sends every new projective to a projective there, and old simples extend by zero. Hence infinite global dimension persists. This realizes the strict sign pattern and all the trace signs even on a quiver with no arrows inside any vertex orbit.

The proof gives smooth-host reductions and a singular numerical carrier. Existence of the smooth four-negative host remains open.
