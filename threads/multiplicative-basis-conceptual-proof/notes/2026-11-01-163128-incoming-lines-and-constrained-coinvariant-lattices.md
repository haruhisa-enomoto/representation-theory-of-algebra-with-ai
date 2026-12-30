# Incoming lines and constrained coinvariant lattices

Date: 2026-11-01T16:31:28+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent arguments, not independently
audited or owner-checked. No computational or novelty claim.

## 1. The extension and its purpose

The [coinvariant-lattice theorem](2026-11-01-161601-coinvariant-lattices-and-unobserved-directions.md)
recognizes local systems with invariant rank-one outputs without requiring
the output forms to span the dual fiber. Here incoming vectors are allowed
as well. Their line orbits impose a splitting condition, while the kernel
invisible to the outputs need not split. A constrained endomorphism algebra
combines these two requirements without introducing a search for a basis.
Disconnected input supports are allowed: their relative scalar constraints
are retained separately as character equations.

This advances recognition of projective composition diagrams. It remains
a proper class of algebras, not a full categorical characterization.

Let k be algebraically closed of characteristic two. Let Q be a nonempty
connected finite poset. Adjoin pairwise incomparable lower vertices u_j,
j=1,...,s, with u_j below exactly the elements of a nonempty upper ideal
U_j of Q, which need not be connected.
Also adjoin r≥1 incomparable upper vertices z_i, each above all of Q.
Transitivity puts every u_j below every z_i. There are no other comparisons.
Call the resulting poset P.

Let M be a diagram on P, a rank-n local system on Q with n>0, and with
one-dimensional fibers at the u_j and z_i. The added maps may be zero.
The algebra under consideration is the one-point extension

    A(P,M) = [ k  M ]
             [ 0  I(P,k) ].

The case s=0 is the earlier theorem. The incoming vectors need not be
invariant under the monodromy of Q. The entire diagram M, including its
forced lower-to-upper maps, is assumed to satisfy composition.

## 2. Intrinsic input and preliminary tests

Choose a transport tree and identify a base fiber with V. Let G≤GL(V)
be the actual monodromy image. Each common-upper map gives an invariant
functional f_i∈V*. The maps out of u_j form a parallel section on each
connected component C of U_j. Such a section is zero everywhere or
nowhere zero on C. Transport one value to V and denote it v_jC.
All values for a fixed j use the same initial basis of M_uj.

The G-orbit of each nonzero line kv_jC is independent of the point and
transport path. Changing the basis of M_uj rescales all v_jC by the same
scalar. Let I be the union of the nonzero line orbits and W=Σ_{l∈I}l.
The relative scalars between components will not be discarded.

There is no scalar character twist left in this problem. Indeed, an
incidence rescaling s_xy satisfying s_xy s_yz=s_xz is a coboundary.
Set a_x=s_x,z1 for x∈Q∪{u_j}. On comparable elements of this subposet,
s_xy=a_x/a_y. For any other z_i, the ratio s_x,zi/a_x is constant on
its connected comparability graph; choose a_zi so that this constant is
1/a_zi. Rescaling the M-corner bases absorbs the entire cocycle.

Consequently a normed basis is equivalent to a G-permuted basis of V
containing a vector on every incoming line, for which one source scalar
per u_j makes all its sections pointed and each nonzero output f_i takes
values in {0,c_i} for some c_i≠0. This is a starting reduction; the tests
below eliminate the basis choice.

Perform the following finite tests in order.

1. G is finite, with |G|≤n!. Enumerating closure under the finitely many
   monodromy generators and their inverses either stabilizes or exceeds n!.
   The bound is necessary because an actual permutation action on n vectors
   is faithful as a representation of its image G.
2. The distinct lines in I are independent.
3. For each l∈I its setwise stabilizer G_l acts trivially on l.
4. With U=V/W, the canonical extension class

       ξ=[0→W→V→U→0] ∈ Ext¹_kG(U,W)

   vanishes, and U is an actual permutation kG-module.

