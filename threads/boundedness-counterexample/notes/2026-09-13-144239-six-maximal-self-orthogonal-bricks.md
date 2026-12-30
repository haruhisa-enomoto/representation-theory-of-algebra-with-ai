# Six maximal self-orthogonal bricks and an Euler obstruction to shifted partners

Date: 2026-09-13T14:42:39+09:00
Agent: /root
Status: proved/agent

## The algebra and conclusions

Let k be any field. Let H be the algebra with vertices 0,1,2, arrows
a_0,a_1,a_2:0→1 and b_0,b_1,b_2:1→2, and relations

    a_0 b_2−a_1 b_0 = a_0 b_2−a_1 b_2 = 0,
    a_0 b_1−a_2 b_0 = a_0 b_1−a_2 b_1 = 0.

Modules are finite right modules and paths are traversed left to right.
In characteristic two this is exactly the 14-dimensional algebra in the
[projective-framing note](2026-09-13-142059-projective-framing-rank-obstruction.md).
Outside characteristic two the minus signs specify the field extension
of the construction used here.

There are exactly six indecomposable modules of dimension vector (1,1,1).
Write them as M_1,...,M_6. Four have arrow scalars

    a=(1,ε,δ),  b=(1,δ,ε),  ε,δ∈{0,1},

and the other two have a=b=(0,1,0) and a=b=(0,0,1).

The following assertions hold over every field.

1. Each M_i is a self-orthogonal brick. They are pairwise Hom-orthogonal.
2. If N is indecomposable and M_i⊕N is self-orthogonal, then N≅M_i.
   Thus each M_i is maximal self-orthogonal, with one summand over a
   three-simple algebra.
3. Every self-orthogonal module of dimension vector (t,t,t), t>0, having
   no direct summand isomorphic to the endpoint simples S_0 or S_2,
   is M_i^t for exactly one i. In particular there is no indecomposable
   self-orthogonal module of dimension (t,t,t) for t>1.
4. Neither total one-sided orthogonal to M_i in D^b(mod H) contains a
   nonzero pretilting object. Here pretilting means that Hom(X,X[r])=0
   for every r≠0, without a generation assumption. Consequently, if N
   is an indecomposable module and M_i⊕N[r] is presilting, then r=0
   and N≅M_i.

Assertion 4 does not exclude presilting partners which are not shifts of
modules. It does not prove that M_i is maximal presilting in K^b(proj H).

## Euler form and the six thin modules

The three indecomposable projectives have dimension vectors
(1,3,5), (0,1,3), and (0,0,1). The minimal resolutions of the simple
modules have lengths 2,1,0: the four independent quadratic relations
give the four copies of the last projective in the resolution of S_0.
There are no paths of length three or relation overlaps. Thus H has
dimension 14 and global dimension two. Its Euler matrix is

    E = [ 1  −3   4 ]
        [ 0   1  −3 ]
        [ 0   0   1 ].

For column dimension vectors d,e, put χ(d,e)=d^T E e. This computes
the alternating sum of Ext dimensions, and also the Euler pairing on
K_0(D^b(mod H)). Put v=(1,1,1). For d=(a,b,c), write

    Q(d)=χ(d,d)=a²+b²+c²−3ab−3bc+4ac,
    p(d)=χ(v,d)=a−2b+2c,
    q(d)=χ(d,v)=2a−2b+c.

The load-bearing identity is

    p(d)q(d)−Q(d) = ((a−c)²+3(2b−a−c)²)/4 ≥ 0.       (1)

This is an identity of rational quadratic forms on integer dimension
vectors; the denominator is numerical, not division in k.

An indecomposable thin module has nonzero a and b: otherwise S_0 or S_2
splits off. For a_0≠0 the relations force b_0≠0, and vertex changes of
basis normalize both to one. The equations then give b_2=a_1,
b_1=a_2, a_1²=a_1, and a_2²=a_2. These are the four displayed modules.
For a_0=0, the equations force b_0=0 and exactly one of a_1,a_2 to be
nonzero. This gives the remaining two. Conversely, each displayed
module has connected nonzero support and endomorphism ring k.

For completeness, self-orthogonality can be checked over every field
without extrapolating from the GF(2) computation. A self-extension of a
thin module has six off-diagonal arrow entries. The four relations impose
their linearized equations on these entries. At a point with a_0=b_0=1,
the four-variable slice has two Jacobian blocks

    [ −1      1   ]
    [ −ε    1−ε   ],    ε∈{0,1},

up to row and column order. Their determinants are −1 and 1, respectively.
At a=b=(0,1,0), normalize a_1=b_1=1. On the remaining four variables
(a_0,a_2,b_0,b_2), the linearized equations are

    −db_0,  −db_2,  da_0,  da_0−da_2.

