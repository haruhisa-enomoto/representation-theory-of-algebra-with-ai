# Lower companions must cross the bypass prefix

Date: 2026-09-23T12:38:23+09:00
Agent: /root
Status: proved/agent

## Result

Work over C with the 195-dimensional algebra A_b and thin brick B
defined in the [branching bypass note](2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md).
Separate its vertices into the prefix

    P={o,u1,u2,v1,v2,z}

and the six-arrow tail {x,y}. In any hypothetical bicompact torsion
pair having B as a canonical lower label:

1. No other canonical lower label can be supported entirely on {x,y}.
2. The other canonical lower labels cannot all be supported entirely on P.

Consequently at least one additional lower label must have nonzero
components in both sets of vertices. It is necessarily not an ordinary
simple. This strengthens the exclusion of the 64 ordinary-simple
supplements and of the single tail-injective companion. It does not
exclude these crossing labels or settle Asai's full conjecture.

## Rigid bricks in the six-arrow tail

Let H be the hereditary algebra with six arrows x->y. Write a tail
dimension vector as (a,b), and let R=B|_{x,y}, with vector (1,1).
Its e_2 arrow is 1 and its other arrows are zero.

Suppose E is a brick supported on the tail that is another canonical
lower label. Claim 99 makes its ambient orbit open. The representation
variety in this dimension vector is exactly the affine representation
variety for H: all prefix spaces are zero, so every other relation
vanishes. Hence E is rigid and

    a^2+b^2-6ab=1.                                      (1)

Also Hom_H(E,R)=Hom_A(E,B)=0. The hereditary Euler form gives

    dim Hom_H(E,R)-dim Ext_H^1(E,R)=b-5a.                (2)

If a=0, (1) gives b=1, contradicting (2). If 0<a<=b, (1) forces
b>5a: the quadratic is negative throughout a<=b<=5a. Equation (2)
again contradicts Hom(E,R)=0. Thus

    a>b>=0,       dim Ext_A^1(E,B)=5a-b.                 (3)

The equality of ambient and tail Ext holds because the projectives
P_x,P_y are the tail projectives. In particular pd_A E<=1.

## Its perpendicular is a single rigid-brick category

We prove directly that

    {N in mod H:Hom(E,N)=Ext^1(E,N)=0}=add V,
    dim V=(6a-b,a),     End(V)=C,     Ext^1(V,V)=0.       (4)

The elementary reflection needed here acts on representations for
which the combined map N_x->N_y^6 is injective. It replaces N_x by
its cokernel and reverses the arrows. Relabeling the two vertices,
the new dimension vector is (b,6b-a). Its inverse replaces a
surjective combined map N_source^6->N_sink by its kernel. The two
constructions are inverse exact equivalences between these two full
subcategories. Kernels and cokernels in their defining diagrams show
exactness. The subcategories are extension-closed, so these equivalences
preserve the ambient Hom and Ext^1 spaces too.

An indecomposable module other than S_x has injective combined outgoing
map: its kernel would be an injective direct summand supported at x.
Dually, an indecomposable other than S_y has surjective combined incoming
map, since the cokernel would give a projective direct summand at y.

If b>0, equation (1) gives

    6b-a=(b^2-1)/a,      0<=6b-a<b.

Reflection therefore reduces E to a smaller rigid brick with its first
coordinate greater than its second. Repetition terminates at S_x,
of dimension (1,0). For that base case, the standard projective
presentation of S_x identifies its Hom--Ext perpendicular with modules
whose combined map N_x->N_y^6 is an isomorphism. They are precisely
the direct sums of the tail injective J of vector (6,1).

To lift this conclusion inductively, every N in E's perpendicular
has Hom(S_x,N)=0, because E has an epimorphism to S_x. Thus reflection
applies to N as well. If the reflected E has dimensions (b,6b-a),
induction gives its perpendicular brick dimensions (a,b). That brick
has surjective combined incoming map, so it can be reflected back.
Its inverse image has dimensions (6a-b,a). This proves (4), including
brickness and rigidity, which the exact equivalences preserve.

