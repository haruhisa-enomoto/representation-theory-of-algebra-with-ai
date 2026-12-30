# Projective-injective prefixes and a branching bypass

Date: 2026-09-23T11:34:13+09:00
Agent: /root
Status: proved/agent; the finite input checks have their stated Q-scope

## A prefix can be removed without choosing a branch

Let H and C be finite-dimensional bound-quiver algebras over any field k.
Assume H has distinct vertices s,t, with s a source, t a sink, and

    E=e_s H is isomorphic to D(H e_t).

Thus E is projective-injective, with simple top S_s and simple socle S_t.
Choose any vertex z of C. Form A by identifying t with z, keeping all
the arrows and relations of both algebras. No further mixed relation is
imposed. This is finite-dimensional: every path crossing from H to C
factors through t=z, and no path returns to the interior of H.

There is an exact fully faithful functor

    Delta:mod C -> mod A

whose C-part is N and whose H-part is N_z tensor_k E. At t, E_t=k,
so the two parts have their prescribed common component N_z. In row-vector
notation the component at i in H is N_z tensor_k e_s H e_i.

**Theorem.** If Delta(B) is a lower, respectively upper, canonical label
of a bicompact torsion pair over A, then B is a canonical label on that
same boundary of a bicompact torsion pair over C. Also
Filt_A(Delta(B)) is exactly equivalent to Filt_C(B).

In particular, attaching such a prefix cannot repair an excluded label.
This allows arbitrarily complicated branching inside H. Incidence
algebras of every finite poset with a least and a greatest element
satisfy the hypothesis: their constant module is both P_s and I_t.
No assertion about all torsion pairs or all labels of A is made.

## The finite category where the full path is invertible

The space e_s H e_t is one-dimensional. Fix a nonzero path p:s->t,
rescaling its class if needed. Multiplication gives perfect pairings

    V_i=e_s H e_i,     W_i=e_i H e_t,
    V_i x W_i -> k p.                                    (1)

Indeed the isomorphism E=D(H e_t) can be normalized to send p to
the functional taking e_t to 1. Its components identify (1) with
the evaluation pairings. Choose dual bases v_(i,r),w_(i,r), so
v_(i,r) w_(i,q)=delta_(r,q) p.

Let W_p be the full subcategory of mod A where X(p):X_s->X_t
is an isomorphism. It is wide, since invertibility is preserved
under kernels, cokernels and extensions. Put

    H_0=H/H(e_s+e_t)H.

There is an exact equivalence

    W_p = mod C x mod H_0.                               (2)

Here and below this equality denotes the explicit category equivalence,
not equality of the original bound-quiver algebras.

For X in W_p, define maps from Delta(X|C) into X and back. At each
H-vertex i they are

    alpha_i(n tensor v)=(n X(p)^(-1)) v,
    beta_i(x)=sum_r (x w_(i,r)) tensor v_(i,r).           (3)

At every C-vertex both maps are identities. Equation (1) gives
beta alpha=1. The duality of the pairings with respect to multiplication
by each H-arrow proves that beta is a module map; alpha is the path
evaluation map. They agree with the identity at t, so they respect
all C-arrows too. Thus

    X=Delta(X|C) direct-sum K,

where K_s=K_t=0 and K has zero C-part. It is an H_0-module.
There are no morphisms between the two summands in either direction:
the prefix of Delta(N) is generated at s, and its H-socle is supported
at t. Alternatively the two assertions follow directly from (3).
This proves (2), naturally in X. It also proves that Delta(mod C)
is extension-closed and establishes the filtered-category assertion
in the theorem.

## The canonical-label condition makes restriction legitimate

Left multiplication by p gives a monomorphism of right A-projectives
P_z->P_s. Its old C-part is the evident isomorphism onto the paths
from s passing through t. Put

    Q=coker(P_z --p--> P_s).

It is supported in H without t and is E/S_t there. For every N in
mod C, with r=dim_k N_z, there is an exact sequence

    0 -> N -> Delta(N) -> Q^r -> 0,                    (4)

