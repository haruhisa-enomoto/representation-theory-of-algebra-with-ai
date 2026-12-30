# HN realization of the known rigid A3 fork

Date: 2026-10-03T13:03:52+09:00
Agent: Codex
Status: proved/agent; elementary symbolic argument, not independently audited.
Scope: the previously established seven-element solid lattice, over any field.

## Outcome

Every maximal chain is an HN filtration in the ORIGINAL module heart for
a suitable single charge per chain, for EVERY prescribed positive imaginary
vector b. Already b=(1,1,1) works. Failure of semidistributivity creates
no obstruction here. Support inequalities add no condition beyond factor
order in this example, so it does not test the difficult remaining gap.
This is a routine application, not a new criterion or novelty claim.
Stop here without a second example or an enumeration.

## Existing module and conventions

Use Q: 2 <- 1 -> 3 and right kQ-modules in the repository convention.
Let X and Y have dimensions (1,1,0) and (1,0,1), with identity on their
supported arrows. Set M=X direct-sum Y and C=S2 direct-sum S3.
The cited rigid-module note proves, over any field, that M is rigid and

    Sol(M)={0,S2,S3,C,X,Y,M}.

Use Z(d)=a dot d + i b dot d, b_j>0, mu(d)=(a dot d)/(b dot d),
and phi(d)=arg Z(d)/pi. Since mu=cot(pi phi), semistability requires
mu(N)>=mu(F) for nonzero proper N<F. HN factors have STRICTLY INCREASING
mu, equivalently STRICTLY DECREASING phi.

For P=(k --id--> k) over 1->2, take Z(S1)=1+i, Z(S2)=i. Then

    phi(S2)=1/2 > phi(P)=arctan(2)/pi > phi(S1)=1/4.

Thus 0<S2<P is HN, with slopes 0<1. In coordinates
(b dot dim N,a dot dim N), the submodule points are
(0,0),(1,0),(2,1), tracing the LOWER convex boundary.
The usual complex-plane coordinates (Re Z,Im Z) exchange these axes;
the same word 'lower' cannot be transferred without that exchange.

## All four maximal chains: exact conditions and rational charges

Put r_j=a_j/b_j. The inclusion order gives exactly four maximal chains.

| Chain | Factors | Necessary and sufficient conditions | a for b=(1,1,1) | Factor slopes |
| --- | --- | --- | --- | --- |
| 0<S2<X<M | S2,S1,Y | r2<r1<r3 | (1,0,2) | 0,1,3/2 |
| 0<S2<C<M | S2,S3,S1^2 | r2<r3<r1 | (2,0,1) | 0,1,2 |
| 0<S3<C<M | S3,S2,S1^2 | r3<r2<r1 | (2,1,0) | 0,1,2 |
| 0<S3<Y<M | S3,S1,X | r3<r1<r2 | (1,2,0) | 0,1,3/2 |

For the first chain the ordered-factor condition is

    r2 < r1 < (b1 r1+b3 r3)/(b1+b3).

The last inequality is exactly r1<r3. The only nonzero proper submodule
of Y is S3; stability of Y requires r3>mu(Y), again exactly r3>r1.
Thus order already implies stability. The fourth row is its 2/3 symmetry.
In the middle rows all factors are simple or a power of a simple, so
semistability is automatic. S1^2 is semistable, not stable.

This proves necessity and sufficiency for every b>0. For ANY fixed b,
take a_j=b_j r_j with r equal to the displayed integer triple.
The nonsimple factor slope remains a weighted average strictly between
its two simple slopes. Rational b gives rational a; b=(1,1,1) already
supplies four explicit rational charges, each defined on the whole
original heart. No variation of b is needed. Charges differ between
chains, as uniqueness of HN requires.

## Substitution into the precise support inequalities

For d_i=dim M_i, beta_i=d_i-d_{i-1}, use the preceding note's inequality

    E_i(w)=(b dot beta_i)(a dot (w-d_{i-1}))
             -(a dot beta_i)(b dot (w-d_{i-1})) >= 0.

With columns ordered 0,S2,S3,C,X,Y,M, b=(1,1,1), and the first two
displayed a vectors, the three rows of E_i are:

    0<S2<X<M:
      [0,0,2,2,1,3,4]
      [1,0,2,1,0,2,1]
      [4,1,5,2,0,4,0]

    0<S2<C<M:
      [0,0,1,1,2,3,5]
      [1,0,1,0,1,2,2]
      [6,2,4,0,2,4,0]

Every entry is nonnegative, and the factor slopes are strictly increasing.
Swap vertices 2 and 3, hence the S2/S3 and X/Y columns, for the other
two certificates. All four sets were also checked using Python integers
and Fraction on these fixed dimension vectors. That disposable arithmetic
check is not a module computation, search, independent audit, or a
load-bearing computational theorem; the displayed symbolic proof is complete.
No script or data output was saved.

## Explanatory value and stopping assessment

The known failure of join-semidistributivity and modularity does not
prevent realization of all maximal chains in this example.

Conversely, HN filtrations need not be maximal solid chains. Within the
same M, b=(1,1,1), a=(0,2,3) makes X and Y stable of slopes 1<3/2.
The HN filtration is 0<X<M. Its solid refinement 0<S2<X<M is not HN
for that charge: mu(S2)=2>mu(X)=1. This is the standard distinction
between a stable factor and its subobjects, not a new phenomenon.

The example is easy precisely because each nonsimple factor's stability
is forced by the preceding simple factor's slope. It neither proves nor
refutes realization for every rigid acyclic module. The finite criterion
is standard HN geometry, and this calculation gives no new mechanism
for the universal question. No further example census is recommended.

## Sources and canonical implications

- [Existing rigid fork, exact lattice, Section 5](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md).
- [Precise HN criterion and primary-source comparison](2026-10-03-125128-rigid-solid-chains-and-hn-realization-source-comparison.md).
- [Igusa, arXiv:1706.06986v2](https://arxiv.org/abs/1706.06986v2):
  charge and phase conventions, at the source locations in the preceding note.
- [Fei, arXiv:1909.10151v3](https://arxiv.org/abs/1909.10151v3):
  existing vertex background; the direct factor proof here is elementary.

Record the bounded outcome and stopping assessment in the ledger.
Claims 37--39 and the unresolved universal assertion remain unchanged.
No manuscript, new thread, second example, or data/ artifact was created.
