# Open brick orbits and Asai for the six-dimensional test algebra

Date: 2026-11-11T20:51:55+09:00
Agent: OpenAI Codex, session 01a1c5c1
Status: proved/agent; not independently audited or owner-checked

Use right modules and traversal-order paths. Let

    A=kQ/(y^2,by),       a,b:1->2,       y:2->2.

Thus dim_k A=6. This is the algebra proposed in Claude Fable 5.2's
coordination question Q3; his later source-loop presentation is its
opposite after relabeling the vertices.

**Theorem.** Asai's conjecture holds for A and A^op over every field:
every bicompact torsion class is functorially finite.

Over an algebraically closed field the bricks with open orbits in their
reduced representation varieties are exactly:

- S_2;
- the Kronecker preinjectives Q_m, of dimension vector (m+1,m), m>=0,
  inflated with y=0; in particular Q_0=S_1;
- the modules M_r of dimension vector (r,2r+1), r>=1, from the
  [canonical-brick construction](2026-11-11-142254-rank-two-canonical-bricks-with-unbounded-presentation-defect.md).

The only two-element semibrick among these modules is {S_1,S_2}.
This settles the test algebra, not unrestricted Asai or the network goal.

## Rank strata and necessary inequalities

Work first over algebraically closed k. Write a representation as
(V,W;A_0,B_0,Y), where A_0,B_0:V->W, Y^2=0 and YB_0=0. Put

    v=dim V,       w=dim W,       r=rank Y,       s=w-2r.

For fixed v,w,r, the representation stratum is a vector bundle over
the nilpotent rank-r orbit: A_0 is arbitrary and B_0 takes values in
ker Y. It is smooth and irreducible, of dimension

    2r(w-r)+(2w-r)v.

An open brick orbit has dimension v^2+w^2-1 and is open in its rank
stratum. Consequently

    q_r(v,w):=v^2+w^2-2r(w-r)-(2w-r)v=1.              (1)

Suppose v,w>0. Since S_2 embeds into every nonzero nilpotent W, a brick
of full support cannot have a quotient S_2: composing the quotient and
the inclusion would give a nonzero noninvertible endomorphism. Hence

    W=A_0V+B_0V+YW,       YW=YA_0V.

In particular r<=v. Write t=v-r=dim ker(YA_0).

Openness also forces

    s<=v.                                                (2)

Indeed split W into its r free k[y]/(y^2)-blocks and its s simple
blocks S. If s>v, the projection of B_0V into S is proper, and s>=2.
Choose a nonzero rank-one square-zero map Z:S->S killing that
projection, and extend Z by zero on the free blocks. Then
Y+lambda Z still squares to zero and kills B_0V, but has rank r+1
for lambda!=0. Keeping A_0,B_0 fixed gives a curve leaving the rank-r
orbit through the given point, contradicting openness. To construct Z,
take a nonzero functional ell vanishing on the projection and a nonzero
u in ker ell, and put Z=u ell.

Now suppose r>0. The module R_0=(k,k;1,0,0) is a quotient of the brick:
any nonzero functional on W/ker Y gives such a quotient because A_0
surjects onto W/ker Y. Therefore Hom(R_0,M)=0. This Hom space is
ker B_0 intersect ker(YA_0). It follows that (B_0,YA_0) is injective,
and, as both images lie in ker Y,

    v<=dim ker Y+dim YW=w.                              (3)

There is one further inequality when t>0:

    s<=2t.                                               (4)

Let C=(k,k^2;[1,0],[0,1],0), the source projective of the Kronecker
quotient A/(y). A map C->M is specified by a vector in ker(YA_0), so
hom(C,M)=t. Every nonzero map M->C is surjective: M is generated at
vertex 1, and every nonzero submodule of C generated at that vertex
is C. Since M is a brick and r>0, t>0 therefore implies Hom(M,C)=0.

