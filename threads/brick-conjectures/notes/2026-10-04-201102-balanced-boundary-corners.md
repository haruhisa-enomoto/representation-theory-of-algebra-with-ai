# Archived proof memo: balanced boundary corners

Date: 2026-10-04T20:11:02+09:00
Agent: /root/brick_nogap_structure; archived by Codex (/root)

Provenance: constructing-agent return. Status: proved/agent only for the explicitly completed statements; no independent audit or owner check. Open parts and bounded computations retain their stated scope.

---

# Radical-cube-zero bricks in the balanced cut case

Date: 2026-10-04. Constructing agent: `/root/brick_nogap_structure`.
Status: proved/agent for the structural and conditional statements below;
not independently audited or owner-checked. The general selection step is
open. Archived constructing-agent memo at the owner-requested pause; no new computations.

Let A be a basic finite-dimensional algebra over an algebraically closed
field k, J its radical, and M a faithful nonsimple right brick. Assume
J^3=0. Finite representation type is imposed only in sections 3-5.

Write T for the set of vertices occurring in top M, S for those occurring
in soc M, and I for the remaining vertices. Write t_i and s_i for the
corresponding multiplicities. The nonsimple brick hypothesis gives
T intersection S empty: a simple quotient followed by a simple embedding
would otherwise be a nonzero nonscalar endomorphism.

The balanced hypothesis investigated here is the explicit pair of equalities

    top(Omega M) is isomorphic to soc M,
    soc(Omega^- M) is isomorphic to top M.              (B)

Equivalently, all local Hom/Ext margins are zero. The hypothetical universal
bound a+b<=2 is not used or asserted; (B) is an additional assumption.

## 1. Faithfulness forces a triangular partition of the quiver

**Proposition.** Without assuming finite type or (B),

    e_i J^2 e_j = 0 unless i is in T and j is in S,
    e_i J e_j = 0 whenever i is not in T and j is not in S.       (1)

Consequently every arrow has one of the forms

    T->T, T->I, T->S, I->S, S->S.

There are no arrows inside I. The full corners A_T=e_T A e_T and
A_S=e_S A e_S have radical square zero. The set T is closed under
predecessors and S is closed under successors.

**Proof.** If i is not in T then M e_i is contained in MJ. If j is not in
S then (MJ^2)e_j=0, since MJ^2 is annihilated by J and lies in soc M.

For a in e_i J^2 e_j with i not in T, every m a belongs to MJ^3=0.
For such an a with j not in S, every m a belongs to (MJ^2)e_j=0. In either
case faithfulness makes a=0. This proves the first assertion of (1).

If a is in e_i J e_j with i not in T and j not in S, then

    M a = (M e_i)a is contained in (MJ^2)e_j=0,

so again a=0. This proves the second assertion. Since T and S are disjoint,
the displayed list gives every permitted arrow type. In particular only
T vertices can precede T vertices and only S vertices can follow S
vertices. Products of two radical elements inside either boundary corner
are zero by the first assertion of (1). QED.

Thus the possible internal cycles or arrows relevant to this equality
problem are confined to two radical-square-zero boundary corners. This
does not say those corners are semisimple.

## 2. Balance confines the syzygy and cosyzygy to opposite boundaries

Assume (B). Then

    Omega M is supported entirely on S,
    Omega^- M is supported entirely on T.                        (2)

Moreover, in the projective cover P0->M the map is an isomorphism at every
vertex outside S. In the injective envelope M->I0 the map is an
isomorphism at every vertex outside T.

**Proof.** The projective cover of Omega M has summands only P_i for i in
S, by the first equality in (B). Every P_i with i in S is supported on S,
because S is successor closed. Its quotient Omega M is therefore
supported on S. The exact projective-cover sequence gives the asserted
componentwise isomorphisms.