The last permutation test is the finite integer feasibility condition

    m(U)=Σ_{H≤G} a_H m(k[G/H]),       a_H∈Z_{≥0},       (2.1)

where H runs through conjugacy classes of subgroups and m records
Krull–Schmidt multiplicities. Dimensions bound the coefficients. Splitting
is equivalently a linear system for a G-equivariant section. None of these
tests uses semisimplicity or assumes that |G| is odd.

### Lemma 2.1

Tests 1–4 hold exactly when V has a G-permuted basis containing all the
incoming lines as basis lines.

**Proof.** Such a basis makes I a G-stable subset of its lines. The
corresponding vectors are permuted, so a line stabilizer acts trivially.
Their span has the stable complement spanned by the remaining vectors.
The remaining module is a permutation module, giving necessity.

Conversely, choose a nonzero vector w_l on one line in each G-orbit.
Define w_gl=g w_l. This is well-defined by test 3, and the resulting
vectors form a permutation basis of W by test 2. Split the extension in
test 4 and add a permutation basis of its complement. Equation (2.1)
recognizes that complement by orbit decomposition and Krull–Schmidt. □

In particular V itself is a permutation module after these tests pass.
If I is empty, W=0 and the tests reduce to the earlier permutation test.

Choose once and for all the G-permuted vectors w_l constructed in the
proof, one on each incoming line. Write O for the set of G-orbits in I.
For every nonzero section there is a uniquely determined scalar γ_jC with

    v_jC=γ_jC w_l(j,C).

Changing its transport path replaces w_l by its G-translate without
changing γ_jC. A permutation basis containing the incoming lines has
vectors β_o w_l on them, where β_o∈k× is constant on each orbit o∈O.
One basis h_j at source u_j makes its nonzero components pointed precisely
when

    β_o(j,C) h_j^−1 = γ_jC.                           (2.2)

For a zero component there is no equation. For a source with no nonzero
components h_j is arbitrary. These are the additional constraints that
the line data alone omits.

## 3. The constrained coinvariant algebra

Assume tests 1–4 pass. Define

    E_I={a∈End_kG(V):a(l)⊆l for every l∈I},
    T=V_G,
    R_I=im(E_I→End_k(T)),
    L_I=Lat(R_I).

These are defined by the original line configuration and monodromy, not
by a permutation basis. In particular E_I is obtained by linear equations.

### Lemma 3.1

The lattice L_I is finite and distributive, R_I=Alg(L_I), and the map

    Aut_kG(V; each line in I) → Aut(T,L_I)

is surjective. The group on the right acts transitively on the unordered
common coordinate bases of L_I.

**Proof.** For the proof, take a permutation basis from Lemma 2.1.
Projecting onto any one of its orbit modules preserves every incoming
line. Its induced map on T is the corresponding coordinate projection
on the basis of orbit classes. Thus R_I contains the full diagonal algebra.
Multiplying by these projections on both sides shows that R_I is spanned
by matrix units. Their positions form a reflexive transitive relation.
As in the earlier Lemma 3.1, its invariant subspaces are precisely the
coordinate downsets, a finite distributive lattice, and R_I=Alg(L_I).
Matching join-irreducible membership grades proves the stated transitivity.

It remains to lift units while respecting the prescribed lines. Let
r∈R_I× and choose a∈E_I inducing r. Its Fitting decomposition is
V=V_nil⊕V_inv. Since r is invertible, (V_nil)_G=0. On any l∈I,
a acts as a scalar λ_l. This scalar is constant along the G-orbit of l.
The image of l in T is nonzero: W is a split permutation submodule,
so W_G injects into V_G, and its individual orbit classes are nonzero.
Thus λ_l cannot vanish, since r is invertible. Every incoming line
therefore lies in V_inv. Replace a on V_nil by the identity and keep
it on V_inv. The resulting G-automorphism preserves each incoming line
and still induces r. □

For each o∈O let t_o∈T be the common image of the vectors w_l, l∈o.
It is nonzero and kt_o belongs to L_I. Different orbits give independent
such lines. Unlike the output-only case, R_I need not be End(T) even
when G is trivial or of odd order. We do not impose (2.2) on E_I;
those scalar constraints will be enforced separately.

