# A source relation-space criterion beyond stratifying idempotent cuts

Date: 2026-10-24T06:47:25+09:00
Agent: /root/graded_realization (construction); /root (promotion)
Status: proved/agent over the fields specified below. Not independently
audited or owner-checked. No computation is used.

A common-factor condition on the quadratic source relation spaces gives
an explicit choice of arrow coordinates and positive weights. It applies
to an unbounded family of strongly connected algebras of global dimension
three, including the eight-dimensional Happel algebra. The construction
does not use a heredity ideal, a stratifying ideal, or a guessed target
resolution. Its rank witnesses are the identity blocks of actual source
differentials.

The algebras in this family are quadratic, so they already have their
positive path-length grading. The extra constructive conclusion is a
good monomial degeneration chosen from the source relation spaces, not
a new class for positive-grading existence or CDC.

Two exact boundaries accompany the construction. Neither proper idempotent
ideal in the whole family is stratifying. Also, after shearing the arrows
of Happel's algebra, every unequal choice of weights on the two forward
arrows gives a singular degeneration. Equality still gives a good grading.
Thus the latter is an obstruction to all strict monomial orientations in
those fixed coordinates, not an obstruction to the full weight/minor
feasibility system.

## 1. A criterion read from the source relation spaces

Work over an arbitrary field k. Let Q have vertices 0,1, a two-dimensional
arrow space U from 0 to 1, and an r-dimensional arrow space V from 1 to 0,
where r>=1. Suppose the source algebra has a quadratic presentation

    A=kQ/(R0,R1),
    R0 subset U tensor V,       R1 subset V tensor U.

Assume the following conditions on these actual quadratic relation spaces:

1. There is a line L in U such that R0=L tensor V.
2. dim R1=r and R1 intersects V tensor L trivially.

These are finite source linear-algebra conditions. The first can be tested
by finding the u for which u tensor V lies in R0; the second is a
transversality condition. The hypothesis includes that these quadratic
spaces generate the whole defining ideal. It does not apply merely from
the quadratic layer of an arbitrary inhomogeneous presentation.

Choose a nonzero a in L and any complementary vector b in U. Projection
of R1 to V tensor (U/L) is an isomorphism. Consequently there is a unique
linear map T:V->V such that the relations are

    a v=0,            v b=T(v) a          for every v in V.      (1)

Call this algebra A_T. The source relation tensors have therefore selected
the arrow a and expressed the remaining relations as a graph; no weight
guess has been made. Give the arrows the weights

    w(a)=2,          w(b)=1,          w(v_i)=1.                   (2)

These weights produce a Cartan-preserving associated graded algebra of
global dimension three. Explicit source rank witnesses follow below.

## 2. Normal paths and the induced filtration

Use traversal order for paths and right modules. Rewrite a v_i to zero
and v_i b to T(v_i) a. Every nonzero replacement decreases the number of
occurrences of b, so this linear rewriting process terminates. Its only
overlap is a v_i b. Reducing the first pair gives zero; reducing the
second gives a T(v_i) a, also zero. There are no inclusion ambiguities.
Thus the normal paths form a basis:

    e0,e1, a,b, v_i, b v_i, v_i a, b v_i a      (1<=i<=r).     (3)

In particular dim A_T=4r+4. This normal-form argument is independent of
the eigenvalues, rank, or nilpotence of T.

The replacements in (1) increase the weight (2): v_i b has weight two,
whereas every nonzero T(v_i) a term has weight three. Equip A_T with the
descending filtration spanned by images of paths of weight at least p.
It is finite because all paths of length at least four vanish. The basis
(3), with the weights of its normal paths, is adapted to this filtration:
normal reduction never lowers weight, and each normal basis element is
represented by its own path of the stated weight.

The initial relations are a v_i=0 and v_i b=0. Hence there is a surjection

    M_r=kQ/(aV,Vb) -> gr A_T.                                  (4)

The monomial algebra M_r has the same basis (3), so dimension equality
makes (4) an isomorphism. The weights (2) were constructed directly from
the source graph relation, not from a target resolution.

With rows indexing right projectives and columns indexing their simple
composition factors, the Cartan matrix is

    C=[[r+1,r+2],
       [r,  r+1]],       det C=1.                              (5)

The repository's opposite Cartan convention transposes this matrix.
Both diagonal entries exceed one, so neither vertex can start a primitive
heredity chain. Section 5 proves the stronger stratifying obstruction.

## 3. Identity pivot blocks in the actual source resolutions

Put P_i=e_i A_T. Their dimensions are

    dim P0=2r+3,         dim P1=2r+1.

The normal basis gives

    rad P0=aA_T direct_sum bA_T ~= S1 direct_sum P1.            (6)

Indeed aA_T is the one-dimensional simple S1, and multiplication by b
embeds the normal basis e1,V,Va of P1 as b,bV,bVa.

