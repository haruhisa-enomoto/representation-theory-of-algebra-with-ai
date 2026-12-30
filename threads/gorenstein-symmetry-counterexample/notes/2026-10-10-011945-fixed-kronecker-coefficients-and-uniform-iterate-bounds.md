# Fixed Kronecker coefficients and uniform iterate bounds

Date: 2026-10-10T01:19:45+09:00
Agent: /root/adjoint_construction; record assembled by /root
Status: proved/agent; not independently audited or owner-checked.
The lead supplied the uniform-power amplitude observation; the constructing
agent developed the graph consequences and actual-map exclusions.

This continues the [wild Kronecker interface](2026-10-10-003459-wild-kronecker-coupled-matrix-test.md)
and the [two- and three-level obstructions](2026-10-10-010700-wild-kronecker-two-and-three-level-obstructions.md).
The coefficient equation is still unconstructed. The results below impose
necessary conditions on every solution and exclude the displayed six-type
target before any module search. No new computation was used.

## 1. Same coefficient under every power

Let A be an ordinary r-arrow Kronecker algebra, r>=3. Use the normalized
perfect functor H from the cited interface:

    B=H(P_sink),       H(P_source)=B^(r-1),
    H(M)=Cone(Phi_M:B^a→B^b),
    Phi_M=1 tensor M_1 - sum_i u_i tensor M_(i+1),

where dimvec M=(a,b). Assume [B]=0 and H(B)=B!=0.

Every positive power H^n has the SAME coefficient B, up to the chosen
isomorphism H(B)→B, and still kills the normalized point brick q.
Indeed H^n(P_sink)=H^(n-1)(B)=B and similarly for P_source. The
normalized maps for H^n are actual transported maps, not just an
equality of projective classes. If beta:H(B)→B is fixed, the new
endomorphisms are obtained by applying H to the old u_i and
conjugating by beta, iteratively.

Write B as a finite direct sum of shifted indecomposable modules.
The equation H(B)=B gives a finite nonnegative integral multiplicity
matrix with a strictly positive fixed vector. Every recurrent strongly
connected component is a permutation cycle with edge multiplicity1,
and has no incoming edge from another component. All other vertices
form a transient directed acyclic graph.

For completeness, on an irreducible cyclic component the positive fixed
vector gives spectral radius at most1. An irreducible nonnegative
integer matrix containing a cycle has spectral radius at least1; if
it is not a permutation cycle, two different closed walks based at a
vertex force exponential path growth and radius greater than1. A
positive left Perron vector then shows that no outside contribution
can enter the component in the fixed-vector equation.

Taking a sufficiently large common multiple of the cycle lengths
therefore replaces H by a normalized functor with the same B such that
all transient types are killed in one step and each recurrent shifted
indecomposable maps to itself plus transient summands. Cycling by itself
does not escape the terminal formulation after this replacement; the
remaining difficulty is the interaction of several recurrent types.

## 2. Every coefficient module must be balanced

**Necessary condition.** Every indecomposable module appearing in the
cohomology of B has dimension vector(d,d).

If T is a transient type, some H^n(T)=0. Section1 and the normalized
cone formula give B^(dim T_0)=B^(dim T_1). Comparing the finite total
cohomology dimensions gives dim T_0=dim T_1.

For a recurrent module C, some power sends C to C plus shifts of
transient modules. That power induces zero on K0, since H_*=0.
Thus [C] is an integral combination of the classes of transient
modules. Their classes are balanced, so C is balanced too.

This is stronger than the equality [B]=0: it balances each coefficient
module separately, degree by degree. It does not assert that balanced
modules are isomorphic or that a zero-class complex is zero.

## 3. The nonnegative adjacent-pair constraint

Let M be any balanced input, dimvec M=(d,d). Then Phi_M is an
endomorphism of B^d. Set

    f_j=H^j(Phi_M),
    k_(j,v)=dim_k Ker(f_j at vertex v).

The domain and codomain of f_j have equal dimensions at each vertex,
so its kernel and cokernel have equal vertex dimensions. The actual
cone cohomology sequence therefore gives

    dim H^j(H(M))_v = k_(j,v)+k_(j+1,v).                      (1)

Equivalently, its vertexwise cohomology polynomial is

    P_(H(M),v)(t)=(1+t^(-1)) sum_j k_(j,v)t^j,