where N is inflated with zero prefix components.

Suppose first r>0 for the brick B in the theorem. If Delta(B) is a
lower label, it belongs to T, and quotient closure applied to (4)
puts Q in T. If it is an upper label, its nonzero proper quotient
Q^r belongs to T by the minimal-extending property, giving the same
conclusion. In either case, for every F in the torsion-free half,

    Hom_A(Q,F)=0,

so F(p):F_s->F_z is injective. This follows by applying Hom(-,F)
to the projective presentation of Q.

For X in W_p, take its torsion sequence 0->tX->X->fX->0. The path
on tX is injective because it is a restriction of X(p). The path on
fX is injective by the preceding paragraph. The two exact rows at
s and z then force the path on tX to be surjective, and hence the
path on fX to be an isomorphism as well. Thus W_p is closed under
these torsion decompositions.

The [finite-category restriction lemma](2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
applies to (2). Its finite left and right adjoints preserve compactness
and cocompactness on restriction; the minimal-extending and coextending
conditions retain the label. Torsion pairs in a product split into
their two factors. The C-factor consequently gives the required pair
retaining B. If r=0, Delta(B) is already supported on the quotient C,
so ordinary quotient restriction gives the assertion directly.

The theorem is independent of reduced complete models and of the
uniserial hypothesis in Claim 133. It is also different from the
projective-source reflection: no choice of reflection order inside
the branching prefix is needed.

## A useful conditional path test

More generally, let p be any path in a finite-dimensional algebra for
which W_p has a finite module-category model. It is enough for
restriction of a bicompact pair to W_p that either

    p is surjective on every T-object, or
    p is injective on every F-object.                    (5)

The same two exact rows prove this. Surjectivity of a path is preserved
under quotients and extensions; injectivity is preserved under submodules
and extensions. Thus it is enough to check the first condition on finite
torsion generators, or the second on finite torsion-free generators.
A canonical label on which p is invertible survives the restriction.
This test has no assertion when both conditions fail.

## Adding a bypass defeats the automatic prefix hypothesis

Here is a concrete construction left outside the unconditional theorem.
Work over C. Start with the 36-dimensional singular elliptic encoding
[A^±](2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md),
renaming its vertices z,x,y and retaining its arrow names
e_1,s_1,t_1,u_1,v_1,z_1:z->x and e_2,s_2,t_2,u_2,v_2,z_2:x->y.
Adjoin the incidence prefix with layers

    o -> {u1,u2} -> {v1,v2} -> z.

Its arrows are a_i:o->u_i, b_ij:u_i->v_j, c_j:v_j->z.
Impose a_1 b_1j=a_2 b_2j for j=1,2 and
b_i1 c_1=b_i2 c_2 for i=1,2. Write p=a_1 b_11 c_1 for the
common path o->z. Without further arrows the algebra has dimension 189
and the prefix theorem closes every completion of its extended
augmentation brick.

Now add d:o->x and the mixed relation

    d e_2=p s_1 s_2.                                    (6)

Call this algebra A_b. It has dimension 195. Its thin brick B has
all prefix arrows and e_1,e_2 equal to 1, and all other arrows zero.
The locus where these identity arrows are invertible is exactly
Filt(B): normalize the prefix and old e-arrows, after which d=s^2
and the old elliptic relations remain. The complete model is the
same infinite domain Lambda as before. Filt(B) is open and not
functorially finite, and Ext^1(B,B)=C^4. The prefix hypotheses fail
because of the mixed relation (6), not merely because the prefix branches.

The category W_p for A_b nevertheless has a finite model. Apply the
splitting (3) to its prefix. The old part together with d becomes
the 42-dimensional algebra C' of the
[previous contraction](2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md):
it has an extra arrow w:z->x and relation w e_2=s_1 s_2.
The other factor H_0 is the four-vertex, four-arrow bipartite path
algebra u_i->v_j, of dimension 8. Thus

    W_p is equivalent to mod(C' x H_0).                 (7)

The basic model in (7) has dimension 50. The retained augmentation
brick lies wholly in C' and has already been excluded on both
canonical boundaries by Claim 130. Therefore any bicompact completion
of B over A_b must violate both conditions (5).

## A compatible pair whose entire lower class is excluded

Define U with dimension vector (1,1,1,1,1,1,1,5), in the order
o,u1,u2,v1,v2,z,x,y. Its prefix arrows and d are identities, all
six z->x arrows and e_2 are zero, and s_2,t_2,u_2,v_2,z_2 are
the five coordinate inclusions. Let J_j have one-dimensional spaces
at u1,u2,v_j and the two arrows into v_j equal to 1, all other
spaces being zero. Then

    D_1={B,S_u1,S_u2},       U_1={U,J_1,J_2}             (8)

are semibricks with Hom(D_1,U_1)=Ext^1(D_1,U_1)=0. Every member
except B is rigid. The old two-vertex tail V_0, with dimensions
one at x,y and e_2=1, has

    Hom(D_1,V_0)=Hom(V_0,U_1)=0.

Thus (8) is not a complete torsion pair.

There is a stronger exclusion than this finite witness. The path p
is surjective on every member of D_1, hence on T(D_1). If that compact
torsion class were bicompact, (5) and (7) would give a bicompact class
over C' retaining its augmentation brick as a lower label, a
contradiction. Here B is a canonical lower label of T(D_1) because
D_1 is a semibrick: proper submodules of B are in D_1^perp, and
any map from a member of D_1 to a nonsplit extension of B by an
object of D_1^perp would either split the extension or factor through
that perpendicular object. These are the minimal-coextending conditions.
Consequently no finite upper completion of this entire lower class
exists, regardless of the proposed upper dimensions.

## A second lower class and its remaining condition

The lower semibrick D_2={B,S_z} fails the first condition in (5).
Let T_2=T(D_2), F_2=D_2^perp. For A_b put Q=coker(P_z --p--> P_o).
It has dimensions (1,1,1,1,1,0,1,5). It is a rigid brick and lies
in F_2, with Ext^1(D_2,Q)=0, but p_Q is not injective. Hence the
second condition in (5) fails too.

This Q is not an upper canonical label of T_2. It has a proper
quotient L supported at o,x, both of dimension one, with d=1.
The old arrow e_1 is surjective on both lower generators and therefore
on T_2, whereas e_1 on L is the nonsurjective map 0->k. Thus L is
not in T_2. In fact L belongs to F_2, and

    dim Ext^1(B,L)=5.                                   (9)

The presence of L gives an exact necessary condition for a bicompact
completion of this particular T_2. Some canonical upper label U'
must receive L. Every nonzero map L->U' is monic: the only nonzero
proper quotient of L is S_o, and S_o belongs to T_2 as a quotient
of B. An image S_o cannot lie in the torsion-free module U'. Such
a U' must therefore contain L as a submodule, have an open orbit,
and satisfy Hom(D_2,U')=Ext^1(D_2,U')=0. Equation (9) shows that
L itself is not this upper label. Existence of a finite compatible
collection of such labels remains unproved. No bicompact pair for
T_2 is asserted.

The [QPA record](../../../results/brick-semibrick-bicompact/branching-bypass-input.md)
checks the stated finite dimensions, all cross Hom--Ext spaces in (8),
its missed module V_0, and Q,L and (9), over Q. The complete-model
assertions use the separate proof over C. The all-dimensional exclusion
of T(D_1) uses (5)--(7), not a finite module search.
For these fixed rational matrices, finite projective resolutions and
flat scalar extension preserve the displayed Hom and Ext dimensions
over C. No positive-characteristic assertion is inferred from the run.

## Canonical implications

Claim 134 records the projective-injective prefix theorem and its finite
product category. The incidence-prefix construction is closed in every
finite shape, even when there is no bivalent interior vertex. The
branching bypass changes the hypothesis and is not closed in full here.
Its first proposed compact lower class is excluded; T_2 is an explicit
remaining test with the necessary monic upper-label condition above.
All eight full campaign nodes remain unresolved.