Choose a basis v_1,...,v_r of V and write
T(v_j)=sum_i T_ij v_i. Define

    phi:P0^r -> rad P1,       phi(e0 in component j)=v_j.

For j=1,...,r put

    z_j=(b in component j)-sum_i T_ij(a in component i).

Let psi:P1^r->P0^r send its j-th generator to z_j. Relation (1) gives
phi psi=0. The images of the normal basis of the j-th copy of P1 are

    z_j,
    b v_l in component j,
    b v_l a in component j                 (1<=l<=r).          (7)

They are independent: choose respectively the coordinates b, b v_l,
b v_l a in each component. On those coordinates the matrix is the
identity. This is a source rank witness valid for every T and every field.

The image dimension is r(2r+1). On the other hand phi is onto and

    dim ker phi=r(2r+3)-2r=r(2r+1).

Therefore

    0 -> P1^r --psi--> P0^r --phi--> P1 -> S1 -> 0              (8)

is exact. All entries are radical, so it is minimal. Together with (6),
this gives pd S1=2, pd S0=3 and gldim A_T=3.

Here the source weight criterion can be checked without selecting unknown
minors. Give the terms of (8) shifts

    P1,       P0^r<1>,       P1^r<2>.

In psi, the b identity block has degree two including the target shift,
whereas the aT correction has degree three. The pivot coordinates in (7)
have weights 2,3,5, exactly matching the weights of the corresponding
source basis vectors of P1^r<2>. Thus its identity minor has total weight
gap zero and survives. The map phi similarly retains its source rank.

For S0 the compatible shifted terms are

    P0,
    P1<2> direct_sum P1<1>,
    P0^r<3>,
    P1^r<4>.

Its first map has entries a,b, its next is phi into the first summand,
and its last is psi. The same pivot argument, shifted by two, applies.
Both associated graded resolutions are strict exact and minimal. This
proves gldim gr A_T=3 directly from source differentials.

The mechanism is an injective pivot matrix bI with a uniformly heavier
correction aT. It allows arbitrary cycles in the coefficient matrix T:
the inequality concerns the two arrow types, not a nilpotent ordering
of the matrix entries. This is why a scalar source ordering can work
without a directed algebra or a stratifying idempotent cut.

## 4. Happel and a different degeneration of the known twelve-dimensional source

For r=1 and T=0, this is the eight-dimensional Happel algebra, with
relations av=0 and vb=0. It is strongly connected and has Cartan diagonal
(2,2). More generally any scalar T=lambda gives the same algebra after
replacing b by b-lambda a. The criterion thus constructs appropriate arrow
coordinates from the source relation lines, rather than merely invoking
Happel's ordinary path-length grading.

There is also a nonmonomial application to the source in Claim 11:

    a,b:0->1,       c,d:1->0,
    A=kQ/(ac,ad,cb+da,ca+cb+db).

Take V=span(c,d) and

    T(c)=-d,       T(d)=-c+d.

This is precisely (1), over every field. The constructed weights

    w(a)=2,       w(b)=w(c)=w(d)=1

therefore give the good monomial initial algebra

    kQ/(ac,ad,cb,db),

of dimension twelve and global dimension three. Its normal basis is

    e0,e1,a,b,c,d,bc,bd,ca,da,bca,bda.

The previously recorded length-left-lex initial algebra of this same
source has an infinite syzygy cycle. That existing claim is used with
its recorded provenance, not re-audited. The present construction gives
a different, explicitly good degeneration. It shows the benefit of
choosing the pivot orientation from the source relation graph instead
of retaining an arbitrary Gröbner order.

Existing input locator:
threads/cartan-determinant-proof/notes/
2026-07-24-023452-ext-and-anick-orientation-boundaries.md, Section 5.

## 5. No proper stratifying idempotent cut is available

This entire family has a sharper obstruction than the absence of primitive
heredity ideals. Neither ideal A_T e_i A_T is stratifying.

Let E_i=e_i A_T e_i. From (3),

    E0=k direct_sum bV,       E1=k direct_sum Va,

and both radicals square to zero. Each has dimension r+1. The quotient
A_T/(A_T e_i A_T) is the other vertex field k, so

    dim A_T e_i A_T=4r+3.                                    (9)

For e0, as a right E0-module,

    A_T e0 ~= E0 direct_sum k^r.

The second summand is V, killed by bV because v b w=T(v)aw=0.
The left E0-module e0 A_T has dimension 2r+3 and top dimension three:
its radical has the independent components bV and bVa, each of dimension r.
Consequently

    dim(A_T e0 tensor_(E0) e0 A_T)
      =(2r+3)+r*3=5r+3.                                    (10)

For e1, the normal paths similarly give

    A_T e1 ~= E1^2 direct_sum k       as right E1-modules,
    e1 A_T ~= E1 direct_sum k^r       as left E1-modules.