Dually the injective envelope of Omega^- M has summands only I_i for i
in T. Every I_i for i in T is supported on T, since T is predecessor
closed. The cosyzygy embeds into that envelope and hence is supported
on T. Its defining exact sequence gives the dual componentwise assertion.
QED.

The remaining possible radical of Omega M is therefore a module over
the radical-square-zero algebra A_S; the remaining possible radical
layers of the cosyzygy lie over A_T. There is no contribution from the
interior vertices I to either obstruction.

## 3. An arrow-free boundary gives a semisimple (co)syzygy

An induced boundary corner is called arrow-free here only in the literal
sense that there is no ordinary quiver arrow between its vertices,
including loops. By section 1 it is then semisimple.

**Proposition.** Under (B):

* If A_S is arrow-free, then Omega M is isomorphic to soc M and is
  semisimple projective. In particular pd M<=1.
* If A_T is arrow-free, then Omega^- M is isomorphic to top M and is
  semisimple injective. In particular id M<=1.

**Proof.** If A_S is arrow-free, successor closure means every vertex of
S is an ordinary sink. Its simple module is projective. Section 2 makes
Omega M a module over this semisimple corner, so Omega M equals its top.
The first equality of (B) identifies that top with soc M. Thus the
syzygy is semisimple projective. The dual argument uses predecessor
closure: arrow-free T vertices are ordinary sources and their simples
are injective. QED.

This implication requires no representation-finiteness. It does not infer
arrow-freeness from finite type; that is precisely an unproved further step.

## 4. A finite-type brick of projective dimension at most one is rigid

This standard deformation argument is included to specify the complete
scope of the conditional conclusion. The dual assertion holds for
injective dimension at most one.

Let E be a brick over a representation-finite algebra and suppose
Ext^2(E,E)=0. The usual normalized bar-cochain obstruction calculation
makes its module-deformation functor formally smooth: across a square-zero
small extension of coefficient rings, the obstruction to lifting the
action is an Ext^2(E,E) class, hence is zero. This is the same explicit
action-obstruction calculation in
`coordinate-descent-deformations.md`, section "A first-order test with
an integration hypothesis". The representation scheme at E is therefore
smooth, and its tangent space has dimension

    dim orbit(E) + dim Ext^1(E,E).

For completeness, the tangent identification sends a first-order change
of the action to a derivation with values in End_k(E); changes of basis
give the inner derivations, and their quotient is Ext^1(E,E). Formal
smoothness makes this tangent dimension the local dimension.

At the dimension vector of E there are finitely many orbits. Every orbit
has dimension at most dim G-1, because every nonzero module has its
one-dimensional scalar endomorphisms. The brick E already has orbit
dimension dim G-1. Thus the local dimension cannot exceed dim orbit(E).
The displayed tangent formula forces Ext^1(E,E)=0.

Projective dimension at most one implies Ext^2(E,E)=0, so this proves
the stated assertion. Injective dimension at most one gives the same
vanishing by the dual argument. The finite-type hypothesis matters:
without it the formally smooth brick locus can have positive-dimensional
families of distinct orbits.

## 5. Conditional one-sided tau-rigidity and an actual exclusion

Assume A is representation finite and (B) holds. Put

    S_w = sum_i (dim M_i) s_i,
    T_w = sum_i (dim M_i) t_i,
    a = dim Hom(M,tau M),
    b = dim Hom(tau^- M,M).

The exact presentation identities already proved in the campaign give,
under (B),

    a=1-T_w+S_w,  b=1-S_w+T_w.                         (3)

No bound on a+b is being assumed: their sum is exactly two here because
the separate equality hypothesis (B) has already been imposed.

If A_S is arrow-free, section 3 gives pd M<=1 and section 4 gives rigidity.
Additivity of Hom(M,-) minus Ext^1(M,-) on the composition factors of M
then gives

    T_w-S_w=1,

since Ext^1(M,S_i) has multiplicity s_i under (B). Substitution in (3)
gives

    (a,b)=(0,2).                                      (4)

