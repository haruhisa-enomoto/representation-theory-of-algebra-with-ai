# Uniform rectangular action rank and the two translated Hom spaces

Date: 2026-11-27T17:04:10+09:00
Agent: OpenAI Codex, boundary discovery agent
Status: proved/agent, pending independent audit and owner check.

Use a basic finite-dimensional algebra A over an algebraically closed field. Length means vector-space dimension, and D=dim A. Assume A is E-finite and all proper quotients are brick-finite. Outside one finite brick list, every brick E is faithful and satisfies rank rho_E(a)>=c length(E) for every nonzero a in A, with the same c>0 for all E,a. This is the single-block case of the November 27 16:13 note on approximate direct sums, or the September 28 action-rank theorem, with quotient-minimality as above.

## An elementary compression valid for every projective matrix

There is gamma>0, depending only on A, such that for every map d:P to Q of arbitrary finite projectives and every brick E from this tail,
```
gamma length(im d) length(E) <= rank Hom(d,E) <= length(im d) length(E).
```
The upper bound uses the factorization of the precomposition map through Hom(im d,E). To prove the lower bound, enlarge each projective summand to a copy of the left regular A using zero complementary maps. This preserves both ranks in the statement. In fixed bases a_1,...,a_D of A the resulting matrix consists of the appropriate right multipliers with scalar coefficient matrices C_1,...,C_D. On evaluation at E it is the corresponding matrix of the left actions rho_E(a_j), with coefficient matrices transposed when needed by the Hom convention. Set R=max rank(C_j). On the underlying regular module rank(d)<=D^2 R, by the sum-of-ranks bound and rank of each regular multiplier at most D.

There are at least R/(2D) pairs of scalar column vectors v_h and row functionals lambda_h such that lambda_h C_j v_k=0 for h different from k and all j, and for h=k at least one coefficient is nonzero. If k pairs are chosen, the new v must belong to the common kernel of at most kD scalar constraints. A coefficient matrix of rank R maps that common kernel to a space of dimension at least R-kD. The old output vectors C_j v_h span at most kD dimensions, so when R>2kD the new vector can be chosen with its image outside this old span. Take a new lambda killing the span and nonzero on that image. This proves the assertion, including linear independence of the selected inputs and outputs, which also follows from their nonzero diagonal values.

The compressed evaluated matrix is block diagonal on E, and each of its diagonal entries is rho_E(a) for a nonzero scalar linear combination of the basis. Its rank is therefore at least c length(E) R/(2D). Transposition of all scalar matrices does not affect the argument. Combining with the regular-module estimate gives gamma=c/(2D^3). No assumption about the multiplicity of socle bimodule lines is needed: the coefficient matrices here are scalar matrices, as opposed to arbitrary maps in a centralizer. The proof works for any family of modules satisfying the stated single-element rank bound.

## Factoring through injectives and projectives

For any finite B, take a minimal projective resolution P_2 --d_2--> P_1 --d_1--> P_0 to B and put Omega^2 B=im d_2. The two-term pairing identifies D coker Hom(d_1,E) with Hom(E,tau B). On the other hand Ext^1(B,E)=ker Hom(d_2,E)/im Hom(d_1,E). Thus
```
dim Hom(E,tau B) - dim Ext^1(B,E) = rank Hom(d_2,E).
```
By the ordinary Auslander--Reiten formula D Ext^1(B,E) is the quotient of Hom(E,tau B) by the maps factoring through injective modules. Consequently that factorization subspace has dimension between gamma length(Omega^2 B) length E and length(Omega^2 B) length E. Applying the opposite-algebra form to D B,D E gives the corresponding bounds with Omega^(-2)B, the second cosyzygy, for the subspace of Hom(tau-inverse B,E) factoring through projective modules. The same single gamma can be used because rank is unchanged by dualizing.

Every sufficiently large brick B of an E-finite algebra has both projective and injective dimension at least two. Here is a direct justification covering both types of B. If pd B<=1, its representation scheme has no degree-two deformation obstruction: Ext^2(B,B)=0 makes the representation scheme smooth at B with orbit codimension dim Ext^1(B,B). If this latter dimension were positive there would be infinitely many brick orbits at the fixed dimension vector, by openness of the brick locus, contradicting E-finiteness. Thus B is rigid. For pd B<=1, the two-term pairing gives Hom(B,tau B)=D Ext^1(B,B)=0, so B is tau-rigid. The quadratic endomorphism bound for tau-rigid modules in the November 27 03:14 note on shrinking intervals forces length B bounded, since B is a brick. The dual handles injective dimension. Alternatively the tangent-space argument can be replaced at a missing direction by the existing two-sided shrinking-interval exclusion of both tau-rigidities and the unobstructed nonrigid case.

