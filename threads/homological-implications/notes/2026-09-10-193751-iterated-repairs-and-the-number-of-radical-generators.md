# Iterated repairs and the number of radical generators

Date: 2026-09-10T19:37:51+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; complete independent proof audits by /root/fresh_gsc_route and /root; the root calculation in section 7 was independently checked by both route agents
Scope: finite-dimensional algebras over any field. All modules are finite left modules.

For an endomorphism alpha of M and a projective epimorphism p:P->M, call

    K(alpha,p)=ker[(alpha,p):M direct-sum P -> M]

its repair. At each subsequent step one may remove projective summands, choose a nonzero nilpotent stable endomorphism of the remaining module, and repair again. The stable endomorphism ring means endomorphisms modulo maps factoring through finite projectives.

For SINGLE-ENDOMORPHISM repairs, the exact minimum number of steps can be arbitrarily large even when every module involved has projective dimension one. The epsilon-chain family nevertheless admits an explicit successful iteration. A separate countertest shows that repairing an entire radical basis SIMULTANEOUSLY need not produce a stable brick or decrease the dimension of its stable endomorphism ring. The lower bound for single repairs is not asserted for repeated simultaneous repairs.

## 1. The chosen map dies stably, and repairs depend on its stable class

Let beta:P->P lift alpha, so p beta=alpha p. The natural induced endomorphism of K=K(alpha,p) is the restriction of diag(alpha,beta). It factors through P. Indeed the map

    P -> K,       y |-> (-p y,beta y)

lands in K, and its composite with K->P, (x,y)|->y, is

    (x,y) |-> (-p y,beta y)=(alpha x,beta y).

Thus this induced map is ZERO in End_st K. Any next nonzero stable radical map is a new choice; one cannot silently continue the original map by its natural lift.

The stable isomorphism type of K depends only on the stable class of alpha and on M up to stable isomorphism. Here are explicit comparisons. If alpha'-alpha factors through a projective, that factorization lifts through the epimorphism p, giving alpha'-alpha=p h for some h:M->P. The automorphism

    (x,y) |-> (x,y+h x)

