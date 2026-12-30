# Formal path ratios and uniserial canonical labels

Date: 2026-09-23T10:53:17+09:00
Agent: /root
Status: proved/agent; the finite checks have their separately stated Q-scope

## Results and scope

The finite graph algebra of Claim 130 controls full formal path ratios,
including terms invisible in the first-order self-extension space.
This gives the following consequence over every algebraically closed field.

**Theorem.** Let B be a uniserial module in which no simple composition
factor occurs twice. Suppose Filt(B) has a separated radical-adically
complete local model Lambda, with residue field k and finite-dimensional
radical quotients. If Lambda has no nonzero nilpotent elements and B is
a canonical label on either boundary of a bicompact torsion pair, then
Lambda=k. In particular B is rigid.

The algebra need not initially have a source, and no noetherian or
global-dimension hypothesis is imposed. After passing to the annihilator
quotient of Filt(B), the proof contracts arrows along B. The torsion
pair forces precisely the surjectivity needed for each contraction to
retain bicompactness and the label.

An explicit nonprojective attachment to the singular elliptic input
illustrates the distinction from tangent detection. Its 71-dimensional
algebra has an open nonrigid brick B, an infinite open wide category
Filt(B), and a rigid receiving Hom--Ext partner. Nevertheless the
theorem excludes every bicompact completion retaining B on either side.
These are partial results for Asai; no full campaign node is settled.

## Formal ratios visible to an open partner

Use the setup of the
[finite graph-algebra theorem](2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md),
including its [extension to open modules](2026-09-23-101640-projective-source-reflections-preserve-boundary-exclusions.md).
Thus B=P_1/K is generated at a loopless source with dim B_1=1,
V=rad B, C deletes that source, and U is any open module satisfying

    Hom_A(B,U)=Ext_A^1(B,U)=0.

Write L=U|_C, W=Hom_C(V,L), H=Hom_C(K,L), w=dim W and h=dim H.
For the exact equivalence Phi:fl Lambda -> Filt(B), normalize the
source fibre to the underlying vector space N. The natural Hom
embedding has graph matrix Gamma=column(I_w,X), where the entry span
I of X is a nilpotent k-algebra satisfying

    dim I<=hw,       I^(hw+1)=0.

Put D=k+I, a finite-dimensional local subalgebra of Lambda.

Let j!=1 be a vertex with dim B_j=1, and let p:1->j be a path acting
nontrivially on B. The map p on every Phi(N) is invertible: it is
invertible on every factor of a B-filtration. For any path, or linear
combination of paths, q:1->j, define lambda_q in Lambda by

    q_N(n)=p_N(n lambda_q).                               (1)

This is a natural operation on the source fibre. Such operations are
right multiplication by elements of Lambda, as seen on the regular
modules of its finite radical quotients and then by inverse limit.
Its residue is B(q)/B(p).

**Ratio assertion.** If some f in W has f_j nonzero, then every
lambda_q in (1) belongs to the same algebra D. Consequently

    (lambda_q-B(q)/B(p))^(hw+1)=0.                       (2)

Choose a constant combination of columns of Gamma with residue f,
and a linear functional ell:L_j->k with ell(f_j) nonzero. Evaluating
this column at p and q, then applying ell, gives coefficients
d_p,d_q in D. Indeed evaluation is a constant linear map on
J=Hom_C(rad P_1,L), in which the graph is embedded. The residue of
d_p is nonzero, so d_p is a unit of D.

For clarity, a coefficient d on the dual fibre acts by
phi |-> (n |-> phi(n d)). Equation (1) therefore gives

    d_q=lambda_q d_p,       lambda_q=d_q d_p^(-1).

No coefficients are commuted here. The equality can be checked on
every finite radical quotient; separatedness gives it in Lambda.
This proves membership in D and (2). In particular, if Lambda has
no nonzero nilpotents, all ratios visible at j are scalar constants.
A nonnilpotent term such as s^2 is detected even when its radical-
linear part is zero.

## Restriction to a finite module category

The following elementary restriction fact will be used repeatedly.
Let Delta:mod C'->mod A be a k-linear exact fully faithful functor
between finite-dimensional algebra module categories. Suppose its image
is closed under the torsion decompositions of a bicompact pair (T,F).
Then the restricted pair is bicompact, and any canonical label belonging
to the image retains its boundary.

Both finite adjoints L and R of Delta exist. For the right adjoint,
write the right-exact functor Delta as tensoring with its value on
the regular module. Apply the same argument to its dual opposite
functor for the left adjoint. If T=T_A(M), F=F_A(N), adjunction gives

    F intersect mod C' = (L M)^perp,
    T intersect mod C' = ^perp(R N).                     (3)

Here intersections are interpreted through Delta. Closure of torsion
decompositions makes these a torsion pair; (3) supplies finite
generators for its torsion and torsion-free halves. Thus it is bicompact.