The free summand in e0 A_T e1 is generated by b, with radical basis bVa;
the extra simple summand is generated by a. Thus again

    dim(A_T e1 tensor_(E1) e1 A_T)=5r+3.                       (11)

The multiplication maps in (10)-(11) are onto the ideals in (9), hence
each has kernel dimension r. They are not isomorphisms, so neither
idempotent ideal is stratifying, even before testing higher Tor.

At e1 the higher failure is explicit as well:

    dim Tor_i^(E1)(A_T e1,e1 A_T)=r^(i+1)>0       for i>=1.

Indeed only Tor_i^(E1)(k,k^r) contributes, and the minimal resolution of k
over the radical-square-zero local algebra E1 has projective multiplicity
r^i in degree i.

Every nonzero proper idempotent in a basic two-simple algebra is conjugate
to e0 or e1. Here this can be seen by reducing modulo the radical; lifts
of the same idempotent are conjugate by a unit congruent to one modulo
the radical. Thus passing to a different proper idempotent does not evade
the obstruction. A recursive construction requiring a proper stratifying
idempotent block cannot start on any A_T, despite the explicit good weights.

This does not exclude arbitrary recollements, derived replacements, or
other kinds of exact decompositions. The obstruction is to that specified
source-idempotent mechanism.

## 6. A forced equality wall and the limited Farkas obstruction

Assume k contains nonzero s,t with 1-st nonzero; for example k=Q and
s=t=2, or k=F3 and s=1,t=2. Consider the sheared Happel presentation

    H_(s,t)=kQ/((a-sb)v, v(b-ta)),
    a,b:0->1,       v:1->0.                                  (12)

The new coordinates a'=a-sb, b'=b-ta are independent. In them (12) is
a'v=0, vb'=0, so it has dimension eight and global dimension three by
the source argument above.

Suppose one insists in the old coordinates on taking av and vb as the
strictly lowest-weight relation terms. The two necessary inequalities are

    w(b)-w(a)>0,       w(a)-w(b)>0.

Adding them yields 0>0. This is a positive dual dependency for that
chosen initial pattern. It is not a dual obstruction to every minor
choice: equal weights keep both relations and give a good grading.

In fact all positive arrow-weight possibilities in these old coordinates
can be classified. If w(a)<w(b), the initial relations contain av and va.
Also vbv=0 in the source, since

    vbv=t vav=ts vbv

and 1-st is invertible. Hence there is a surjection

    B=kQ/(av,va,vbv) -> gr H_(s,t).

The algebra on the left has basis

    e0,e1,a,b,v,bv,vb,bvb,

of dimension eight, so this map is an isomorphism. It is singular:
vB has basis v,vb, and its projective cover P0->vB has kernel

    aB direct_sum bvB ~= S1 direct_sum vB.

Thus Omega(vB) contains vB again. If w(a)>w(b), interchanging a,b gives
the same conclusion. When w(a)=w(b), the source relations are homogeneous,
so the associated graded algebra is the original H_(s,t), of global
dimension three.

Therefore the good positive arrow-weight locus in these fixed coordinates
is exactly

    w(a)=w(b)>0,       w(v)>0.                               (13)

Every strict separation is singular. Changing to a',b' removes the false
orientation cycle and makes the construction in Sections 1-3 available.
This proves that retaining ties or changing source coordinates is essential
for a universal strategy. It does not prove that the full source weight/minor
system is empty in any finite-global-dimension example.

## 7. Scope and next mathematical discriminator

The relation-space criterion constructs coordinates and weights from a
recognizable source structure. Its identity pivot minors are reusable in
larger source resolution matrices whenever one can isolate a block with
an injective light part and a uniformly heavier correction. The family
shows that this need not come from a heredity chain or any proper
stratifying idempotent ideal.

The exact present limitation is the common-factor/transversality hypothesis
on quadratic relation spaces. Finite global dimension has not been shown
to produce such a form, or an analogous finite collection of pivot blocks,
after arbitrary source coordinate changes. The forced wall (13) also
prevents replacing that coordinate problem by a generic strict orientation.

A concrete next discriminator is to seek a finite source resolution whose
full-rank minors can be arranged into several light identity blocks while
the required tail inequalities form a positive dependency cycle. One must
then distinguish a removable coordinate cycle, as in (12), from an actual
obstruction to every admissible rank-minor choice. Neither possibility is
settled here. The unrestricted CDC goal remains open.

No computation or data output is used. The existing source facts are
identified above with their provenance; no independent audit is performed.

## Canonical implications

Claim 11's source has an explicit good alternative monomial degeneration,
although its old fixed-tip degeneration is singular. The full family
supplies a scope barrier to recursion through proper stratifying
idempotent ideals. The sheared Happel calculation shows that generic
strict arrow weights cannot replace the search over ties and coordinates.
These conclusions are retained as evidence for the live construction
problem rather than as a new CDC subclass.
