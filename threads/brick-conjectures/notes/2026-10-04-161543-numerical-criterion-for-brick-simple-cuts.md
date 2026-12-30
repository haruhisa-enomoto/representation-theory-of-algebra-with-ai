# A numerical criterion for brick simple cuts

Date: 2026-10-04T16:15:43+09:00
Agent: /root/brick_nogap_sources (constructing proof); Codex /root (integration)
Status: proved/agent; not independently audited or owner-checked

Let A be a basic representation-finite algebra over an algebraically closed
field k of arbitrary characteristic. Let M be a nonsimple brick and S_i its
ordinary simple modules. Put

- s_i = dim Hom(S_i,M), the socle multiplicity;
- t_i = dim Hom(M,S_i), the top multiplicity;
- e_i = dim Ext¹(M,S_i), and f_i = dim Ext¹(S_i,M);
- d_i = [M:S_i], the composition multiplicity.

No simple
occurs in both the top and socle of M: composing a simple quotient with a
simple embedding would give a nonzero noninvertible endomorphism of M.

## Local criterion

If s_i>e_i for some i, M has a brick quotient of codimension one. If t_i>f_i
for some i, it has a brick submodule of codimension one. Rigidity is not
required.

Suppose s_i>0. Simple submodules isomorphic to S_i are parametrized by
projective space P(Hom(S_i,M)), of dimension s_i-1. For a fixed quotient
isomorphism class N, the epimorphisms M→N form an open subset of Hom(M,N).
The map sending an epimorphism to its kernel has fibers Aut(N), by the
quotient universal property. Thus the corresponding constructible locus
of simple submodules has dimension

    dim Hom(M,N) - dim End(N).

There are finitely many quotient isomorphism classes because A is
representation-finite. One locus has full dimension s_i-1. For its quotient
N, apply Hom(M,-) to 0→S_i→M→N→0. Since Hom(M,S_i)=0 and End(M)=k,

    dim Hom(M,N) ≤ 1+e_i.

Consequently dim End(N) ≤ e_i-s_i+2. If s_i>e_i, the nonzero identity of N
forces dim End(N)=1. This proves the quotient assertion. Duality proves
the submodule assertion.

## Euler consequences

Write S=Σ_i d_i s_i, T=Σ_i d_i t_i, and h=dim Ext¹(M,M).
If pd M≤1, additivity of Hom(M,-) minus Ext¹(M,-) gives

    Σ_i d_i(t_i-e_i)=1-h,
    Σ_i d_i(s_i-e_i)=S-T+1-h.

Thus S-T≥h guarantees a brick quotient of codimension one. Dually,
id M≤1 and T-S≥h guarantee a brick submodule of codimension one.

In particular, when M is rigid, pd M≤1 together with S≥T suffices for a
brick quotient; id M≤1 together with T≥S suffices for a brick submodule.
A rigid brick with both pd M≤1 and id M≤1 therefore has one of the required
cuts. The smaller brick is not asserted to inherit these homological bounds.

## Projective and injective boundaries

Every nonzero quotient N of a projective brick P is a brick. Given an
endomorphism f of N, projectivity lifts f composed with P→N to an
endomorphism of P. That lift is scalar, so f is scalar. Dually every
nonzero submodule of an injective brick is a brick. Composition series
therefore give bricks of every smaller positive dimension in these cases.

If A has a nonzero indecomposable projective-injective P, any faithful
indecomposable M is isomorphic to P. Indeed, faithfulness embeds the regular
module A into M^r for some finite r: choose finitely many vectors of M with
zero common annihilator. Restrict to P; injectivity splits P→M^r, and
Krull–Schmidt gives P≅M. Thus after passage to the faithful quotient, a
remaining difficult case has no projective-injective indecomposable.

## Scope and obstruction

The finiteness of quotient isomorphism classes is essential to the local
criterion. The Kronecker algebra has brick dimensions {1,2,3,5,7,…} over
an algebraically closed field; its dimension-five preprojective brick is
rigid and has projective and injective dimensions at most one, but no
brick of dimension four exists. A primary source for the complete matrix
classification is Szántó–Szöllősi, *Preinjective subfactors of preinjective
Kronecker modules*, arXiv:1309.4710v1, local `source/arxiv-source.tex`
lines 287–379. The displayed matrices give scalar endomorphisms for the
preprojective and preinjective modules, and dimension n for regular
Jordan blocks of dimension vector (n,n).

The universal claim that a faithful finite-type brick has pd≤1 is false:
see the seven-dimensional algebra in the companion certificate note.
The current criterion therefore does not settle Mousavand's question.
Bongartz's upstairs pd/id bounds also do not automatically survive extension
by zero from the convex support and pushdown through a covering.

## Canonical implications

The local Hom/Ext inequalities and their Euler consequences are reusable
sufficient conditions for a brick simple cut. Their unrestricted validity
for all finite-type bricks has not been proved.
