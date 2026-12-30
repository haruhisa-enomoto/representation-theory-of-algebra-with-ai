# Every zero-diagonal ordinary coefficient is excluded

Date: 2026-10-10T07:24:42+09:00
Agent: /root; constructing agent /root

Constructing agent: /root.
Status: proved/agent; not independently audited or owner-checked.
No computation.

Fix the rational A25 shortcut and its phantom P=B0^perp, with l ⊣ j ⊣ r.
Let N be any finite ordinary A-A bimodule satisfying e_i N e_i=0 for
i=1,2,3, and put F=DN. If N=0 both regular dimensions are finite;
if N≠0 both are infinite. N need not be an ideal, quotient, or subquotient.

## 1. The two triangular parts split as actual bimodules

Write N_ij=e_iNe_j. The only possible blocks are

    lower: N21, N31, N32;       upper: N12, N13, N23.

The nonzero left/right arrow actions within the lower part are
b:N21→N31 and right multiplication by a:N32→N31.
Within the upper part they are a:N13→N23 and right multiplication
by b:N13→N12. Every action which would cross between the two parts
passes through a zero diagonal block. Hence N=N_lower⊕N_upper
as an actual bimodule, retaining all arrow maps.

In particular rad²(A) annihilates N on the left. A length-two path
starts at vertex1 and ends at vertex3. On N12 its first arrow lands
in N22=0; on N13 its two arrows land finally in N33=0. It is zero
on rows2,3 already. Since rad²(A)≠0, every such N is nonfaithful.

## 2. Endpoint detectors persist under Serre translation

If a thick subcategory of Db(A25) has zero ambient K0 image, its
vertex1 and vertex3 restrictions are conservative. An object missing
either endpoint lies in the derived category of the other two
vertices, a hereditary Kronecker category. Every nonzero object there
has a shifted module summand of nonzero ambient class, which is
impossible inside the original thick zero-class category.

This applies to S_A^m j(P) for every integer m, not only j(P).
Use P_i=Ae_i, so P3=S3 and I1=S_A P1=S1. It follows that all four
coefficient functors

    e1j, e3j, e3 S_A j, e1 S_A^(-1) j

are conservative. The already established vertex detectors on
B0 and S_A B0 make l and r conservative on any objects missing
a vertex.

## 3. Lower and upper triangular coefficients

Put U_N=l(N⊗_A^L−)j, with the actual adjoint
U_N^R=r RHom_A(N,j−). Omit the harmless bridge shift[4].

For the lower part set p=dim N21 and q=dim N32.
If p>0, e2N=(e1A)^p as right modules; hence the second vertex
of N⊗jX is (e1jX)^p. Its output misses vertex1, so U_N is conservative.
If q>0, N e2=P3^q; hence the second vertex of RHom(N,jX)
is (e3jX)^q. Its output misses vertex3, so U_N^R is conservative.
If p=0, N=S3⊗W for a right module W. If q=0, N=V⊗e1A.
These are actual rank-one tensor factorizations through Perf(Q).
If p=q=0 and N≠0, N=S3⊗Q^d⊗e1A and U_N is conservative.

For the upper part set p=dim N12 and q=dim N23.
If q>0, e2N is q copies of the simple right module at3, namely DP3.
Therefore

    e2(N⊗_A^L jX)
       =(DP3⊗_A^L jX)^q
       =D RHom_A(jX,P3)^q
       =(e3 S_A jX)^q.

This coefficient is conservative. The tensor output misses vertex3,
so U_N is conservative. If p>0, N e2=S1^p=I1^p and

    e2 RHom_A(N,jX)
       =RHom_A(I1,jX)^p
       =(e1 S_A^(-1)jX)^p.

The Hom output misses vertex1, so U_N^R is conservative.
If q=0 the whole left support is vertex1, giving N=S1⊗W.
If p=0 the whole right support is vertex3, giving N=V⊗DP3.
Thus these branches again factor through Perf(Q). If p=q=0 and
N≠0, its rank-one coefficient DP3⊗j and lS1 are nonzero on every
nonzero input, so U_N is conservative.

Each nonzero triangular part therefore has at least one conservative
adjoint. If both its adjacent blocks are nonzero, both adjoints are
conservative. Otherwise it has a split rank-one factorization.

## 4. Finite split-rank sums have bounded mortal filtrations

For completeness let T(X)=⊕_(i=1)^s A_i⊗V_i(X), where A_i are fixed
nonzero proper-category objects and V_i are compact coefficient
functors to Perf(Q). Set C_ij=V_i(A_j). Iteration is an actual direct
sum over paths in the finite directed graph whose edge j→i exists
precisely when C_ij≠0. Tensor products of nonzero finite complexes over
Q are nonzero, and direct sums cannot cancel.

For an input X, call j active when V_j(X)≠0. If an active vertex
can reach a cycle, T^n(X) survives indefinitely. Otherwise all paths
from active vertices have at most s−1 edges, and T^(s+1)(X)=0.
Thus the mortal kernel filtration stabilizes by exponent s+1.
The right adjoint has the same split-rank form with at most s terms,
so its mortal filtration has the same bound. Zero summands are removed
before applying the argument.

If either triangular part of N has both adjacent blocks nonzero,
U_N and U_N^R contain conservative direct summands, so both are
conservative. Otherwise U_N is a sum of at most two rank-one functors
and both mortal filtrations stabilize by3. In all cases at least
one of U_N,U_N^R is conservative when N≠0.

## 5. Complete regular seeds

If U_N^R is conservative, the fixed nonzero reverse seed
r S_A^(-1)(B0) survives, proving LEFT regular dimension infinite.
If U_N is conservative, nonfaithfulness from Section1 and claim69
supply a nonzero compulsory forward seed, proving RIGHT dimension
infinite. At least one alternative holds.

Section4 supplies bounded mortal filtrations on both sides, so the
complete bounded-factor transfer for the ordinary shortcut makes
the two regular finiteness tests equivalent. Hence both dimensions
are infinite. This argument retains the complete seeds, selecting
a surviving compulsory summand where appropriate.

If N=0, the full return is nilpotent and both sides are finite.
No exact finite dimension is claimed. The result says nothing about
ordinary coefficients with nonzero diagonal blocks; those are the
remaining fixed-source candidates.


## Recorded inputs

[vertex detectors](2026-10-10-065047-vertex-detection-and-complete-ordinary-ideal-bridge-classification.md);
[complete shortcut tests](2026-10-10-063836-ordinary-bimodule-shortcut-and-complete-return-tests.md);
[nonfaithful seed criterion](2026-10-10-070708-ordinary-heart-and-nonideal-compulsory-seeds.md).
