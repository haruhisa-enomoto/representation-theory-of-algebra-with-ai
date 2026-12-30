# Irreducible top symmetry forces cyclic Weyl labels

Date: 2026-11-11T03:49:25+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let k be algebraically closed of characteristic zero and let A be the
Weyl window with vertices 0,1,2, arrows t_i,x_i,y_i from i-1 to i, and
relations

    t_1 x_2=x_1 t_2,  t_1 y_2=y_1 t_2,
    x_1 y_2-y_1 x_2=t_1 t_2.

Modules are right modules. Put W=kx+ky, with the standard sl_2 action.
The SL_2 substitutions on x,y, fixing t, act on A. For a canonical
label D, their infinitesimal action lifts uniquely to operators on D
with trace zero, as proved in Section 3 of the
[parity note](2026-11-11-031800-parity-and-the-weyl-boundary-annihilator.md).
These operators form an sl_2 representation and preserve the vertex
spaces. Thus the sl_2 representation on D_0 is unambiguously defined.

**Theorem.** If D is a canonical label generated at vertex 0 and D_0 is
irreducible as an sl_2 representation, then dim D_0=1.

In particular, every hypothetical bicompact member of the crossed Weyl
interval has a label with reducible top representation on each canonical
boundary. Such a label has at least three top generators, by the earlier
two-generator exclusion. The theorem is uniform in the highest weight;
it is not a bound obtained by checking finitely many dimensions.

The hypotheses include canonicality for a bicompact pair. We use both
the open orbit of D and the previously proved top-parity annihilator
result. No assertion about arbitrary bricks is made.

## 1. The first kernel has only five forms

Suppose V=D_0=Sym^m(W), where m>=1. Set r=m+1 and write the projective
cover and its kernel as

    P_0 tensor V -> D,      K=(0,K_1,K_2),
    K_1 subset H_1 tensor V,  K_2 subset H_2 tensor V,
    K_1 H_1 subset K_2,
    H_1=kt+W,
    H_2=span(t^2,tx,ty,x^2,xy,y^2).

The degree operator for the Weyl grading (t,x,y)=(0,1,-1) differs from
the lifted Cartan operator by a scalar. The top degrees therefore have
one parity: the Cartan weights of Sym^m(W) are m,m-2,...,-m. The parity
result gives

    D(t_1t_2)=0,                                             (1)

since D is not P_0. It also makes the translation actions projectively
trivial on V. Consequently K is invariant under the natural translations
of P_0, with trivial translation action on V. It remains invariant under
the natural sl_2 action on P_0 tensored with its given action on V.

There is a multiplicity-free decomposition

    H_1 tensor V = tV direct-sum R_+ direct-sum R_-,
    R_+=Sym^(m+1)(W),       R_-=Sym^(m-1)(W).                 (2)

The three Casimir eigenvalues are distinct. Hence K_1 is a sum of some
of these three irreducible summands. Differentiation along x->x+at or
y->y+bt sends either R_+ or R_- nontrivially into tV, and the resulting
sl_2 span is all of tV. Thus the only possibilities are

    0;  tV;  tV+R_-;  tV+R_+;  H_1 tensor V.                (3)

This extends the five-case classification in the
[two-generator proof](2026-11-11-034038-no-two-generator-canonical-weyl-labels.md).

## 2. The zero first kernel is excluded in every dimension

Assume K_1=0. By (1), K_2 contains the fixed nonzero space

    L=kt^2 tensor V.

If K_2=H_2 tensor V, then D=(P_0/rad^2 P_0)^r is not a brick. Otherwise
K_2 lies in the proper closed subset of Gr(dim K_2,H_2 tensor V)
consisting of subspaces containing L.

All points of this Grassmannian give quotients with the same dimension
vector and zero first kernel. Isomorphisms lift to the projective covers,
whose automorphism group is GL(V). This group preserves L. Therefore
the entire isomorphism locus of D lies in that proper closed subset.
It cannot be open in the irreducible Grassmannian. Local frames of the
universal quotient show that an open representation orbit would have
an open isomorphism locus here, a contradiction.

This argument has no numerical restriction on r. It replaces the
Grassmannian dimension bound used in the two-generator case.

## 3. A first kernel tV always deforms

Use the homogenized Weyl algebra

    H=k<x,y,t>/(xy-yx-t^2, tx-xt, ty-yt).

The Ore description H=k[t,x][y;delta], with delta(x)=-t^2 and
delta(t)=0, gives the PBW basis t^a x^b y^c and shows that H is a domain.
For z in k put l_z=t+zx. Multiplication by l_z embeds H_1 in H_2.
Thus

    Q_z=(H_2/l_zH_1) tensor V

is a vector bundle of constant rank 3r over the parameter line.

Suppose K_1=tV. The chosen K_2 determines a subspace of Q_0. Trivialize
this bundle near zero and extend that subspace to a subbundle. Its
inverse image in H_2 tensor V, together with first kernel l_zV, gives
a flat family of quotients of P_0 tensor V passing through D.

At z=0 the first t-map vanishes; at every nonzero z in this neighborhood
it sends v to -z[x] tensor v in (H_1/kl_z) tensor V and is nonzero.
The nonzero fibres are not isomorphic to D. Hence D has no open orbit.
This excludes K_1=tV without classifying its second kernel.

## 4. The two remaining nontrivial kernels are polynomial strings