Consequently the same lower constant times length E occurs in both factorization spaces for every pair of sufficiently large bricks, whether or not they are orthogonal. For B nonrigid with dim Ext^1(B,B)=1 this also says
```
r_B-1  is comparable with length(Omega^2 B) length B,
s_B-1  is comparable with length(Omega^(-2) B) length B,
```
where r_B=dim Hom(B,tau B), s_B=dim Hom(tau-inverse B,B). Hence the self-factorization-free case of the two-wall-weight theorem never occurs at these lengths.

## Precisely what remains in the normalized two-weight slope

Now let A have rank three, and suppose a nonrigid B has dim Ext^1(B,B)=1, as under b_1(A)<=1. Let B,E be distinct, sufficiently large Hom-orthogonal bricks. Their two-simple wide model has at most one nonloop arrow in each direction, so Ext^1(B,E) and Ext^1(E,B) have dimension at most one. Write H_-(E)=dim Hom(E,tau B), H_+(E)=dim Hom(tau-inverse B,E), and define t=length(E)/length(B). The previous estimates give positive uniform constants c_0,C_0 depending only on A with
```
c_0 t <= H_-(E)/(r_B-1) <= C_0 t,
c_0 t <= H_+(E)/(s_B-1) <= C_0 t.
```
Thus the ratio of these normalized *ordinary* translated Hom dimensions stays in a fixed compact subinterval of the positive real line.

The integral weights in the November 27 16:37 wall theorem also involve the canonical tau-rigid lift M and tau-inverse-rigid lift N of B. Both are faithful because B is a faithful quotient of M and submodule of N. A faithful tau-rigid module M has pd M<=1: if d_2 were nonzero its nonzero algebra entry would have a nonzero action on M; the displayed factorization dimension at B=E=M would contradict tau-rigidity. Dually id N<=1. Thus the full charge pair a(E), b(E) satisfies the two-sided estimates
```
a(E)/(r_B-1) = dim Ext^1(M,E) + epsilon_- t,
b(E)/(s_B-1) = dim Ext^1(E,N) + epsilon_+ t,
c_0 <= epsilon_-,epsilon_+ <= C_0.
```
In particular the projective slopes, after this B-dependent normalization, are bounded above and away from zero uniformly in B,E if and only if
```
[t + dim Ext^1(M,E)] / [t + dim Ext^1(E,N)]
```
is so bounded. Any escape now entails an unbounded imbalance of actual ordinary extension spaces for an ambient projective-dimension-one, respectively injective-dimension-one, faithful lift. No further factorization through injectives or projectives contributes to this residual problem. Boundedness of ratios alone would still allow arbitrary many different rational slopes inside an interval.

The weights themselves align uniformly with the lift rays at a quantitative rate. Indeed ||g(B)|| and ||cog(B)|| are O_A(length B) by the bounds for the first projectives and injectives. Hence u/(r_B-1)=g(M)+O_A(1/length(Omega^2 B)), and v/(s_B-1)=-cog(N)+O_A(1/length(Omega^(-2)B)). Disjoint terms of the minimal tau-rigid presentation give ||g(M)||>=c_A length M; similarly ||cog(N)||>=c_A length N. The directions of u,v therefore differ from those of the appropriate lift rays by O_A(1/(length M length(Omega^2 B))) and O_A(1/(length N length(Omega^(-2) B))) respectively. Since length M,length N are at least length B, these errors tend to zero.

## A bipartite graph from the top and socle partition

This statement holds on the whole sufficiently large brick set over any E-finite rank-three A over an algebraically closed field. No quotient-minimality or bound on self-extensions is required. Form the graph with an edge precisely for two-way Hom-orthogonality. It is bipartite, and its colors can be read off from the two canonical lifts. On each edge the direction of change in each of two ordinary dimension ratios is fixed by the color at its initial brick.