## 4. Recognition by the output forms

The f_i descend to T*. Omit zero forms, let N be their indexed linear
matroid, and put S=span_k{f_i}. Require N to be binary. Equivalently,
its circuit-homology dimension over F₂ equals its rank, as in Claim 106.
Choose a binary normalization d_i f_i, and write its F₂-span as

    Ω=⊕_a Ω_a,

with summands indexed by the connected components of N. All binary
normalizations are Ω_α=⊕_a α_a Ω_a, α_a∈k×. Require

    S∩L^⊥ = k(Ω_α∩L^⊥) for every L∈L_I              (4.1)

for a single choice of α. If all f_i are zero, this condition is empty.

This is a finite scalar test. Choose an F₂-basis ω_j of Ω respecting
its components, and let a(j) record the component. Write p_L,J for the
Plücker coordinates of S∩L^⊥ in that basis, and choose J_0 with
p_L,J0≠0. For every nonzero coordinate impose

    ∏_a α_a^{w_a(J)−w_a(J_0)}=p_L,J/p_L,J0,
    w_a(J)=|{j∈J:a(j)=a}|.                            (4.2)

The equations for a zero or full subspace impose no restriction. The
earlier theorem's §5 proves that (4.2) is equivalent to (4.1), including
the Plücker-coordinate test for definition over F₂.

We must also respect the prescribed incoming vectors β_o t_o. For each
i,o with f_i(t_o)≠0, impose

    α_a(i) β_o = (d_i f_i(t_o))^−1.                   (4.3)

There is no equation when this evaluation vanishes. These equations say
that all normalized output forms take values in F₂ on β_o t_o.

Combine (2.2), (4.2) and (4.3) into one monomial system in the nonzero
variables α_a, β_o and h_j. It is solvable exactly when its constants
multiply to one on every integer relation among its exponent vectors.
Checking generators of the integer relation lattice suffices; extension
of characters to the divisible group k× proves the converse. This is
a finite scalar test, with no unknown k-basis.

### Lemma 4.1

Assume (4.1) and (4.3). There is a common coordinate basis of L_I
containing the actual vectors β_o t_o, with every element of Ω_α taking
F₂-values on that basis.

**Proof.** Apply Lemma 4.1 of the earlier note to E=T*, its lattice
{L^⊥:L∈L_I}, S and Ω_α. Dualizing the resulting coordinate basis
gives a basis of T on which Ω_α has F₂-values. Since each kt_o is
a one-dimensional member of L_I, this basis has a vector c_o β_o t_o
on that line. If Ω_α is nonzero on t_o, (4.3) supplies a normalized
output form taking value one on β_o t_o. Its value on c_o β_o t_o
is nonzero and in F₂, so c_o=1. If Ω_α vanishes on t_o, rescale that
basis vector to β_o t_o without changing any of its evaluations. These
adjustments preserve the coordinate property of every lattice member. □

### Theorem 4.2

Under the hypotheses of §1, A(P,M) has a normed multiplicative basis
if and only if tests 1–4, binary representability of N, and the combined
monomial system (2.2), (4.2), (4.3) hold.
There is no spanning hypothesis on the output forms and no input bound
on the rank or monodromy beyond the stated tests.

**Necessity.** A normed basis gives the basis described in §2 and hence
tests 1–4. Its incoming basis vectors have the form β_o w_l and its
source bases h_j, giving (2.2). On its orbit-class basis of T all scaled
output forms take values in F₂. Its coordinate projections lie in R_I,
so every L∈L_I is coordinate. The forms span an F₂-form of S, and S∩L^⊥ is defined
over that form for every L. Binary uniqueness gives a component rescaling
Ω_α, and the Plücker calculation yields (4.2). Evaluating these forms
on its incoming orbit-class vectors gives (4.3).

**Sufficiency.** Solve the combined monomial system and apply Lemma 4.1.
It gives a common coordinate basis of T containing the actual vectors
β_o t_o, on which all α_a(i)d_i f_i have 0–1 values.