Dually, if A_T is arrow-free, then id M<=1, M is rigid,

    S_w-T_w=1,  (a,b)=(2,0).                          (5)

In particular both boundary corners cannot be arrow-free in the balanced
case: the two displayed differences would be contradictory. Equivalently,
the projective- and injective-dimension bounds together with rigidity
would trigger Claim 63's strict cut inequality. This is an actual
exclusion of a class of equality configurations, not an assumption that
generic End dimension two is semisimple.

The inaccessible M7 example has T={c}, an arrow-free source, whereas S
contains the loop vertex 0 and the arrow 0->e. Its already-computed
id M=1, rigidity, and (a,b)=(2,0) agree with (5). The opposite example
agrees with (4). These are applications of the proposition, not additional
computational premises.

## 6. What remains after this reduction

If at least one boundary corner is arrow-free, one of the requested
semisimplicity conclusions follows and the corresponding one-sided
tau-rigidity is proved. This does not itself force the required two-brick
cut with nonzero cross-Ext: M7 is already inaccessible in that situation
and requires its separate replacement construction.

The unhandled possibility for semisimplicity is that both A_T and A_S have
internal arrows. The new structure still confines all of them to two
representation-finite radical-square-zero corners, separated by vertices
which have arrows only from T and to S. No argument was found that turns
those two internal boundary configurations into an affine cleaving
diagram in general, or forces one of the two radicals to vanish.

Even if one proves that stronger semisimplicity assertion, the global
selection of a semisimple two-dimensional endomorphism ring and a nonzero
cross-extension remains a separate obligation. The root's ordinary-source
Grassmannian bounds are compatible with this reduction: when A_T is
arrow-free, every top-support vertex is an ordinary source. Those bounds
have not yet supplied the missing choice among the socle-side cuts.

No proof of full brick no-gap, no universal semisimplicity assertion, and
no new counterexample is claimed.

## 7. Exact coefficient conditions for the proposed injective-to-projective map

The parent suggested the following mechanism: for arrows

    a:p->q, c:q->r, b:r->s,

with ac and cb nonzero but acb=0, try to map I_s to P_p by sending the
dual of cb to a and the dual of b to ac. The following calculation gives
all naturality conditions, including those from other incident arrows.
It is a constructing calculation, not an audit of the suggestion.

Choose an idempotent-preserving radical grading

    A=A_0 direct-sum V direct-sum W,
    A_0=k^n, V a complement of J^2 in J, W=J^2.

This is an algebra grading when J^3=0: VV is contained in W, and VW=WV=0.
For a basic representation-finite algebra, every corner of V and every
corner of W has dimension at most one. One way to see the needed bound is
that a representation-finite algebra has only finitely many two-sided
ideals: the ideals are distinguished by the annihilators of the bounded-
dimensional regular quotients A/K. Every subspace of a fixed corner of
J/J^2 is an ideal in A/J^2, and every subspace of a corner of J^2 is an
ideal in A. Two independent vectors would give infinitely many lines.

Fix p,s. Give P_p=e_p A its radical grading and I_s=D(Ae_s) the dual
grading, with duals of degree-l paths in degree -l. A homogeneous map
f:I_s->P_p of degree three has only the following possible components:

    F_q: (e_q W e_s)^* -> e_p V e_q,
    G_r: (e_r V e_s)^* -> e_p W e_r.                   (6)

Every space in (6) is at most one-dimensional. Introduce a left node q
when both spaces in F_q are nonzero, and a right node r when both spaces
in G_r are nonzero. Write their unknown coefficients as alpha_q and
beta_r. The left and right nodes are separate copies even if q=r.

Choose z_q in every nonzero e_q W e_s and w_r in every nonzero e_p W e_r,
even when the corresponding graph node is absent. Choose a_q in every
nonzero e_p V e_q and b_r in every nonzero e_r V e_s. At actual nodes set

    F_q(z_q^*)=alpha_q a_q,
    G_r(b_r^*)=beta_r w_r.