Indeed every sufficiently large B has each ordinary simple in precisely one of its top and socle. Every nonzero weight semistabilizing B has strictly positive coordinates on its top and strictly negative coordinates on its socle. Non-strict signs follow by the simple objects, and equality at any vertex is excluded by the full wide generation of eB in the complementary rank-two corner: the weight would descend to that corner, and restriction preserves semistability at weights supported there. These are the November 27 15:55 note on bounded corner bricks and its consequence of pair generation. Distinct orthogonal large bricks B,E are jointly stable at a nonzero weight so have the same partition.

Order the two other labels j,k for each possible label i occurring as singleton top or socle. Take singleton top i, with positive and negative projective multiplicity vectors of the canonical lifts written
```
g(M_B)=(m_0,-m_j,-m_k),       -cog(N_B)=(n_0,-n_j,-n_k).
```
All six displayed magnitudes are strictly positive by the top/socle and first-syzygy result and its dual. For l=j,k put D_l=B_i E_l-E_i B_l, using vertex dimensions. Since the two weights evaluate on B as 1,-1 respectively, and no map goes from M_B to E or from E to N_B, substitution gives
```
m_j D_j+m_k D_k = E_i+B_i dim Hom(E,tau M_B),
n_j D_j+n_k D_k = -E_i-B_i dim Hom(tau-inverse N_B,E).
```
The first is strictly positive and the second strictly negative. So Delta_B=m_j n_k-m_k n_j cannot vanish at a nonisolated B. Solving these two equations, D_j has the sign of Delta_B and D_k the opposite sign. Quantitatively,
```
|E_j/E_i-B_j/B_i| >= (n_k+m_k)/(|Delta_B| B_i),
|E_k/E_i-B_k/B_i| >= (n_j+m_j)/(|Delta_B| B_i).
```
At E the same two minors with B and E reversed have the opposite signs. Thus sign Delta is a two-coloring; isolated vertices need no prescribed sign. If the common stability weight has t=(-phi_j)/(-phi_k)>0, then t= -D_k/D_j, lying strictly between m_j/m_k and n_j/n_k. For singleton socle apply the construction to the opposite algebra and the dual bricks. In particular no odd cycle of sufficiently large orthogonalities is possible, even if all vertices are rigid. A sequence of near-gap crossing partners cannot run from below a fixed brick ratio to above it; in the weight-plane picture a triangle with three distinct walls jointly stable in pairs is impossible (and similarly for odd circuits of genuine joint-stability crossings). Endpoint incidence where a label is only semistable does not entail Hom-orthogonality.

The normalized-slope comparison does not require the single-generator or nonrigidity assumptions after increasing the finite exception list. The self-extension dimension of every E-finite brick is bounded by the fixed cocenter excess, by the wall-brick trace theorem. Thus r_B-1 differs from the injective-factorization dimension by the uniformly bounded integer dim Ext^1(B,B)-1; the factorization dimension is at least gamma length(B) since the second syzygy is nonzero. The dual statement for s_B-1 is identical. The cross-extension bound one only uses rank-two E-finiteness of the wide model. All of the comparabilities, the ordinary Ext reduction for the lift ratio, and the angular error bounds follow for all sufficiently large pairs in the rank-three quotient-minimal candidate.

For the alternating relative-simple chains B_i in f and D_i in t at a missing weight, their induced Hom-orthogonality graph is exactly the one-way infinite path B_1,D_1,B_2,D_2,... . The November 18 18:41 argument gives Hom(B_i,D_j)=0 precisely for j=i or i-1, and embeddings and surjections give nonzero maps between distinct members on either same side. Thus all sufficiently late B_i have one color and all sufficiently late D_j the other. Every extra stable partner along an arc labeled D_j has the color of B_i; the partners of the single D_j form an independent set, since three pairwise orthogonal nonsimple bricks are impossible. Arbitrarily many such partners on one arc do not give an odd cycle.

For all i,j sufficiently large, including wholly nonadjacent indices, the common two-sided Hom-perpendicular of B_i and D_j contains no nonzero finite module. Otherwise take a nonzero endomorphism of such a module of minimum vector rank. Its image E is a brick, by composing any endomorphism of E with the natural quotient and inclusion. As both a quotient and submodule of the given object, E is two-sided orthogonal to both B_i and D_j. Only finitely many bricks have length below the coloring threshold, and each of them has just finitely many two-sided orthogonal brick partners by the rank-three pair-generation theorem. Choosing i,j large therefore makes E a colored brick. It would have to be the opposite color to both B_i and D_j, impossible. In particular an odd-cycle approach using the known wall arcs must derive an additional joint orthogonality linking different stars; the already constructed arcs alone carry no such contradiction.
