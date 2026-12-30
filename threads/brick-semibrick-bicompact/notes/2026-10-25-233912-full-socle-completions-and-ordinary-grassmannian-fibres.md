# Full-socle completions and ordinary Grassmannian fibres

Date: 2026-10-25T23:39:12+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Let A be a basic, connected, nonsemisimple finite-dimensional algebra
over an algebraically closed field k of arbitrary characteristic. Modules
are finite-dimensional left modules. Put

    J=rad A,       L=soc(_A A)={a in A : Ja=0},       C=A/L.

This note gives a direct version of the canonical completion in Claim 156.
It applies to every nonsimple faithful brick, without selecting a quotient
profile or changing algebras by tilting. Its fibres are ordinary products
of Grassmannians with an explicitly identified stabilizer. The module
over C varies, and remains the unbounded input in the uniqueness problem.

## 1. Removing the full socle gives a faithful module over C

The left socle L is a nonzero proper two-sided ideal. Indeed Ja=0
implies J(ab)=0 and J(ba)=0 for every b in A, and L=A would force J=0.
For every A-module B, L annihilates B/soc B. If B is faithful, then

    ann_A(B/soc B)=L.                                 (1)

For a in A, its action on B/soc B is zero precisely when aB is
contained in soc B, or equivalently JaB=0. Faithfulness makes this
equivalent to Ja=0. Thus Q=B/soc B is faithful over the fixed proper
quotient C.

Unlike the two-sided socle {a:Ja=aJ=0} in the earlier Claim 155 model,
L need not lie in J or have square zero. In particular, C may have
fewer simple classes than A. The constructions below still use Ext
over A; the simples in the socle need not be C-modules.

If B is a nonsimple brick and S=soc B, then

    Hom_A(B,S)=0,       Hom_A(Q,S)=0.                  (2)

A nonzero map from B to a simple summand of S, followed by its
inclusion in B, would be a nonzero noninvertible endomorphism. The
second vanishing follows by precomposing with B -> Q.

## 2. The universal extension completes every such brick

Fix a set I of ordinary simple classes S_i. For an A-module Q with
Hom_A(Q,S_i)=0 for all i in I, write

    E_i(Q)=Ext_A^1(Q,S_i),       h_i=dim E_i(Q),
    S_h(Q)=direct-sum_(i in I) S_i tensor_k E_i(Q)^*.

Take the universal extension

    0 -> S_h(Q) -> C_I(Q) -> Q -> 0,                  (3)

whose class is the direct sum of the identity tensors in
E_i(Q) tensor E_i(Q)^*. Equivalently, the connecting maps
Hom_A(S_h(Q),S_i) -> Ext_A^1(Q,S_i) are isomorphisms. Consequently

    Hom_A(C_I(Q),S_i)=0       for all i in I.          (4)

Now take a nonsimple brick B, set Q=B/soc B, and let I be the exact
support of its socle. Write soc B=S_m=direct-sum_i S_i^{m_i}, with
every m_i positive. The connecting maps associated with B give
injections k^{m_i} -> E_i(Q), by (2). Hence h_i>=m_i. Choosing bases
extending these injections realizes B as a pushout of (3) and gives

    a_i=h_i-m_i>=0,
    0 -> S_a -> C_I(Q) -> B -> 0.                    (5)

Moreover,

    soc C_I(Q)=S_h(Q).                               (6)

Every simple submodule of C_I(Q) maps into soc B. Its inverse image
under (5) is exactly S_h(Q), because the two maps onto Q agree.
This proves (6).

There is also a useful orthogonality condition:

    Hom_A(Q,C_I(Q))=0.                               (7)

First Hom_A(Q,B)=0, since a nonzero map Q -> B would give a nonzero
noninvertible endomorphism after precomposition with B -> Q. Applying
Hom_A(Q,-) to (5), and using Hom_A(Q,S_a)=0, proves (7).

## 3. Completion is fully faithful on its full-socle domain

Let D_I be the full subcategory of mod C consisting of the modules Q
with Hom_A(Q,S_i)=0 for all i in I and satisfying (6). It is additive
and closed under direct summands. Every faithful brick with socle
support I supplies an object of D_I by Sections 1 and 2.