Every individual arrow of V is surjective. Indeed, its rigid brick
orbit is open dense in the affine variety with dimensions (6a-b,a).
The locus where a specified arrow is surjective is nonempty and open,
so the orbit meets it. Rank is constant on the orbit. In particular

    V(e_2) is onto,       dim ker V(e_2)=5a-b.           (5)

## Perpendicular transport exposes free bypass parameters

Apply [Claim 136](2026-09-23-122910-exceptional-perpendicular-transport-and-the-tail-injective.md)
with E as the rigid lower label to remove. Its Hom--Ext perpendicular
over A_b has a finite model by exactly the explicit construction in
that proof. To spell out the varying quantities, replace every tail
by W tensor V, put

    m=dim Hom_H(rad P_z^old,V),

and choose a right inverse sigma for V(e_2). The old six z-to-x
arrows subject to their relations give m arrows z->w. Replacing
d by d-(p s_1 s_2)sigma leaves a free map into ker V(e_2), hence

    e=5a-b free arrows o->w.

The prefix and its incidence relations are unchanged. There are no
other relations involving these arrows. This is a finite acyclic
algebra model Gamma_E, so the transport theorem applies without
an unproved finiteness assumption.

By (3) the universal extension of B has tail dimensions

    (1,1)+(5a-b)(a,b)=(a-b)(6a-b,a),

where (1) gives the last equality. Therefore the transported brick
B^+ has six prefix dimensions equal to one and new sink dimension

    r=a-b>0.

Its orbit has dimension r^2+5. Varying just the e free bypass arrows
gives an affine family of dimension er through it. If a>=2, then

    er-(r^2+5)=4a(a-b)-5>0.                             (6)

Thus its orbit cannot be open. The transport theorem would make it a
canonical label of a bicompact pair, contradicting Claim 99.

The remaining case is a=1,b=0, namely E=S_x. Here V=J, r=1 and
e=5. Since J is the tail injective at y,

    m=dim Hom_H(rad P_z^old,J)=dim (rad P_z^old)_y=21.

The last path dimension follows from the old encoding's fifteen
independent quadratic relations on its thirty-six length-two paths.
Varying all m+e=26 arrows into the new sink gives an affine space
of dimension 26, while the orbit has dimension six. This is again
impossible. Every possible tail-supported lower companion is excluded.

## Prefix-only companions do not suffice

Suppose all other lower labels D_i are supported on P. The restriction
of B to P is the entrance projective E_0 of the incidence prefix,
and B maps onto E_0. For any prefix-supported module D_i,

    Hom_A(B,D_i)=Hom_A(E_0,D_i)=(D_i)_o.

Consequently (D_i)_o=0 by Hom-orthogonality. Of course (D_i)_x=0
as well. Recall the 37-dimensional family

    X_lambda=ker(I_x --phi_(q_x(lambda))--> S_o)

from the [upper-label family proof](2026-09-23-114948-infinite-upper-labels-for-the-branching-bypass.md).
Applying Hom(D_i,-) to this exact sequence gives

    Hom(D_i,X_lambda)=Ext^1(D_i,X_lambda)=0,

because Hom(D_i,I_x)=D((D_i)_x)=0, Hom(D_i,S_o)=D((D_i)_o)=0,
and I_x is injective. The same vanishings from B were already proved.
Moreover X_lambda has simple socle S_x and

    X_lambda/S_x=E_0^6 in T(B).

Claim 135 makes every X_lambda an upper canonical label for the
torsion class generated by B and these D_i. There are infinitely many
pairwise nonisomorphic such labels. The class is compact and cannot
be cocompact. This proves the second assertion and the stated support
requirement for any remaining completion.

## Canonical implications

This is an application of Claims 99, 135 and 136, rather than a new
catalog mechanism. For this A_b and B, all tail-supported canonical
lower companions are excluded, without a dimension bound. Arbitrary
prefix-supported companions also cannot complete B. The surviving
test needs a canonical lower label that crosses between P and {x,y}.

The proof does not assert that such labels exist, have finite upper
completions, or yield a counterexample. The full campaign remains active
and unresolved. No new durable computation is used.