of M direct-sum P compares the two epimorphisms and identifies their kernels. If p':P'->M is another projective epimorphism, adding both projectives and lifting p' through p gives

    K(alpha,p) direct-sum P' isomorphic to
    K(alpha,p') direct-sum P.

Finally, adjoining a projective summand Q to M and replacing alpha by diag(alpha,0), with projective epimorphism diag(p,id_Q), adds only Q to its repair kernel. Stable equivalences between finite modules can be expressed by adjoining projectives and ordinary isomorphisms. These comparisons justify choosing convenient representatives and deleting projective summands at every step below.

If pd M=d is finite and positive, and the stable class of alpha is nilpotent, then pd K=d. The exact source long sequence gives

    Ext_A^d(K,A)=coker[alpha*:Ext_A^d(M,A)->Ext_A^d(M,A)].

The module on which alpha* acts is nonzero, and alpha* is nilpotent. Its cokernel is therefore nonzero, while the standard dimension inequality gives pd K<=d. This is the already checked HI132 preservation argument.

## 2. A complete scalar calculation in a triangular algebra

Let R be a finite-dimensional COMMUTATIVE local k-algebra, with maximal ideal m and residue field kappa. Let Lambda be the algebra of representations of one arrow over R, equivalently k(0->1) tensor_k R. Write its projectives as

    P=(R --id-> R),       Q=(0 -> R).

For a column f=(f_1,...,f_r)^t with all entries in m, put

    M_f=(R --f-> R^r),       I=(f_1,...,f_r) in R.

The empty column is permitted: M_empty=(R->0). The actual minimal projective cover is

    P direct-sum Q^r -> M_f,
    identity at vertex 0, and (f,I_r):R direct-sum R^r->R^r
    at vertex 1.

Its kernel is Q, embedded at vertex 1 by z|->(z,-f z). In particular pd M_f<=1.

An endomorphism of M_f is a pair (a,B), with a in R and B in Mat_r(R), satisfying Bf=fa. Source projection gives the SURJECTIVE ring homomorphism

    End_Lambda(M_f) -> R/I,       (a,B) |-> a mod I.    (1)

It is onto because (a,aI_r) is an endomorphism for every a, by commutativity of R. Its kernel is exactly the projective-factor ideal:

* A factorization through P has the form (c b f, f c b), where b is a row and c is a scalar. Its source coefficient lies in I. Such factorizations supply every coefficient in I.
* A factorization through Q has zero source coefficient.
* Conversely, if a is in I, choose a row b with b f=a. Subtract the P-factor (a,f b). The remaining pair is (0,B-f b), with (B-f b)f=0. It factors through Q^r: use B-f b as the map into its vertex-1 space and the identity as the map back.

Therefore

    End_st-Lambda(M_f) isomorphic to R/I.              (2)

Since I is proper, this ring is nonzero and M_f is not projective. Thus pd M_f=1, including the empty column.

Redundant generators in f can be removed by an invertible row operation over R, leaving a minimal generating column f_min and zero coordinates. Accordingly

    M_f isomorphic to M_(f_min) direct-sum Q^s.

The first summand is indecomposable. To see this directly, a minimal list f_min is a kappa-basis of I/mI. The equation Bf=fa implies

    B mod m = (a mod m) I_r.

If a is a unit, both a and B are invertible, and the pair is invertible. If a is in m, both components are nilpotent. Thus End(M_(f_min)) is local. The empty case is End(M_empty)=R. Since (2) is nonzero, this unique nonprojective indecomposable summand is projective-free.

## 3. Every repair adds exactly one ideal generator

Every stable endomorphism in (2) is represented by scalar multiplication a on both vertex spaces. A stable radical element can be represented with a in m, so this representative is an actual nilpotent endomorphism.

Repair it with the cover in Section 2. At vertex 0, write a kernel element as (x,-a x). At vertex 1 write the free kernel coordinates as (v,z) in R^r direct-sum R; the remaining cover coordinate is -a v-fz. The arrow sends

    x |-> (f x,-a x).

Consequently the ACTUAL repaired module is

    K(a,p) isomorphic to M_(f_1,...,f_r,-a).            (3)

By Section 1, this determines every repair of the same stable endomorphism, with every choice of projective epimorphism, up to projective summands. If one first removes the projective summands of M_f, the same stable comparison applies. Hence all iterated repairs starting with M_empty are controlled by the ascending sequence of ordinary ideals

    I_0=0,       I_(j+1)=I_j+(a_(j+1)),
    End_st M_j = R/I_j.                               (4)

At every stage there is exactly one nonprojective indecomposable summand, and its projective dimension is one. A nonzero radical stable choice means a_(j+1) is in m but not I_j. There is no hidden different high-pd summand to select instead.

A quotient R/I_j is a division ring exactly when I_j=m. Let

    e(R)=dim_kappa(m/m^2).

Any ideal generated by j elements and equal to m requires j>=e(R). Conversely a minimal generating set of m gives e(R) successive nonzero radical choices and reaches the residue field. Thus the MINIMUM number of single-endomorphism repairs required to obtain a stable brick from M_empty is exactly e(R).

In particular this minimum has no bound depending only on pd M.

## 4. Arbitrarily long optimal repair sequences at finitistic dimension one

First, the algebra Lambda=k(0->1) tensor R has findim Lambda=1 for EVERY finite-dimensional commutative local R, whether or not it is Frobenius. Indeed every finite-dimensional local R is right Kasch: its unique simple right type occurs in the nonzero right socle. The HI132 criterion therefore gives findim_left R=0. Restriction to each vertex sends Lambda-projectives to R-projectives. Hence a finite-pd Lambda-module (X->Y) has R-projective, and therefore free, vertex modules X and Y. Its usual arrow presentation

    0 -> (0->X) -> (X --id->X) direct-sum (0->Y)
      -> (X->Y) -> 0

has projective kernel and middle term: the epimorphism is identity at vertex 0 and (f,id_Y) at vertex 1, where f:X->Y is the module's arrow. Thus pd<=1. The module (R->0) from Section 2 has pd exactly one, proving equality.

For a linear-dimensional countertest, take

    R_e=k[x_1,...,x_e]/(x_1,...,x_e)^2,
    Lambda_e=k(0->1) tensor_k R_e.

Then dim R_e=e+1, e(R_e)=e, and

    dim_k Lambda_e=3(e+1),       findim Lambda_e=1.

The module X_e=(R_e->0) requires at least e single-endomorphism repairs to become a stable brick, and the e coordinate choices attain this minimum. This is the exact ideal calculation of Section 3; no Frobenius hypothesis is involved.

The same obstruction also occurs in the commutative Frobenius subclass. For each e>=1 take instead

    R'_e=k[x_1,...,x_e]/(x_1^2,...,x_e^2),
    Lambda'_e=k(0->1) tensor_k R'_e.

The algebra R'_e has dimension 2^e. The coefficient of x_1...x_e gives a nondegenerate symmetric associative pairing: each square-free monomial pairs with its complementary monomial. This works in every characteristic. Thus R'_e is a commutative local Frobenius algebra with e(R'_e)=e and residue field k.

Here the already source-checked HI92 Frobenius-transport theorem independently gives

    dim_k Lambda'_e=3 times 2^e,
    findim Lambda'_e=findim k(0->1)=1.

Again (R'_e->0) requires exactly e optimally chosen repairs. In BOTH families all intermediate nonprojective indecomposable modules have projective dimension one, and formula (4) gives their complete stable endomorphism rings.

Already e=2 refutes the proposed bound of at most pd M steps for EVERY possible first nonzero radical choice: m=(x_1,x_2) is not principal, so no quotient R_e/(a) with a in m is a division ring. More generally no bound depending only on pd M can work for this operation.

This does not refute existence of finite-pd stable bricks at the top finitistic dimension. Indeed the final module is such a brick. It also does not rule out a construction which repairs several generators simultaneously. The countertest has finitistic dimension one throughout, and gives no FDC counterexample.

## 5. Exact success of iteration in the epsilon-chain family

Return to the HI132 family B_n=A_n tensor R, where R=k[epsilon]/(epsilon^2), n>=1, and A_n is the radical-square-zero line 0->1->...->n. For a<=b, let M_[a,b] have R at vertices a,...,b, multiplication by epsilon along the intervening arrows, and zero elsewhere.

The same minimal covers used below give the actual syzygies

    Omega M_[a,b] isomorphic to M_[a+1,b+1]     if b<n,
    Omega M_[a,n] isomorphic to M_[a+1,n]       if a<n.

Indeed the cover is identity at a. At each internal vertex its kernel is the graph z|->(z,-epsilon z) of (epsilon,1), and when b<n there is one outgoing copy of R at b+1. Each kernel arrow is -epsilon, whose signs are removed successively. The final module M_[n,n] is projective, while all preceding covers have nonzero kernels. Thus, directly from these minimal resolutions,

    pd_(B_n) M_[a,b]=n-a,                              (5)

This also agrees with the independent HI92 cycle criterion: its central-epsilon complex is acyclic with cycle direct sum_(i=a)^b S_i. The ordinary endomorphism algebra consists of tuples with common scalar residue. Projective-factor maps at adjacent vertices supply exactly the adjacent radical pairs (epsilon,epsilon). At b=n the terminal projective also supplies epsilon in the last coordinate. A projective meeting only the left boundary contributes zero to composites, and if b<n the outgoing identity in the boundary projective forces every map into it to be zero. It follows that

    End_st M_[a,b]=k[eta]/(eta^2)       if b<n,
                  k                    if b=n and a<n.

The case a=b=n is projective and is excluded from stable-brick statements. These modules are indecomposable, since their ordinary endomorphism rings are local.

Suppose b<n. Choose the radical endomorphism alpha which is epsilon at the LEFT endpoint a and zero elsewhere. It is nonzero stably: the left endpoint vector is not in the span of the adjacent pairs. Use the actual minimal cover direct sum_(i=a)^b P_i. The cover is identity at a and has map (epsilon,1) at each internal vertex.

For b=a the repair is M_[a,a+1], up to changing the sign of one arrow. For b>a, its kernel has rank one at a and b+1 and rank two at the internal vertices. In appropriate free coordinates its arrows are epsilon times

    (1,-1)^t,        diag(1,-1),...,diag(1,-1),
    (0,-1).

At the j-th internal vertex, j=1,...,b-a, choose the basis

    (1,(-1)^j)^t,        (1,0)^t.

These bases split the representation into a full interval and its interior interval; the terminal nonzero scalar is removed by rescaling. Thus over EVERY field the actual kernel is

    K(alpha,p) isomorphic to
        M_[a,b+1] direct-sum M_[a+1,b],                 (6)

with an empty second interval interpreted as zero. By (5) the two projective dimensions are n-a and n-a-1. Therefore there is a unique indecomposable summand retaining the original projective dimension.

Starting at M_[0,0], choosing these endpoint maps and following the unique top-pd summand produces M_[0,1],...,M_[0,n]. The last is the stable brick already constructed in HI132. This gives an explicit successful sequence of exactly n steps. Section 4 shows why that numerical pattern cannot be generalized to a bound by projective dimension alone.

## 6. The lower-projective-dimension quotient sees less than stable endomorphisms

For a<b<n, put d=n-a. The radical class of End_st M_[a,b] also has a representative which is epsilon at the RIGHT endpoint b: adjacent projective-factor pairs identify it with the left endpoint class up to sign.

This right endpoint map factors through X_b, the module with R at vertex b only. The map M_[a,b]->X_b is epsilon at b; the map back is the identity there. The incoming boundary condition follows from epsilon^2=0. Formula (5) gives

    pd X_b=n-b <= d-1.

Thus every stable radical class factors through a module of strictly smaller finite projective dimension. Modulo ALL maps factoring through finite modules of pd<=d-1, the endomorphism ring is k: that ideal contains the radical, but cannot contain an invertible endomorphism, because such a factorization would make M_[a,b] a summand of a lower-pd module.

This relative division ring is not an ordinary stable division ring. The latter is still the dual numbers whenever b<n. The family supplies an exact instance of the distinction root proposed, but no general theorem that such a relative quotient is division. In Section 4, where d=1 and lower-pd means projective, the quotient remains R_e/I_j until at least e repairs have occurred.

## 7. Repairing the entire radical basis simultaneously can enlarge stable endomorphisms

The construction and calculation in this section are due to /root, with independent full checks by /root/fresh_gsc_route and /root/fresh_arc_route.

Let R=k direct-sum V with V^2=0, dim_k V=e>=2, and basis x_1,...,x_e of V. Work over Lambda=k(0->1) tensor R with the projectives P=(R --id->R), Q=(0->R), and X=(R->0). Here pd X=1 and End_st X=R. The x_i form the ENTIRE stable radical basis.

Use its simultaneous map, together with the projective cover p:P->X:

    (x_1,...,x_e,p):X^e direct-sum P -> X.

At vertex 0 its kernel has coordinates u in R^e and P-coordinate -f u, where f=(x_1,...,x_e). At vertex 1 the kernel is the copy R from P. Rescaling its sign identifies the actual kernel with

    N=(R^e --f-> R).                                  (7)

This is a ROW presentation, in contrast with the columns in Sections 2-3. An endomorphism of N is a pair (B,c) in Mat_e(R) direct-sum R satisfying fB=cf. Comparing the coefficients of the independent x_i gives B_0=c_0 I_e for their scalar parts. Therefore

    End_Lambda N = k direct-sum [Mat_e(V) direct-sum V],

with square-zero radical of dimension e^3+e. This ring is local.

Every projective-factor endomorphism is a sum of factors through P and Q, which are exactly the following subspaces.

* A map N->P has source row b f and target scalar b. A map P->N has source column u and target scalar f u. Their composites are (v f,fv), where v is the scalar part of ub in k^e. This subspace has dimension e, since v f=0 implies v=0.
* A map N->Q has a target scalar annihilating every x_i, hence lying in V. Its composites through Q are exactly (0,z), z in V, another e-dimensional subspace.

The two subspaces intersect trivially, since a member of the first with zero matrix component has v=0. All finite projectives are sums of P and Q. Hence the complete stable endomorphism algebra is

    End_st-Lambda N = k direct-sum k^(e^3-e),          (8)

again with square-zero radical. The minimal projective cover P^e direct-sum Q->N is identity at vertex 0 and (f,1) at vertex 1. Its kernel is Q^e. Thus pd N<=1, and the nonzero stable endomorphism ring makes N nonprojective. Since its ordinary endomorphism ring is local, N is indecomposable and projective-free, of projective dimension exactly one.

At e=2, the initial stable endomorphism ring has dimension three and the simultaneous repair has stable endomorphism ring of dimension seven. This refutes both a one-step stable-brick conclusion and a strict stable-endomorphism-dimension descent for repairing the whole radical basis. It does not assert anything about iteration of simultaneous repairs or about different constructions using several maps.

## 8. Evidence and unresolved scope

The current HI132 proof and the source-matched HI92 cycle/Frobenius statements were read before this continuation. All new statements are proved by the displayed ordinary module maps; no literature classification, QPA computation, finite-field counting or finite approximation hypothesis is used.

The result excludes a bound by projective dimension for iteration of SINGLE radical-endomorphism repairs, even when the algebra has finitistic dimension one. It classifies the remaining stable endomorphisms exactly in that countertest and explains both the successful epsilon-chain iteration and its lower-pd factorization. The separate simultaneous calculation refutes one-step extraction and dimension descent even when every stable radical basis element is used at once. Neither test establishes the unrestricted FDC-to-stable-brick reduction, a termination theorem for repeated simultaneous repairs, or termination for arbitrary finite-pd modules.

## Canonical implications

Claim 132 records the exact single-endomorphism iteration and the separate simultaneous-repair obstruction. The finite-pd stable-brick reduction and the classical campaign goal remain open. The first scope is an optimal number of steps in explicit finite algebras; it is not a nontermination result for a fixed algebra. No publication novelty is asserted.