The construction C_I is an additive, fully faithful functor on D_I.
For a map f:Q -> Q', the duals of the pullbacks
E_i(Q') -> E_i(Q) determine a map S_h(Q) -> S_h(Q'). The identity
extension classes are compatible with these two maps. A map of (3)
therefore exists and is unique, because Hom_A(Q,S_h(Q'))=0. This
defines C_I(f), and uniqueness gives functoriality. Conversely every
map C_I(Q) -> C_I(Q') preserves the full socle and descends to a map
Q -> Q'. Compatibility of the extension classes forces the specified
socle map, and the same vanishing gives uniqueness. Thus

    Hom_A(C_I(Q),C_I(Q'))=Hom_C(Q,Q'),
    End_A(C_I(Q))=End_C(Q).                           (8)

No exactness on arbitrary short exact sequences in D_I is asserted.
For an object arising from a brick, (7) additionally says that this
endomorphism algebra acts faithfully on S_h(Q): an endomorphism of
C_I(Q) killing its socle factors through Q, so is zero.

## 4. Ordinary Grassmannians and scalar stabilizers

Fix Q in D_I and positive integers m_i<=h_i. Put a_i=h_i-m_i. Every
submodule N of S_h(Q) of multiplicities a_i is determined by a point of

    G_(Q,m)=product_(i in I) Gr(a_i,E_i(Q)^*).         (9)

Let Omega_(Q,m) be the locus where B_N=C_I(Q)/N is faithful, is a
brick, and has full socle S_h(Q)/N. This is an open locus, possibly
empty, in (9). Faithfulness and brickness are open rank conditions.
For the socle condition, the quotient already contains S_h(Q)/N;
requiring dim Hom_A(S_j,B_N)=m_j for j in I, and zero for j outside I,
is an open minimum-dimension condition. Every faithful brick with
Q=B/soc B and the specified multiplicities arises this way.

The group Aut_C(Q), identified with Aut_A(C_I(Q)), acts on (9).
Its orbits in Omega_(Q,m) classify the middle terms. More generally,
for two such quotients with the same socle support I,

    Hom_A(B_N,B_N')
      = {f in Hom_C(Q,Q') : C_I(f)(N) subset N'}.     (10)

To prove surjectivity, a map B_N -> B_N' descends along the full
socles to f:Q -> Q'. Compare its composite with C_I(Q) -> B_N to
the composite C_I(f) followed by C_I(Q') -> B_N'. Their difference
has image in soc B_N', and (4) makes that difference zero. The
converse is descent through the quotient, and injectivity follows
again from (4). This identification respects composition.

In particular, the stabilizer algebra of a brick point is exactly k,
and its stabilizer group is the scalar group k^*. There is no extra
ideal to divide out. Every brick orbit has dimension dim End_C(Q)-1,
whereas (9) has dimension sum_i a_i m_i. Therefore, if Omega_(Q,m)
is nonempty, its excess

    delta=sum_i a_i m_i-dim End_C(Q)+1                (11)

is nonnegative. If delta>0, the fibre contains infinitely many bricks
of one dimension vector. If delta=0, it contains at most one brick
isomorphism class: all its orbits are open in one irreducible variety.

Under U(A), brick-discreteness from Claim 58 therefore gives

    dim End_C(Q)-1=sum_i m_i a_i,                     (12)

and at most one brick for each Q,m. This is the full-socle version of
the earlier canonical extension-fibre equality, with an actual action
on ordinary Grassmannians for each fixed Q. It does not identify the
spaces obtained by varying Q with ordinary Grassmannians.

Equivalently, at a brick point under U the restriction map

    End_C(Q)/k -> direct-sum_i Hom_k(N_i,E_i(Q)^*/N_i)

is a vector-space isomorphism. Its kernel is zero by (10), and (12)
equates the dimensions. This is a constraint on the actual action of
the endomorphism algebra, in addition to the numerical equality.

## 5. The excess is a cross-extension kernel, and need not vanish

The long exact sequence for 0 -> soc B -> B -> Q -> 0, together with
(2), gives

    a_i=dim ker[Ext_A^1(B,S_i)
                  -> Ext_A^1(soc B,S_i)].            (13)

For the fixed injective envelope I_i=I_A(S_i), one also has

    a_i=dim Hom_A(Q,I_i/S_i)-dim e_i B.               (14)

Indeed, applying Hom_A(Q,-) to 0 -> S_i -> I_i -> I_i/S_i -> 0
gives h_i=dim Hom_A(Q,I_i/S_i)-dim e_i Q, by (2). Subtracting m_i
proves (14). Having fixed targets I_i/S_i alone does not bound these
Hom spaces as Q varies.

Because each m_i is positive, (12) shows that under U(A) the following
are equivalent: all a_i vanish; Q is a brick; and B=C_I(Q). If C is
brick-finite, only finitely many faithful bricks have this property,
allowing all finitely many choices of I. For any fixed Q there are
also only finitely many possible m and at most one brick for each m.

Nonzero a is compatible with U even when Q is indecomposable. Here
is a five-dimensional example. Specify A by idempotents e_1,e_2,
an element x=e_1 x e_1, and a=e_2 a e_1, with x^2=0 and ax nonzero.
Its basis is e_1,e_2,x,a,ax. A left module is a pair of vector spaces
(U,V), a square-zero operator X on U, and a map F:U -> V.

There are exactly four brick classes: S_1, S_2, the module P with
U=V=k, X=0 and F=1, and the module B with

    U=<u_0,u_1>,  V=k,
    X u_0=u_1,  X u_1=0,  F u_0=0,  F u_1=1.

For completeness, write U=(k[x]/x^2)^p direct-sum k^q. A mixed brick
must have F surjective, otherwise S_2 splits off. Also F is injective
on ker X: a simple S_1 submodule and the available S_1 quotient would
otherwise give a nonzero noninvertible endomorphism. Thus, writing
m=dim V and ell=dim ker F, one has p+q<=m<=2p+q and 0<=ell<=p.
The endomorphism algebra of U has dimension 2p^2+2pq+q^2. Preserving
ker F imposes at most m ell conditions, so

    dim End_A(U,V,X,F)
      >=2p^2+2pq+q^2-m ell
      >=p^2+pq+q^2.

Here m ell=(2p+q-ell)ell<=p(p+q). A brick therefore requires
(p,q)=(1,0) or (0,1). The second case gives P. The first gives B
when m=1; m=2 makes F invertible and leaves a two-dimensional
endomorphism algebra. The unit group of k[x]/x^2 is transitive on
the possible kernels for B. Modules supported at one vertex give
only S_1 and S_2. This proves the stated list. The maps
S_2 -> P, S_2 -> B, P -> S_1, B -> S_1 and P -> B are all nonzero,
so the only two-element semibrick is {S_1,S_2}. In particular U(A)
holds, without a classification input. Directly, an endomorphism
of the displayed B acts on U as c+dX, and preserving ker F=ku_0
forces d=0, confirming its brick property.

The displayed B is faithful: X is nonzero, and F and FX are linearly
independent. Its socle is S_2, and

    L=<e_2,a,ax>,       C=k[x]/x^2,
    Q=B/soc B=C,        dim End_C(Q)=2.

The projective cover A e_1 -> Q has kernel S_2^2. Since
Hom_A(A e_1,S_2)=0, one gets h_2=dim Ext_A^1(Q,S_2)=2.
The completion C_{ {2} }(Q)=A e_1 has full socle S_2^2, and B
is its quotient by the line ka. Thus m_2=a_2=1 and (12) reads
2-1=1. Since S_2 is projective, (13) gives a nonzero kernel of
dimension one. Both Q and its completion are indecomposable nonbricks.

The same nonvanishing occurs under the finite torsion-boundary
hypotheses of Claim 156, apart from its infinitude assumption. Take
the hereditary D4 algebra with three sources 1,2,3 pointing to a sink
0, using a_i=e_0 a_i e_i. Let B have k at each source and k^2 at the
sink, with images k(1,0), k(0,1), k(1,1). Preserving three distinct
lines makes B a faithful brick. Its socle is S_0^2 and

    Q=S_1 direct-sum S_2 direct-sum S_3,
    h_0=3,       m_0=2,       a_0=1.

Its completion is A e_1 direct-sum A e_2 direct-sum A e_3; quotient
by the diagonal S_0 gives B, after rescaling the third source.
The algebra is representation-finite of type D4 and satisfies U,
as in the [existing D4 note](2026-10-25-143028-cotilting-model-for-the-finite-boundary-intersection.md#3-the-d4-example-retains-all-four-simples-in-the-model).
Take V=DA and T=Fac DA. Heredity makes
V classical tilting, and direct inspection gives Hom_A(DA,A)=0 and
Hom_A(DA,B)=0: maps from a source injective simple vanish, while a
map from the sink injective would have its central image in all
three arrow lines. Thus B belongs to T^perp, Q belongs to T, and
T has finitely many bricks. The extra finite boundary does not force
the kernels (13) to vanish for all its bricks.

## 6. Consequence for the proof goal

In a minimal counterexample to finite-size uniqueness, C=A/L is
brick-finite and all but finitely many A-bricks are faithful. The
construction covers all those nonsimple bricks. An infinite family
must use infinitely many Q, with all but finitely many of them
nonbricks. The Q have unbounded dimensions: if dim Q were bounded,
the h_i would be bounded, since Ext_A^1(Q,S_i) is a quotient of
Hom_A(Q,I(S_i)/S_i). Then m_i<=h_i bounds dim B, contradicting
brick-discreteness.

No bound on the a_i is proved or refuted here. Nonzero excess does
not establish unbounded excess. The exact remaining problem is to
exclude unbounded faithful C-modules Q admitting the scalar-stabilizer
quotients above, using the global uniqueness hypothesis on A. The
examples rule out universal vanishing as a sufficient intermediate
lemma. They are tests of that lemma, not counterexamples to the
finite-size conjecture.
They do not exclude a theorem giving eventual vanishing for large
bricks under further global hypotheses.

## Canonical implications

Strengthen Claim 155 by the full-socle completion and ordinary
Grassmannian description, retaining the distinct two-sided-socle
lifting obstruction. Record the nonvanishing tests in the active
route. Claim 156 remains useful for its additional finite torsion
boundary; no claim is subsumed. No computation, data/ artifact,
manuscript edit or independent audit was performed.
