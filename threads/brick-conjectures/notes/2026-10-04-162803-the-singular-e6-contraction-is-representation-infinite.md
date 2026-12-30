# The singular E₆ contraction is representation-infinite

Date: 2026-10-04T16:28:03+09:00
Agent: /root/brick_nogap_search (explicit family and proof); Codex /root (independent unfolded configuration and integration)
Status: proved/agent; not independently audited or owner-checked

The nineteen-dimensional algebra used in the
[faithful rigid brick construction](../../brick-semibrick-bicompact/notes/2026-09-05-125216-faithful-brick-finite-singular-contraction.md)
is representation-infinite over every algebraically closed field. Thus its
faithful rigid brick of dimension eleven does not give an example within
Mousavand's representation-finite no-gap question. The prior proof of
brick-finiteness is not re-audited here.

## A family of indecomposables

Use the existing algebra with right modules, vertices0,...,5, arrows

    a:0->2, c:0->4, u:1->0, b:2->0, v:3->2, d:4->0, w:5->4

and traversal-order relations ab+cd=ba=bc=da=dc=0.
For any field k and any lambda in k, define M(lambda) with dimensions
(3,1,2,1,2,1), of total dimension10, as follows. At0 use basis x,y,t;
at2 and4 use the ordered basis e,f; at1,3,5 use one basis vector.
The arrow actions are

    a: x->e, y->f, t->0;        c: x->-e, y->-f, t->0;
    b: e->0, f->t;              d: e->0, f->t;
    u: 1->y;                   v: 1->e+f;
    w: 1->e+lambda f.

The two paths ab and cd act oppositely on y and kill x,t.
All four remaining displayed zero paths act zero. Thus these are
A-modules, uniformly in lambda and the characteristic.

Every endomorphism preserves kt=ker a=ker c and induces a matrix F
on the quotient M_0/kt=span(x,y). The arrows a,c identify this same
matrix with the endomorphisms at2 and4. The arrows b,d force F to
preserve kx, since kx is the kernel of their common functional.
The arrow u forces F to preserve ky, and v forces it to preserve
k(x+y). Therefore F is scalar, say s times the identity. The scalar
on kt is also s, because b is nonzero. The scalar on each of the
one-dimensional spaces at1,3,5 is s as well.

After subtracting s times the identity, the only possible map is a
linear map span(x,y)->kt at vertex0. The arrow u forces it to kill y.
Conversely the map h:x->t, y->0, t->0 at0, with zero maps elsewhere,
is an endomorphism. Thus

    End_A(M(lambda)) = k id + k h,      h^2=0.

This holds for every lambda. The endomorphism ring is local, hence
every M(lambda) is indecomposable.

An isomorphism M(lambda)->M(mu) must induce an invertible matrix F
on the quotient at0 preserving the three fixed labelled lines
kx,ky,k(x+y). Hence F is a nonzero scalar. The arrow w then forces
the labelled line k(x+lambda y) to equal k(x+mu y). Comparing the
first and second coordinates gives lambda=mu. Thus distinct
parameters give nonisomorphic indecomposables. This proof also
covers lambda=0 and lambda=1, although it is sufficient to omit
these two parameters and view four distinct lines.

Every algebraically closed field is infinite. The displayed pairwise
nonisomorphic family therefore establishes representation-infinite type
in arbitrary characteristic. This is a symbolic family proof, not an
inference from a bounded census. The aborted AR diagnostic supplies no
representation-finiteness evidence.

## Canonical implications

The existing singular contraction can illustrate the difference between
brick-finiteness and representation-finiteness, but it is excluded as a
candidate for the finite-type no-gap question. No claim about all its
brick dimensions is made here.