with nonnegative integral coefficients in the quotient. This statement
retains all off-diagonal Ext couplings: they can change the extension
structure of cohomology, but not the dimensions in (1).

In particular, if H(M) consists of exactly two nonzero cohomology
degrees, their dimensions agree, and their parities are opposite,
then those two degrees must be adjacent. An odd gap greater than1
would make the quotient by1+t^(-1) have alternating negative
coefficients.

Also, if B has cohomology only in [m,n], then

    H(M) has cohomology only in [m-1,n].                     (2)

## 4. The same coefficient bounds every iterate

Let A be the ordinary r-arrow Kronecker algebra and H its normalized
perfect functor, with

    H(P_sink)=B,       H(P_source)=B^(r-1),
    H(M)=Cone(Phi_M:B^a→B^b)

for ordinary M of dimension vector(a,b). Assume H(B)=B!=0, and let
[m,n] be the exact cohomological support interval of B.

For every p>=1, H^p has the same two projective-image objects B and
B^(r-1), and still kills the normalized point brick. Applying the
standard projective-presentation cancellation therefore gives an
actual cone

    H^p(M)=Cone(Phi_(p,M):B^a→B^b).

Consequently

    H^p(M) is supported in [m-1,n] for every p>=1.             (1)

The maps Phi_(p,M) need not be identical. They arise from the actual
iterated functor transported through the chosen identifications
H^p(B)=B. Their common source and target suffice for the uniform bound.
One should not replace (1) by the much weaker repeatedly widening
interval [p(m-1),pn]. No zero-K0 hypothesis is needed for this bound.

## 5. A single recurrent cycle occupies only degrees0 and1

Decompose B into shifted indecomposable modules X_i=C_i[-d_i].
Since A is hereditary this is an actual direct-sum decomposition.
The equation H(B)=B gives the finite multiplicity graph of the
coefficient construction in section1. Its recurrent components are permutation cycles;
all other vertices are transient and form an acyclic graph.

Suppose there is exactly one recurrent cycle, allowing arbitrary
transient chains and multiplicities. Every transient vertex is then
reachable from that cycle. Otherwise the positive fixed multiplicities
on the unreachable vertices would form a nonzero fixed vector of a
nilpotent acyclic adjacency matrix, which is impossible. Every
coefficient vertex is therefore reachable from each recurrent vertex.

Fix a recurrent X_i=C_i[-d_i]. Some positive iterate of X_i contains
a summand in global degree m; some positive iterate contains one in
global degree n. If an extreme vertex is X_i itself, a positive period
of the cycle supplies that iterate. The corresponding iterates of the
ordinary module C_i have nonzero cohomology in degrees m-d_i and
n-d_i. The uniform interval bound in section4 forces

    m-d_i >= m-1,       n-d_i <= n,

and hence

    0 <= d_i <= 1.                                         (2)

**Theorem.** If a normalized fixed coefficient has exactly one recurrent
cycle, every recurrent shifted indecomposable lies in cohomology degree0
or1. This holds for nonbrick modules, any cycle length and nonterminal
transient chains. A three-cycle cannot visit three distinct degrees.
A four-cycle alternating between degrees0 and1 remains undecided.

For several recurrent cycles there is a useful weaker statement. If
the vertices reachable from a chosen cycle have extreme degrees
m_C,n_C, then every recurrent degree on that cycle satisfies

    n_C-n <= d_i <= 1+m_C-m.                               (3)

Only a cycle reaching both global extremes gives (2). The argument
does not assert (2) universally when several cycles are present.

## 6. One shifted transient type cannot support a cohomology cycle

Suppose the coefficient graph consists of permutation cycles and a
single transient shifted indecomposable Z=T[-t]. Necessarily H(Z)=0.
Let one cycle be X_i=C_i[-d_i], with indices modulo its length p.
There are positive integers e_i such that

    H(X_i)=X_(i+1) direct_sum Z^(e_i).

The integers are positive because H_*=0 whereas every shifted module
X_(i+1) has nonzero K0 class. The zero-class equation also says that
C_(i+1) and T have proportional dimension vectors and that d_(i+1)
and t have opposite parity. By Sections2–3, the two output degrees
of H(C_i) must be adjacent. Hence

    |d_(i+1)-t|=1                                           (3)