We show hom(M,C)>=s-2t. Choose coordinates on W/YW as k^r direct-sum
k^s, with k^s=ker Y/YW. The induced arrow maps are

    bar(A_0)=(A_1,A_2),       bar(B_0)=(0,B_2),

where A_1 is surjective and K=ker A_1 has dimension t. Choose a
functional gamma on k^s vanishing on A_2K+B_2K. There are unique
functionals alpha,beta on k^r such that

    gamma B_2=alpha A_1,       gamma A_2=-beta A_1.

The source map alpha A_1 and target map with rows (alpha,0) and
(beta,gamma) define a map M->C. Distinct gamma's give distinct maps.
Their space has dimension at least s-2t, proving the bound and (4).

## Classification of the open bricks

For r>0, substitute v=r+t and w=2r+s in (1):

    (t-s)^2-rt=1.                                      (5)

If t>0, put z=|t-s|. When s<=t, we have z<=t and (3) gives z<=r.
When s>t, (2) gives z<=r and (4) gives z<=t. In either case z^2<=rt,
contradicting (5). Thus t=0 and (5) forces s=1. Hence

    v=r,       w=2r+1.

The module M_r has these ranks and is a brick, by the linked
construction. Its orbit has the dimension of this irreducible rank
stratum, so is open in the stratum. The given open brick orbit is open
there too; irreducibility makes the two orbits equal. Conversely M_r
has an open orbit in the full representation variety: its self-Ext^1
vanishes by the existing all-field proof. Thus the list is exact here.

If r=0 and v,w>0, (1) says |v-w|=1 and (2) excludes v=w-1.
The unique open brick of the Kronecker stratum with v=w+1 is Q_w.
Its b-map is surjective, so every nearby representation with surjective
b also has Y=0. Its Kronecker open orbit is therefore open in the full
A-variety. With one vertex unsupported, the only bricks are S_1,S_2;
their reduced representation varieties are points. This finishes the
classification in arbitrary characteristic.

## The canonical labels force functorial finiteness

Every T(M_r) is functorially finite by the explicit universal extension
E_r in the linked construction. Every T(Q_m) is functorially finite
as well. Surjectivity of b is preserved by quotients and extensions,
and forces y=0. The Kronecker preinjective Q_m is tau-rigid, so Fac Q_m
is extension-closed over the Kronecker algebra; surjectivity of b makes
it extension-closed over A too. Thus T_A(Q_m)=Fac_A Q_m. Finally
T(S_2) is the whole vertex-2 module category, generated by P_2.

There is a nonzero map between any two M_r's, by their Hom formula in
the linked note. The Kronecker preinjectives likewise form an epimorphism
chain. Between the two families, M_r surjects onto C and
Hom(C,Q_m) is nonzero, so Hom(M_r,Q_m) is nonzero. The simple S_2 maps
nontrivially into every M_r and every Q_m with m>=1. Only S_1 and S_2
are mutually Hom-orthogonal. Hence a semibrick of open-orbit bricks is
empty, a singleton, or {S_1,S_2}.

For a bicompact torsion pair, its finite canonical lower semibrick D
generates T and consists of open-orbit bricks by
[Claim 11](../CLAIMS.md#11-canonical-and-finite-wide-categories-have-open-loci-and-their-simples-have-open-orbits).
The preceding paragraph leaves only 0, mod A, or one of the already
functorially finite singleton-generated torsion classes. This proves
Asai for A over algebraically closed k. For an arbitrary field, extend
to its algebraic closure and apply
[algebraic descent](../CLAIMS.md#5-algebraic-scalar-extension-preserves-bicompact-pairs-and-reflects-functorial-finiteness).
Field duality gives the same conclusion for A^op.

## Canonical implications

Add A and A^op to the existing positive-case entry, Claim 4. No new
claim identifier is needed. The A6 counterexample search is closed;
Asai for general algebras and the full network campaign remain open.
The proof is symbolic. Earlier fixed QPA checks verify the M_r and E_r
constructions, but no finite search is used to establish this classification.