For each arrow c:q->r such that e_q W e_s and e_p W e_r are both nonzero,
write the defined products as

    a_q c=A_c w_r,
    c b_r=B_c z_q.                                    (7)

If the corresponding arrow a_q or b_r is absent, its coefficient term
is zero; there is then no unknown at that node. Zero products likewise
have coefficient zero. The necessary and sufficient equations are

    alpha_q A_c = beta_r B_c                           (8)

for all such c, with absent-node terms read as zero.

**Proof of sufficiency as well as necessity.** Right action by c on I_s
is dual to left multiplication by c on Ae_s. Thus it sends z_q^* to
B_c b_r^* on the relevant degree-minus-one component. Naturality for c
on degree-minus-two vectors is precisely (8). On degree-minus-one
vectors, applying f gives a degree-two vector of P_p, which is killed
by J. Applying c first gives a degree-zero vector of I_s, on which the
degree-three map is zero. Thus both sides are zero. The same is true
on degree-zero vectors. Idempotent naturality is built into (6).
Since A is generated by A_0 and V, these checks prove A-linearity.
Conversely every degree-three homomorphism has exactly the components
(6) and must satisfy these equations. QED.

This is a weighted bipartite graph calculation:

* If A_c and B_c are both nonzero, (8) relates the two node coefficients
  by a nonzero scalar.
* If exactly one is nonzero, (8) forces the coefficient on that side
  to zero. Call that node pinned.
* If both are zero, there is no constraint.

A connected component with a pin contributes zero. An unpinned component
contributes one dimension exactly when its edge ratios are consistent
around every cycle; otherwise it also contributes zero. Isolated
unpinned nodes count as one-dimensional components. Hence this graph
computes Hom_A(I_s,P_p)_3 exactly. In a homogeneous multiplicative basis
whose nonzero products have coefficient one, cycle consistency is
automatic, and only pinning matters.

The original three-arrow proposal corresponds to an edge with both
coefficients nonzero. It yields a genuine map only if its coefficients
can be extended across the whole component and survive every pin.

## 8. The faithful-brick restriction and a finite-type pinning boundary

Use the already-established faithful-brick fact, with constructing
provenance `/root`: if a faithful brick is not projective-injective, then
Hom_A(DA,A)=0. In the balanced case (B), M is neither projective nor
injective, since its nonzero socle and top are the respective syzygy and
cosyzygy boundary multiplicities. Therefore the coefficient graph in
section 7 has no surviving component for any p,s. Every component
containing the proposed ac/cb configuration must meet a pin or have
inconsistent scalar ratios.

Finite type alone does not make those pins disappear. Here is an explicit
finite-type local boundary. Take the quiver

    p --a--> q --c--> r --b--> s,
              |
              d
              v
              u

with relation acb=0. Its underlying graph is D5, so this quotient of a
hereditary Dynkin path algebra is representation finite. Its radical
cube is zero, and ac, cb, ad are all nonzero.

For the pair (p,s), the coefficient graph has the left node q, right
node r, and the edge c giving alpha_q=beta_r. The extra arrow d gives
alpha_q ad=0, since there is no arrow u->s. Thus alpha_q=0 and beta_r=0.
In fact these are all possible components of a map I_s->P_p: the two
modules overlap only at q and r, with the same one-dimensional spaces
as in (6). Hence Hom(I_s,P_p)=0 despite the original nonzero ac and cb.

This example is a boundary for the local map construction, not a claimed
faithful balanced brick. It shows exactly why the graph of a single
truncated path and finite representation type do not certify the map.
To obtain a global conclusion, one would need to use the faithful module
and its balanced multiplicities to control the pins, or prove that the
additional constraints needed to prevent a module splitting force an
affine configuration. No such general implication was established here.
