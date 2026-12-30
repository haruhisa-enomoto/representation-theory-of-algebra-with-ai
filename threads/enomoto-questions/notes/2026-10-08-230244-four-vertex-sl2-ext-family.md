# A fixed four-vertex algebra with an infinite sparse Ext family

Date: 2026-10-08T23:02:44+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

This is construction input for ENO-004, not a counterexample. It uses
homogenized enveloping-algebra relations, independently of OpenAI's
algebras. It extends the repository's three-vertex sl_2 encoding by
retaining one additional degree and its relation syzygies.

## Statement

Over any characteristic-zero field k there is a split basic connected
56-dimensional algebra B of global dimension three and finite left
modules M_n, n>=0, with dimension vector (n+1,n+1,n+1,n+1), such that

    Ext_B^r(M_m,M_n) = k  if m=n and r is 0 or 3,
    Ext_B^r(M_m,M_n) = 0  otherwise, for r>=0.             (1)

Each M_n is a brick of projective dimension three. In particular every
cross-Ext group between distinct members vanishes, and the only positive
self-Ext is a single degree-three class.

## The algebra and modules

Let g=sl_2(k), with basis e,f,h and brackets

    [e,f]=h,  [h,e]=2e,  [h,f]=-2f.

Define a graded algebra R generated in degree one by t,e,f,h, with
t central and xy-yx=t[x,y] for x,y in g. Equivalently R is the
enveloping algebra over k[t] of the free k[t]-Lie algebra k[t]g
whose bracket is t times the original bracket. PBW over k[t] gives
the ordered monomial basis and

    dim R_0=1, dim R_1=4, dim R_2=10, dim R_3=20.

Let B be the finite category algebra with objects 0,1,2,3 and
e_j B e_i=R_(j-i) for i<=j, zero otherwise, with multiplication from R.
Thus it has four arrows t_i,e_i,f_i,h_i from i to i+1 and, at each
of the two adjacent pairs, the six homogeneous relations above.
Column-action path multiplication is composition: y_(i+1)x_i acts
first by x_i and then by y_(i+1). For example its relations include

    e_(i+1) f_i - f_(i+1) e_i - h_(i+1)t_i = 0.

The cubic overlap compatibilities are Jacobi and centrality of t;
PBW ensures the given quadratic presentation has the stated R_3 corner.
Consequently dim B=4+3*4+2*10+20=56. Its directed four-layer quiver
gives global dimension at most three.

For a finite-dimensional g-module (V,rho), let M(V) have V at each
vertex, t_i=identity and x_i=rho(x) for x in g. These matrices satisfy
the relations. Morphisms of such modules are exactly g-module maps,
since the t_i force their four components to coincide.

For n>=0 use V_n with basis v_0,...,v_n and

    e v_j=j v_(j-1),
    f v_j=(n-j)v_(j+1),
    h v_j=(n-2j)v_j,

with endpoint terms zero. In characteristic zero these are absolutely
simple, pairwise nonisomorphic, with scalar endomorphism rings.
Set M_n=M(V_n).

## An exact projective resolution

Give V[t] the graded R-module structure x(v t^a)=rho(x)v t^(a+1).
The relative Chevalley--Eilenberg resolution over k[t] is

    0 -> R(-3) tensor Lambda^3 g tensor V
      -> R(-2) tensor Lambda^2 g tensor V
      -> R(-1) tensor g tensor V -> R tensor V -> V[t] -> 0.

For r tensor x_1 wedge ... wedge x_p tensor v its differential is

    sum_a (-1)^(a+1) (r x_a tensor omit_a tensor v
                      - r t tensor omit_a tensor rho(x_a)v)
    + sum_(a<b) (-1)^(a+b) r t tensor
          [x_a,x_b] wedge omit_(a,b) tensor v.

The Lie and representation identities give d^2=0. For an explicit
exactness argument, filter R by the number of g-generators, treating
t as a coefficient, and shift the filtration in homological degree p
by p. The associated graded augmented complex is the ordinary Koszul
resolution over k[t][e,f,h] of V[t], with e,f,h acting as zero.
It is exact. The bounded-below exhaustive filtration, or the usual
leading-term lifting proof, gives exactness of the displayed complex.
All its differentials are homogeneous of total degree one between
the indicated shifts.