For lower labels use the minimal-coextending conditions in the
[quotient-label proof](2026-09-23-040809-canonical-labels-under-quotients-and-corners.md).
A proper C'-subobject maps to a proper A-subobject. An exact sequence
in mod C' is nonsplit over A exactly when it is nonsplit over C',
by fullness. Hence all three conditions restrict. The upper assertion
is dual. No assumption that every ambient subobject belongs to the
image is used.

## Reduction to a faithful triangular action

We prove the theorem for lower labels; k-duality will give the upper
case. Work with a basic algebra. A uniserial B with distinct composition
factors is thin on its support: every nonzero vertex space is k.
Order those vertices 1,...,n so that there are arrows

    a_i:i->i+1,       i=1,...,n-1,

acting nontrivially on B. Rescale them to act as identities.
Such arrows exist along the consecutive factors of its radical series.

Let J be the common annihilator in A of all objects in Filt(B).
Pass to A/J. The
[quotient transport](2026-09-23-040809-canonical-labels-under-quotients-and-corners.md)
preserves bicompactness and B as a lower label. The B-filtered category,
including its exact structure, is unchanged: by definition every old
B-filtered object is annihilated by J. Vertices outside B disappear.

Each vertex-fibre functor on fl Lambda is an exact rank-one functor.
On a finite radical quotient it is represented by a free module of
rank one; compatible bases lift through the radical quotients. Choose
the first fibre as the underlying N and normalize all other fibres
using a_1,...,a_(n-1). The action now gives an injective map

    A/J -> Mat_n(Lambda),                                (4)

with the a_i represented by the corresponding matrix units. Injectivity
is exactly the definition of J and separatedness of Lambda.

The corner at any diagonal position has image k. Its radical is
nilpotent, so all its elements map to zero under the hypothesis on
Lambda; its residue is k. There are no nonzero backward blocks either.
For x:i->j with i>j, multiply on the left by the spine path j->i.
The resulting radical element in the j-th diagonal corner is zero;
in (4) its coefficient is the same as that of x. Hence x=0.
We have therefore reduced to an upper triangular algebra on 1,...,n,
with 1 a loopless source and B=P_1/K. In what follows rename A/J as A.

## A constant prefix and the receiving upper label

Normalize the spine path p_j:1->j to coefficient 1 in (4). Call j
constant when every coefficient of e_1 A e_j is scalar. By injectivity
this means dim e_1 A e_j=1. The constant vertices form a prefix:
right multiplication by the next spine arrow preserves every
coefficient, so a nonconstant coefficient remains nonconstant later.

If all vertices are constant, P_1 and B have the same dimension vector,
so P_1=B. Its filtered category is semisimple, forcing Lambda=k.
Otherwise let j>=2 be the first nonconstant vertex.

Every morphism into a constant vertex t has scalar coefficient.
Indeed multiply it on the left by p_i from vertex 1 to its source i.
Thus, for i<=t, e_i A e_t is exactly the span of the spine path i->t.
The constant prefix is the linearly oriented path algebra. In particular,
the only incoming arrow at t>=2 in the ordinary quiver is a_(t-1).

Let (T,F) be the hypothetical bicompact pair with lower label B.
Its proper radical V is in F. Some canonical upper label U receives
a nonzero map f:V->U: since F is generated under submodules and
extensions by its finite upper semibrick, a nonzero F-object has
a nonzero map to one member of that semibrick. This last assertion
also follows by composing with the last nonzero factor in a filtration
by submodules of finite sums of the upper labels.

Such U is open and Hom--Ext perpendicular to B. At vertex j there
is a nonconstant ratio lambda_q. The ratio assertion, with I=0,
forces f_j=0. As V is the uniserial suffix on 2,...,n, its nonzero
image is a prefix quotient on 2,...,t for some 2<=t<j. The socle
of that image is the ordinary simple S_t. The image is a submodule
of U, so S_t belongs to F. In particular j=2 is already impossible.

## Contracting one arrow preserves the obstruction

For every Y in T, Hom(Y,S_t)=0. Since a=a_(t-1) is the only incoming
arrow at t, this says that Y(a):Y_(t-1)->Y_t is surjective.

Let W_a be the full subcategory where a is invertible. It is wide
and is equivalent to a finite module category: contract the adjacent
vertices t-1,t, delete a, and substitute a=1 in the relations. The
quiver remains acyclic, so the resulting algebra C' is finite-dimensional.
There are no other arrows between the contracted vertices, by the
constant-prefix calculation. Normalizing the invertible arrow gives
the exact fully faithful inclusion Delta:mod C'->mod A.

If X belongs to W_a, the arrow on its torsion submodule tX is
injective because the arrow on X is injective, and surjective because
tX belongs to T. Thus it is invertible on tX and on X/tX as well.
The restriction result applies. It produces a bicompact pair over C'
with the contracted B still a canonical lower label.

This B has n-1 distinct composition factors and remains uniserial.
Its filtered category has the same complete model Lambda: all
B-filtered modules have a invertible, and the exact equivalence
identifies their filtrations. Induction on n now proves Lambda=k.
The length-one case follows already from the diagonal-corner argument.
Applying the proof to DB over A^op uses Lambda^op and proves the
upper-label assertion. Finally Ext_A^1(B,B)=0 because Filt(B) is
extension-closed and is now semisimple.