Start with the permutation basis supplied by Lemma 2.1. Its orbit
classes give another coordinate basis for L_I. Lemma 3.1 carries those
classes to the desired basis by an automorphism of T and lifts that
automorphism to V while preserving every incoming line. The incoming
orbit classes t_o necessarily match β_o t_o, since kt_o is itself a
one-dimensional lattice member. Any lifted automorphism acts by the same
scalar on every line of an orbit, so it sends w_l exactly to β_o w_l.
The transported permutation basis has these prescribed incoming vectors
and the desired values under the normalized outputs.

Transport it across Q and take h_j as the basis at u_j. Equation (2.2)
makes every nonzero component section a basis vector at one point, hence
throughout that component by connectedness and parallel transport. Zero
sections remain zero. For each nonzero output choose the basis
(α_a(i)d_i)^−1 at z_i; a zero output allows any basis. All lower-to-upper
maps are composites through Q and are consequently pointed as well.

The standard incidence basis, these bases of M, and the new identity
give a multiplicative basis. It respects every radical power: in each
M-corner a radical power is a sum of images of composite transports,
and all these images are coordinate. The incidence corners already
have radical-adapted bases. This proves normedness. □

All transport trees, input representatives, binary normalizations and
Plücker pivots are temporary choices. The equivalence proves that the
tests are independent of them. The additional structure used is the
given projective composition diagram, not an auxiliary tensor product.

## 5. Separate obstructions and their witnesses

### 5.1 Incoming splitting is necessary

Take the four-element crown Q with x_1,x_2<y_1,y_2. On V=k² with
basis a,b take three identity transports and the transposition on
x_2→y_2. Add one lower u below all Q, with vector a+b everywhere,
and one common upper z with f(a)=f(b)=1. The lower-to-upper map is zero.

There is one incoming line W=k(a+b); its stabilizer acts trivially.
V and V/W are permutation modules. But the extension of V/W by W
does not split: the fixed space of the transposition in characteristic
two is exactly W, so no invariant complementary line exists. The algebra
is not normed by Theorem 4.2. Without the lower vertex it is the normed
example of the earlier note. The poset has six vertices and thirteen
strict comparisons, so dim I(P,k)=19, dim M=10 and dim A=30.

This is distinct from the output's invisible-kernel sequence. The latter
need not split, as the earlier 23-dimensional normed example shows.

### 5.2 A split incoming submodule can have a nonpermutation complement

Use the same poset, now with V=k³ and monodromy a three-cycle on a,b,c.
The lower vector is w=a+b+c and the upper form has value one on each
of a,b,c. Thus f(w)=1 in characteristic two. W=kw is a split trivial
submodule, using the projection v↦f(v)w. The quotient has dimension two
and a nontrivial C_3 action. It is not a permutation module: every action
of C_3 on two points is trivial. Hence the algebra is not normed even
though V is permutation and the incoming submodule splits. Here dim M=14
and dim A=34.

### 5.3 Incoming and outgoing constraints can conflict

Let Q consist of one vertex with V=k² and basis e_1,e_2. Add lower
vertices u_1,u_2 mapping to e_1,e_2, and upper vertices z_1,z_2 with
forms f_1=(1,1), f_2=(1,t). Define the lower-to-upper maps by composition.
Each configuration separately admits suitable bases: the incoming vectors
are independent, and the two output forms are either independent or
parallel. Together they admit a normed basis exactly when t∈{0,1}.

Indeed the incoming lines force the central basis, up to order, to be
q_1 e_1,q_2 e_2. The first output forces q_1=q_2. If t≠0, the second
forces q_1=tq_2, hence t=1. For t=0 or 1 the displayed bases work.
Here R_I is the diagonal algebra on T=V and L_I is the Boolean lattice
of its two axes. Thus (4.2) detects a restriction even for trivial G.
There are five poset vertices and eight strict comparisons, giving
dim I(P,k)=13, dim M=6 and dim A=20.