They are independent. The last point follows by interchanging indices
1 and 2 on both arrow families. Thus the relation Jacobian has rank four
at every point. The space of extension cocycles has dimension two, and
the vertex changes of splitting have dimension 3−dim End(M_i)=2.
Every self-extension splits. Since χ(v,v)=1=dim End(M_i) and global
dimension is two, Ext²(M_i,M_i)=0 as well.

A nonzero map between two such thin modules is nonzero at the middle
vertex. The arrow equations then force it to be nonzero at both other
vertices, so it is an isomorphism. This proves cross-Hom vanishing.

## Faithful evaluation and the composition bound

Let C be the full subcategory of mod H consisting of modules with no
S_0 or S_2 direct summand. Evaluation at vertex 1 is faithful on C.
Indeed, the three maps out of vertex 0 have zero common kernel: any
common kernel splits off as copies of S_0. The images of the three
maps into vertex 2 span that vertex space: a complement splits off as
copies of S_2. A module map which is zero at vertex 1 must therefore
be zero at vertices 0 and 2 as well.

The following elementary argument will also be useful for other faithful
evaluation functors. Let M,N be in C, assume End(M)=k and dim M_1=1,
and let N be indecomposable and not isomorphic to M. Write

    h=dim Hom(M,N),  l=dim Hom(N,M).

Then

    dim End(N) ≥ 1+hl.                                      (2)

To see this, composition of a map N→M and a map M→N gives a
noninvertible endomorphism of N; otherwise N would be a direct summand
of M. Every such composition lies in rad End(N), since End(N) is local.
On evaluation at vertex 1 these are outer products of vectors in N_1
and covectors on N_1. The natural map

    Hom_k(k,N_1) tensor_k Hom_k(N_1,k) → End_k(N_1)

is an isomorphism. Its restriction to the two evaluated Hom subspaces
is injective. The products therefore span an hl-dimensional subspace
of rad End(N). Adding the identity proves (2), with no splitting-field
assumption on End(N)/rad End(N).

## Maximality and balanced modules

Suppose M_i⊕N is self-orthogonal with N indecomposable and N≄M_i.
The endpoint simples cannot be N. Indeed,

    Hom(S_0,M_i)=0 but χ(S_0,M_i)=2,
    Hom(M_i,S_2)=0 but χ(M_i,S_2)=2.

Positive Ext therefore survives in the indicated direction. All other
indecomposable N belong to C. Self-orthogonality identifies h,l in (2)
with p(d),q(d) and identifies dim End(N) with Q(d). Equations (1) and
(2) give the contradiction

    1+p(d)q(d) ≤ Q(d) ≤ p(d)q(d).

This proves assertion 2 for arbitrary dimensions and projective
dimensions, not merely for the computed thin or balanced modules.

For assertion 3, let U∈C have dimension (t,t,t) and be self-orthogonal.
Faithful evaluation embeds End(U) as a unital subalgebra of Mat_t(k).
Its dimension is χ(tv,tv)=t², so the embedding is an isomorphism.
Krull–Schmidt then gives U≅N^t with End(N)=k and dimension vector
(1,1,1). The thin-module classification identifies N with one of the M_i.

## The derived boundary

Let X be a nonzero pretilting object in D^b(mod H), and let d∈Z³ be its
Grothendieck class. Its Euler self-pairing is

    Q(d)=dim Hom(X,X)>0.

If RHom(M_i,X)=0 then p(d)=0; if RHom(X,M_i)=0 then q(d)=0.
Either condition contradicts (1). This proves that neither total
one-sided orthogonal contains a nonzero pretilting object. The argument
also handles a hypothetical object of zero Grothendieck class.

Finally suppose M_i⊕N[r] is presilting with N a module. Then N is
self-orthogonal. For r>0, positive Hom vanishing from N[r] to M_i
includes every ordinary Ext degree from N to M_i, including degree zero.
Thus RHom(N,M_i)=0. For r<0 the reverse total orthogonality holds.
Both are impossible by the preceding paragraph, since a self-orthogonal
module is pretilting. For r=0, assertion 2 applies.

The same argument does not apply to an arbitrary presilting complex X:
negative self-Hom can contribute to its Euler characteristic. Replacing
pretilting by presilting here would be an unjustified strengthening.

## Canonical implications

Universal Boundedness remains unresolved. The six modules cannot seed an
oversized self-orthogonal module over H, even after allowing arbitrary
dimension vectors for new summands. Nor can adjoining shifts of modules
give a larger basic presilting object containing one of these seeds.
The remaining derived construction route must use complexes which are
not shifts of modules. If pursued inside a total orthogonal, such a
presilting complex must have nonzero negative self-Hom.

This does not exclude triangular lifts over a different algebra with
nonprojective framing. No claim of publication novelty is made.