for every recurrent type, in every cycle.

If one cycle used both levels t-1 and t+1, it would contain an edge
from the lower level to the upper and an edge in the reverse direction.
The corresponding values H(C_i) would contain cohomology in degrees2
and-2 respectively. But the whole coefficient B is supported in
[t-1,t+1], so the one-step bound in section3 bounds every H(C_i) by [t-2,t+1]. Degree2 requires
t>=1, while degree-2 requires t<=0. Contradiction.

Thus every recurrent cycle lies in a single cohomology degree. This
applies in particular to three- and four-cycles of nonbrick modules.
A genuinely degree-changing cycle needs at least two shifted
transient types. Two different shifts of one underlying module count
as two shifted types here; that possibility is not excluded.

## 7. Immediate exclusion of the six-type target

The proposed images were

    H(C_1)=A direct_sum C_2[-1],
    H(C_2)=D^2 direct_sum C_3[-1] direct_sum Z[-1],
    H(C_3)=C_1[2] direct_sum D[1],
    H(A)=H(D)=H(Z)=0,

with prospective fixed coefficient

    B=(C_1 direct_sum A)[1]
       direct_sum (C_2 direct_sum D^3)
       direct_sum (C_3 direct_sum Z)[-1].                  (4)

All six modules were nonzero balanced modules of the same dimension
vector. The one-step class and cohomology-dimension equations were
consistent, but the single recurrent cycle occupies degrees-1,0,1
and contradicts Section5.

There is an even more direct application of the uniform interval bound. The coefficient B
in (4) has exact support[-1,1], so every H^p(C_1), including p=2,
must be supported in [-2,1]. The prescribed images instead give

    H²(C_1)=H(C_2)[-1]
       =D²[-1] direct_sum C_3[-2] direct_sum Z[-2],

with nonzero degree2 cohomology. This is impossible.

Thus six individually plausible output cones cannot be values of one
common H with H(B)=B. The obstruction precedes any search for module
matrices or shared u_i.

## 8. An actual block-cancellation form of the obstruction

This second argument was developed before root's uniform-power
observation and can apply when fewer iterates are known explicitly.
Put L=C_1 direct_sum A, M=C_2 direct_sum D^3 and R=C_3 direct_sum Z,
so B=L[1] direct_sum M direct_sum R[-1].

Apply the normalized cone formula to C_1, of dimension vector(d,d).
The target H(C_1) is supported in degrees0,1. Its missing degree-2
cohomology makes the L diagonal block of Phi_(C_1) injective, hence
invertible. Its missing degree-1 cohomology then makes the M diagonal
block invertible too.

Order the coefficient summands by cohomological degree. A degree-zero
map from a lower cohomology summand to a higher one is a negative Ext
and is zero. Thus Phi_(C_1) is triangular. Remove the invertible L
and M blocks by actual invertible block matrices. This gives

    H(C_1)=Cone(f:R^d→R^d)[-1]                              (5)

for an ordinary module map f. The allowed off-diagonal Ext entries
are eliminated along with the invertible blocks; (5) is an actual
derived isomorphism, not just a cohomology-dimension equality.

Apply the common H to (5). The prescribed H(R)=C_1[2] direct_sum D[1]
is supported in [-2,-1]. Therefore Cone(H(f))[-1] is supported in
[-2,0]. The prescribed H²(C_1), however, is nonzero in degrees1,2.
This is another contradiction.

More generally, let the highest cohomology of B occur in degree n
and equal R. If a balanced input M has H(M) supported only in the
top two degrees n-1,n, every lower diagonal block cancels and

    H(M)=Cone(f:R^d→R^d)[-n].

If H(R) is supported in [p,q], it follows that H²(M) is supported in
[p+n-1,q+n]. This retains the actual common functor and arbitrary
allowed Ext couplings.

## 9. Exact remaining boundary

The six-type target is excluded, not open. A single recurrent cycle
cannot migrate outside degrees0 and1. Migration between those two
degrees remains open, as do configurations with several recurrent
cycles subject to the descendant-interval bound in section5. These are necessary conditions for this
normalized interface, not a no-go theorem for every wild Kronecker
zero-K0 functor or for the GSC campaign.

No additional pattern or computation is queued. No new local data output is associated with these arguments, and no job remains running.