Restrict to graded components 0 through 3. This exact componentwise
operation takes R(-p) to the B-projective P_p=B e_p and V[t] to M(V).
It therefore gives the exact finite B-projective resolution

    0 -> P_3 tensor Lambda^3 g tensor V
      -> P_2 tensor Lambda^2 g tensor V
      -> P_1 tensor g tensor V -> P_0 tensor V -> M(V) -> 0. (2)

This is also minimal: each coefficient in its differentials is a
linear combination of arrows. Its projective multiplicities are
(dim V, 3 dim V, 3 dim V, dim V).

## Ext computation for the entire family

Apply Hom_B(-,M(W)) to (2). Because t_i acts as identity, the resulting
complex is precisely the Chevalley--Eilenberg cochain complex

    C^*(g,Hom_k(V,W)),
    x.f = rho_W(x) f - f rho_V(x).

Thus Ext_B^r(M(V),M(W)) is Lie algebra cohomology for 0<=r<=3,
and zero above three. Whitehead's two lemmas give vanishing in degrees
one and two for finite-dimensional coefficients. Degree zero is Hom_g.
Since g is unimodular and three-dimensional, top cohomology is the
coinvariant space. Complete reducibility identifies its dimension
with that of invariants. For Hom_k(V_m,V_n) the trivial multiplicity
is delta_(m,n). This proves (1), over every characteristic-zero field
(or by extension to an algebraic closure and faithful base change).
The nonzero third self-Ext also proves gl.dim B=3.

For the classical Whitehead inputs a source already in the local catalog
is Ardizzoni--Galluzzi--Vaccarino, *A new family of algebras whose
representation schemes are smooth*, arXiv:1307.4304v3, local source
`references/items/arxiv/1307.4304v3/source/arxiv-source.tex`, lines
469--475 and 548. They state both lemmas in the needed characteristic-zero
finite-dimensional scope, referring to Weibel's Corollaries 7.8.10 and
7.8.12. The projective-resolution and four-vertex construction here are
the constructing agent's argument, not attributed to that paper.

## What this does and does not give for ENO-004

The three-vertex predecessor has large cross-Ext in degree two. Adding
the fourth vertex and its PBW overlaps eliminates that cross-Ext and
leaves the same one-dimensional third self-Ext on every member.
The source family is infinite in one fixed algebra; neither the algebra
nor the defining coefficient system grows with n.

This is a uniform input for a new cancellation construction. It does not
yet satisfy self-orthogonality or the regular-module vanishing needed by
the [resolving realization theorem](2026-10-08-230244-eno004-resolving-realization-and-finiteness.md).
Taking its resolving closure cannot make the M_n relatively injective:
their third Ext is detected by Ext-one from their second syzygies.

The Euler-pairing obstruction in that note shows that a finite-dimensional
host cannot retain this infinite Hom-orthogonal family, cancel all its
positive Ext, and leave all its modules of finite projective dimension.
A successful realization must lose perfection for infinitely many family
members (or change the degree-zero Hom pattern). ENO-004 allows this;
the finite-pd Boundedness target would not. No such realization is
constructed here. In particular a bounded perfect-cone construction
alone is not the missing step.

The alternative of taking syzygy shifts of one self-orthogonal module is
excluded by the positive-Ext identity in the companion note. The new
family instead already has distinct members, unbounded dimensions, and
zero cross-Ext; the remaining positive class is explicitly identified.

## Computational corroboration

The source-faithful QPA Python engine, qpa-rust 0.1.0, constructs the
opposite presentation using right row-action modules over Q. For the
three modules n=0,1,2 it checks all nine ordered pairs through degree
three, the algebra dimension, and their projective dimensions.
The exact profile is (1,0,0,1) on the diagonal and (0,0,0,0) off it.
The [manifest](../../../results/enomoto-questions/eno004-sl2-four-vertices.md)
records the reproducible bounded scope. These computations corroborate
the proof; they do not replace the all-n characteristic-zero argument.

## Canonical implications

Record the four-vertex family as construction input. ENO-004 remains
open; neither enough injectives with infinite support nor a counterexample
has been constructed. No claim of publication novelty is made.