## A nonprojective attachment with a genuine rigid partner

Work over C and let C_0 be the 36-dimensional algebra A^± from the
[singular elliptic input](2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md).
Keep its vertices 1,2,3 and arrows e_i,s_i,t_i,u_i,v_i,z_i:i->i+1.
Thus it includes the relation z_1 s_2-s_1 z_2=0 as well as the
eight elliptic and six localization relations. Write B_0 for its
thin augmentation brick. Its complete model Lambda is an infinite
domain; the degree-one element s has nonzero, nonnilpotent square.

Add a source 0 with arrows a:0->1 and b:0->2 and one relation

    b e_2=a s_1 s_2.                                    (5)

Let A denote this four-vertex algebra. Its attaching right C_0-module is

    M=coker(P_3 --(-s_1 s_2,e_2)--> P_1 direct-sum P_2).

The map is injective and radical, so M is nonprojective. It has
dimension vector (1,7,26). With Q=coker(P_3 --e_2--> P_2), there is
an exact sequence 0->P_1->M->Q->0. Therefore

    dim A=71,       dimvec P_0=(1,1,7,26).

Let B have dimension vector (1,1,1,1), a=e_1=e_2=1, and all other
arrows zero. The open locus where a,e_1,e_2 are invertible is exactly
Filt_A(B). Normalize these arrows to identity; (5) gives b=s^2,
and the old relations identify this locus with finite modules over
the elliptic ring. The earlier finite-simple theorem gives their
augmentation filtrations. Hence the complete model is unchanged,
Filt(B) is infinite and not functorially finite, and B is open.
The first-order equation for b has zero right side, so b has no
independent tangent direction; Ext_A^1(B,B)=C^4.

Define U of dimension vector (1,1,1,5) by a=b=1, by setting all
six arrows from 1 to 2 and e_2 to zero, and by taking s_2,t_2,u_2,
v_2,z_2 to be the five coordinate inclusions. These matrices satisfy
every relation. Its old tail is S_1 direct-sum Q, and

    U=P_0/(a rad P_1).

To check rigidity and perpendicularity directly, put K_0=ker(P_1->B_0)
and R_0=rad P_1. Both Hom(K_0,Q) and Hom(R_0,Q) vanish. At vertex 2
the relations t_1 s_2-s_1 u_2 and v_1 s_2-u_1 u_2 force respectively
the t,s and v,u coefficients of a map to Q to vanish, because the
five coordinate inclusions are independent. The additional relation
z_1 s_2-s_1 z_2 forces the z coefficient to vanish. For R_0 the
commutation with e_1 also forces its e coefficient to vanish.
The modules are generated by these vertex-2 elements.

For K=ker(P_0->B), the exact sequence 0->K_0->K->Q->0 gives
Hom(K,Q)=k, while Hom(K,S_1)=0. Restriction from P_0 to K for the
displayed U is nonzero on b and is therefore an isomorphism onto
Hom(K,U)=k. Its cover calculation proves

    End(B)=End(U)=C,
    Hom(B,U)=Ext^1(B,U)=Ext^1(U,U)=0,
    dim Hom(rad B,U)=1.                                 (6)

Here rigidity of U also follows from Hom(R_0,S_1 direct-sum Q)=0.
Both bricks are generated at 0 with one-dimensional source, giving
their endomorphism assertions. The unique receiving map in (6)
factors through S_1. Every map K->rad B has image in the later tail,
so all its precompositions with Hom(rad B,U) vanish. Thus the
previous first-order detector does not exclude this actual partner.

The theorem nevertheless excludes B from either canonical boundary:
it is uniserial with four distinct factors and has infinite reduced
complete model. More explicitly, p=a e_1 and q=b have ratio s^2.
Every receiving open partner must vanish on the component of rad B
at vertex 2, forcing S_1 into F. Contracting a gives a 42-dimensional
algebra on 1,2,3 with an extra arrow w:1->2 and relation
w e_2=s_1 s_2. Its augmentation brick again has an infinite complete
model, and every nonzero map from its cover kernel to its radical
is epic. The original graph obstruction applies at that stage.

The [finite QPA record](../../../results/brick-semibrick-bicompact/nonprojective-elliptic-attachment.md)
checks the dimensions, nonprojectivity, (6), the four self-extensions,
and the contracted cover over Q. It is independent confirmation of
those finite calculations, not a test of all possible completions.

## Canonical implications

Claim 130 acquires the full formal-ratio conclusion. Claim 133 records
the multiplicity-free uniserial theorem. The nonprojective attachment
is an illustration and a closed construction, not a separate catalog
claim or a counterexample to Asai. It shows why a genuine rigid
Hom--Ext partner alone is insufficient to complete the boundaries.
Nonuniserial labels, repeated composition factors, and models with
nonzero nilpotents remain outside the new theorem.