### 5.4 Disconnected input supports require the separate scalar equations

Omitting (2.2) would make the criterion false. Let
Q={x<y_1,x<y_2}, with V=k² and identity transports. Add two lower
vertices u_1,u_2, each below y_1,y_2 but incomparable with x, and a
common upper z. All maps from Q to z are zero. For t∈k× prescribe

    u_1→y_1: e_1,       u_1→y_2: e_2,
    u_2→y_1: e_1,       u_2→y_2: t e_2.

All composites to z are zero, so this is a diagram. The monodromy,
incoming lines and output forms are independent of t: G is trivial,
I consists of the two axes, W=V and all f_i vanish. Thus the tests
apart from (2.2) would accept every t. In fact the algebra is normed
exactly when t=1.

To prove this, absorb the incidence cocycle using z as in §2. The
identity transports require a common central basis q_1e_1,q_2e_2.
One source basis at u_1 works at both targets only when q_1=q_2.
One at u_2 works only when q_2=tq_1. Hence t=1; at that value the
displayed bases suffice. The poset has six vertices and eleven strict
comparisons, so dim I(P,k)=17, dim M=9 and dim A=27.

In (2.2), the first source forces β_1=β_2=h_1 and the second
forces β_1=h_2, β_2=t h_2. Thus the integer-character equations
detect exactly the missing condition t=1.

At t=1, the G-endomorphisms of V compatible with one common scalar
on the two values of each source are precisely the scalar matrices.
Their invariant-subspace lattice is all subspaces of k², which is infinite
and nondistributive. Thus incorporating those relative scalars directly
into an endomorphism algebra destroys the finite distributive-lattice
mechanism even on a normed example. The theorem avoids this by retaining
the line-preserving algebra R_I and enforcing (2.2) separately.

All four examples are proved symbolically, not inferred from finite-field
experiments. Their dimensions follow from the listed fibers and comparisons.

## 6. Precedents and remaining scope

The line-stabilizer argument is standard induction theory. Peter Webb,
*A Course in Finite Group Representation Theory*, author version dated
23 February 2016, Proposition 4.3.2 and Example 4.3.4, printed pp. 55–56,
identify an orbit of independent subspaces with induction from its
stabilizer and transitive permutation modules with induction of the trivial
module. The statements were checked in the
[author PDF](https://www-users.cse.umn.edu/~webb/RepBook/RepBookLatex.pdf),
PDF pages 62–63, and are stated over general coefficient rings. Their use
here does not import characteristic-zero character arguments into char 2.
The local catalog lookup found no copy; no source artifact was downloaded.

The earlier coinvariant note §9 credits the structural-matrix results
of Akkurt–Barker–Wild, and supplies its injective-envelope descent argument.
The binary normalization and scalar-character results are as credited
in Claims 106–107. The constrained lifting proof above extends the earlier
Fitting argument, rather than claiming a new general reconstruction theorem.
No exact published version of this combined recognition statement was
established, and no novelty claim is made.

The output-only odd-order and cyclic simplifications remain valid when
I is empty. They are not asserted for R_I with incoming constraints.
Disconnected input supports require the scalar information in (2.2),
as §5.4 proves. Arbitrarily placed noninvariant outputs, interactions among
several local systems and intermediate-rank maps remain outside Theorem 4.2.
These are obstructions to the present mechanism, not changes to the full
program's completion condition.

## Canonical implications

- Strengthen Claim 108 to include incoming parallel sections on arbitrary
  nonempty upper ideals, with separate scalar equations on their components.
  Retain the output-only specializations in their original scope.
- Record incoming splitting, actual permutation type of the quotient and
  the constrained coinvariant lattice as distinct parts of the criterion.
- Preserve the disconnected-support family as evidence that incoming line
  data alone loses a necessary relative scalar. The combined character
  test handles it without imposing source compatibility on the algebra
  whose invariant-subspace lattice supplies the extension argument.
- Keep Claim 107 for its broader placements under the spanning hypothesis.
  The full categorical-characterization goal remains active and unresolved.
