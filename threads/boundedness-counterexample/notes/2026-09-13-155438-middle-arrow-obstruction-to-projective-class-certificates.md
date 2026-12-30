# A middle-arrow differential obstructs projective-class ordering certificates

Date: 2026-09-13T15:54:38+09:00
Agent: /root
Status: proved/agent

## The family and the precise obstruction

Let k be any field and r≥1. Let A_r have arrows

    f:0→1, h:2→3, g:0→3, t_1,...,t_r:1→2

and relations f t_i=t_i h=0. Write P_i for its indecomposable right
projectives. Consider the following nine complexes, with nonstalk terms
in cohomological degrees zero and one:

    P_0, P_1, P_2, P_3,
    F=(P_1 --f→ P_0), G=(P_3 --g→ P_0), H=(P_3 --h→ P_2),
    C=(P_1⊕P_3 → P_0⊕P_2), differential [[f,0],[g,h]],
    T_r=(P_2 → P_1^r), differential (t_1,...,t_r).

Matrices act on rows. These are indecomposable presilting complexes with
degree-zero endomorphism ring k. For the first eight this follows from
the [ten-object calculation](2026-09-13-151449-graded-tensor-word-ordering.md).
For T_r its self-Hom complex has degree-zero term k⊕M_r(k), degree-one
term M_r(k), and no degree-minus-one term. Its differential is, after
identifying the arrow basis, (a,B)↦B−aI. It is surjective with scalar
kernel, proving the assertion over every field.

Let v_X be the projective class of X, with convention
v_X=[X^0]−[X^1] in the basis e_i=[P_i]. For nonzero total graded Hom set

    d(X,Y)=max{q:Hom_K(X,Y[q])≠0}.

There is no rational 4×4 matrix B and rational potential φ_X satisfying
all three requirements:

1. K_XY=v_X^T B v_Y vanishes whenever total graded Hom from X to Y is zero;
2. K_XX≠0 for every X;
3. d(X,Y)>φ_Y−φ_X for every distinct X,Y with K_XY≠0.

These requirements would give a tensor-power rank bound: tensor the
projective vectors and the fitting matrix, then order compatible words
by shift minus total potential. The nonzero matrix entries would lie
strictly above the diagonal, apart from the nonzero diagonal itself.
Its rank would be at most 4^t and at least the number of words. Thus the
obstruction concerns a specific natural extension of the previous
graded-ordering proof. It is not an impossibility theorem for arbitrary
rank-four fitting matrices, reference categories, or other proofs of
Boundedness.

## Zero Hom forces the Euler form

The projective classes are

    v_F=−e_0+e_1, v_G=−e_0+e_3, v_H=−e_2+e_3,
    v_C=v_F+v_H, v_T=−r e_1+e_2.

Zero Hom between projective stalks forces B to have the form

    B = [[a,0,0,0],
         [b,c,0,0],
         [0,d,e,0],
         [f,0,g,h]].

Here f,g,h in the matrix denote scalar entries, not the named arrows.
The following total-Hom vanishings then give the listed equations:

| Vanishing | Equation |
| --- | --- |
| RHom(F,P_0)=0 | b=a |
| RHom(P_1,F)=0 | c=b |
| RHom(H,P_2)=0 | g=e |
| RHom(P_3,H)=0 | h=g |
| RHom(G,P_0)=0 | f=a |
| RHom(P_3,G)=0 | h=f |
| RHom(T_r,P_1)=0 | d=r c |

Each of the first six Hom complexes is k mapped isomorphically to k
by composition with the named arrow. The final Hom complex is k^r
mapped isomorphically to the span of t_1,...,t_r. These are exact
identities, independent of the characteristic.

Consequently

    B=a C_r,   C_r=[[1,0,0,0],
                   [1,1,0,0],
                   [0,r,1,0],
                   [1,0,1,1]].

C_r is the matrix of the Euler pairing on projective classes, in the
source-row convention. Nonzero projective diagonal entries force a≠0.
Without T_r the same argument leaves d free; setting d=0 is precisely
the deletion-of-middle-arrows form used in the earlier proof. The new
complex removes that freedom.

## The two incompatible ordering inequalities

Direct calculation gives

    Hom_K(F,C[q]) = k   if q=0,  and zero otherwise;
    Hom_K(C,F[q]) = k^r if q=−1, and zero otherwise.

For F→C, the Hom complex is k²→k in degrees zero and one, with map
(a,b)↦a−b. For C→F its degree-minus-one term is the span of the
t_i, with zero differential by the defining relations. Its differential
from degree zero to degree one is the invertible map
(a,b)↦(a−b,−b) in the f,g basis. This verifies the asserted profiles
over every field, without extrapolating a finite-field computation.

The forced fitting matrix therefore has

    K_FC=a, K_CF=−r a, d(F,C)=0, d(C,F)=−1.

Both entries are nonzero in Q. Requirement 3 would give

    0>φ_C−φ_F,    −1>φ_F−φ_C,

whose sum is impossible. This proves the obstruction. In particular,
it applies to every larger pool containing these nine objects.

## Enlarged-pool computations and remaining gap

Over GF(2), with r=2, add to the previous ten-object pool the usual
two-arrow Kronecker complexes

    K_m-up:   P_2^m → P_1^(m+1),
    K_m-down: P_2^(m+1) → P_1^m,       m=1,2.

Their matrices have t_1 on the main diagonal and t_2 on the adjacent
diagonal. In particular K_1-up=T_2. The resulting fourteen-object pool
has no five-member presilting family after arbitrary shifts, and its
unshifted tensor-square pool has maximum presilting count exactly
sixteen. A shifted search retaining at least eight of the sixteen
projective tensor stalks is also negative. These are finite, field-
specific computations; exact inputs, scopes and commands are in the
[computation record](../../../results/boundedness-counterexample/middle-arrow-tensor-pool.md).

The alternative comparison with the full hereditary path algebra on the
same quiver fails: G acquires r-dimensional positive self-Hom from the
long paths f t_i h. Thus retaining the same differential shapes while
removing the relations does not give an exceptional reference family.

The unrestricted-shift tensor-square solver did not finish. The later
[graded Euler argument](2026-09-13-160834-graded-euler-ordering-with-middle-arrow-complexes.md)
nevertheless excludes every tensor power and all shifts of this
fourteen-object pool over every field. It uses a polynomial-valued
pairing, outside the constant rational bilinear forms excluded here.

## Canonical implications

Universal Boundedness remains open. The earlier all-power theorem still
applies to its ten-object pool, but its projective-class fitting method
cannot cover even the enlargement by T_r. The later graded Euler
argument supplies a different certificate for the fourteen-object
enlargement without invalidating this obstruction.