Once tV is in K_1, every t-monomial in H_2 tensor V is killed. Work in
the commutative polynomial ring k[x,y]. Its two Clebsch--Gordan pieces
have the following elementary presentation properties:

    (Sym^2 W tensor Sym^m W)/(R_- W) = Sym^(m+2) W,
    (Sym^2 W tensor Sym^m W)/(R_+ W) = Sym^(m-2) W.           (4)

In the second equality the right side is zero for m=1. Here R_- is
the kernel of polynomial multiplication W tensor Sym^m W -> Sym^(m+1) W.
Its generators are the consecutive relations y e_i-x e_(i+1), where
e_i=x^(m-i)y^i. Their degree-two consequences are exactly the kernel
of multiplication into Sym^(m+2) W, proving the first equality.

For the second equality use contraction W tensor Sym^m W -> Sym^(m-1) W,
with x acting as partial_y and y as -partial_x. Its kernel is R_+.
The image of R_+ W in Sym^2 W tensor Sym^m W contains both
Sym^(m+2) W and Sym^m W. The first is seen on the highest-weight vector
x^2 e_0; a highest-weight vector for the second has nonzero image
proportional to xy e_0-x^2 e_1, with coefficient m/(m+1).
These exhaust the kernel of the second contraction, proving (4).

Each surviving space in (4) is irreducible. Hence sl_2 invariance leaves
only its whole space or zero as D_2.

If D_2=0, then D_1 is nonzero and the first t-map is zero. Vary t_1
through a nonzero linear map while fixing x_1,y_1. All second maps are
zero, so every relation still holds. This again excludes an open orbit.

For K_1=tV+R_- with nonzero D_2, the module is the polynomial string

    Sym^m W -> Sym^(m+1) W -> Sym^(m+2) W.

It deforms to the degree-m,m+1,m+2 part of H/l_zH. The dimensions are
constant because left multiplication by l_z is injective. At z=0 it
is the displayed string, while at nonzero z

    [x^m]t=-z[x^(m+1)] != 0.

Indeed in the PBW expansion H=sum_c k[t,x]y^c, a pure power of x cannot
belong to (t+zx)H: its y^0 coefficient would have to be divisible by
t+zx in k[t,x]. The family therefore changes the rank of t_1 and
excludes an open orbit in every m.

For K_1=tV+R_+ with nonzero D_2, m>=2 and the module is the contraction
string

    Sym^m W -> Sym^(m-1) W -> Sym^(m-2) W.

It is the vertex-reversing dual of the polynomial string of degrees
m-2,m-1,m. The anti-automorphism reversing vertices, fixing t and
exchanging x,y, transports the preceding deformation to it. A t-map
again changes from zero to nonzero. This excludes the last nontrivial
case in (3).

Finally K_1=H_1 tensor V gives S_0^r, which is not a brick. All cases
are excluded for m>=1, proving the theorem.

## 5. A reducible-top rigid brick needs the interval conditions

The reducible-top case cannot be removed merely by proving that all
noncyclic modules lack open orbits. Consider the monomorphism

    P_1 -> P_0^3,        u |-> (tu,xu,yu),

and call its cokernel E. Injectivity follows from the PBW domain
property, in particular from injectivity of multiplication by t.
Its dimension vector is (3,8,15).

Applying Hom_A(-,E), the map

    Hom(P_0^3,E) -> Hom(P_1,E)

identifies with the surjection from 3-by-3 scalar matrices onto
H_1 tensor k^3 modulo k(t,x,y). Its kernel consists of the scalar
matrices. Hence End(E)=k and Ext^1(E,E)=0. In particular E is a rigid
brick with an open orbit. The equivariant cover identifies its top
with H_1^*, whose sl_2 representation is k direct-sum W.

Nevertheless E cannot be a label in the crossed interval. Both t-maps
of E are injective. For the first map, a vector (ta,tb,tc) cannot be a
multiple of (t,x,y) unless it is zero. For the second, suppose

    (tw_1,tw_2,tw_3)=(tu,xu,yu),       u,w_i in H_1.

Modulo t, the domain k[x,y] forces u=ct. Cancelling t then gives
(w_1,w_2,w_3)=c(t,x,y), which is already zero in E_1. Thus E belongs
to M^perp and hence to F for every pair in the crossed interval; it
cannot be a lower label.

Projection of P_0^3 onto its x-coordinate induces a surjection

    E -> P_0/xA.

The quotient is proper and nonzero. Its first t-map is injective since
t is not in kx. For the second, wt=xu with u,w in H_1 gives u=ct after
reduction modulo t, and then w=cx after cancellation; this is zero in
the vertex-1 quotient. This is also the noncentral linear-form
calculation in Section 3(c) of the crossed-interval note.
So P_0/xA is in M^perp subset F. Every proper nonzero quotient of an
upper label belongs to T. Consequently E cannot be an upper label
either.

This example distinguishes the two remaining tasks: noncyclic rigid
modules with reducible top do exist, but their admissibility as labels
in the particular interval imposes additional quotient conditions.

## Canonical implications

In the crossed interval, every nonordinary canonical label is generated
at vertex 0. The simple-top criterion already requires a noncyclic label
on each boundary. Such a label must now have a reducible sl_2 top
representation. The two-generator case is still excluded, and the
single-parity annihilator alternative of Claim 174 still applies.

Reducible top representations are not controlled by (2): tensoring
several highest-weight summands creates repeated irreducible summands
and invariant subspaces mixing them. The five-case argument cannot be
used for that situation. In particular the theorem does not establish
finite invariant quotient types for the remaining labels, and does not
settle Asai for A or for A/(t_1t_2).
