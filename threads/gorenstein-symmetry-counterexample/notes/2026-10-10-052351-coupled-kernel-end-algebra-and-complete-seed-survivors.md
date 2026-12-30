# The ordinary coupled G-repair has finite-global-dimension end algebra

Date: 2026-10-10T05:23:51+09:00
Agent: /root; constructing proof by /root/cotilting_construction
Constructing agent: /root/cotilting_construction
Evidence: proved/agent; not independently audited or owner-checked.
The exact arithmetic in section 6 is the parent /root's construction computation.
No QPA calculation or new module-matrix allocation is used here.

## 1. The ordinary generator and the retained extensions

Use the modules, actual inclusions, and universal extensions of
[the ordinary cosyzygy and extension construction](2026-10-10-051833-ordinary-cosyzygy-and-coupled-kernel-repair.md). Write

    L_P = A tensor P65,
    Z = Z1,
    W_(l,w) = P_l tensor w,  w in U15,
    0 -> Z^(G_l) -> Y_(l,w) -> W_(l,w) -> 0,
    H_Y = M1 direct_sum L_P direct_sum all_(l,w) Y_(l,w).

Here A is the rational25-dimensional algebra, P65 is the first-p-word
family, U15 is the Boolean(j,u)-word family excluding j^4, and
(G_1,G_2,G_3)=(1,2,4). The source note specifies the extensions by literal
ordinary pullbacks. In particular no derived object has been substituted
for an ordinary module. There are243 indecomposable summands. Their total
module dimension is

    dim H_Y = 15788 + 25*1215 + 25*65 + 15*(1+2+4)*320
            = 81388.

The ordinary algebra R=End_Gamma(H_Y) and its opposite have finite global
dimension. The proof below is through actual trace quotients; it does not
assume that the nonselforthogonal generator defines a fully faithful
module-realization functor.

All positive Ext between the displayed families vanish except the
following45-by-3 incoming block, with columns the E,F,Z summands of M1:

    Ext2(Y_(l,w),M1) = (5 F_l, F_l, 0),
    Ext3(Y_(l,w),M1) = (E_l, 0, 0),

where F=(1,1,1) and E=(3,2,1). In addition

    Hom(Y_(l,w),M1)=Ext1(Y_(l,w),M1)=0.

Thus the actual ordinary source-row Hom matrix is obtained from the full
Euler matrix by setting precisely this45-by-3 block to zero. These
higher-Ext groups are retained in the derived ordinary-mirror test.

## 2. The Z-trace is an actual hereditary ideal

The exceptional module Z is the staircase of the two-term inclusion
Omega G -> P1. It has dimension320 and End(Z)=k. For every summand X
of H_Y, the actual evaluation

    Z tensor Hom(Z,X) -> X                                      (1)

is a monomorphism. This can be checked without forming the end algebra:

* For the three M1 summands it is the specified inclusions of35,7,1
  copies of Z, obtained by taking the first cosyzygy of the degreewise
  split universal-extension sequences for T.
* For Y_(l,w) it is its defining inclusion of G_l copies of Z. Applying
  Hom(Z,-) to its defining sequence proves that these are all maps.
* Among L_P the only nonzero target is D0(P1), namely the auxiliary
  word p j^3 with coefficient P1. Its Hom space is one-dimensional and
  the map is the ordinary inclusion

      (Omega G -> P1) -> (P1 --1--> P1).

  To see that there are no additional targets, the outgoing first-p
  evaluation formula forces its last p-position to be1, and hence the
  word p j^3. The coefficient is a map P1->P_l, which vanishes unless
  l=1. In all other cases the evaluation domain is zero.

Let e be the primitive idempotent of R corresponding to Z. Formula(1)
implies that composition

    Re tensor_(eRe) eR -> ReR

is injective: in each source-target block use a basis of Hom(Z,target),
and the monic evaluation makes its coefficients independently zero.
It is surjective by definition. Since eRe=k, the ideal ReR is projective
as a left R-module and e rad(R)e=0. It is a heredity ideal.

For every summand X of H_Y one also has Ext1(X,Z)=0. For M1 and L_P this
is selforthogonality of H65^1; for the Y family the mutation triangle
actually gives RHom(Y,Z)=0. It follows that the quotient R/ReR is the
ordinary end algebra of the trace quotients

    Xbar = X / tr_Z(X).                                        (2)

Indeed an ordinary map Xbar->Ybar lifts to X->Y by Ext1(X,Z)=0; the
kernel consists exactly of maps factoring through copies of Z. The trace
is functorial, so these identifications respect multiplication.

## 3. Identify every quotient in(2)

For the Y family, (2) gives exactly W_(l,w).
For the one affected L_P summand it gives

    D0(P1)/Z = G4 := G tensor j^4.

All other L_P summands are unchanged. The M1 quotient has two nonzero
summands, denoted F2 and E1:

    F2 = (M1)_F / Z^7,
    E1 = (M1)_E / Z^35.

In the old-line coordinates F2 is the projective resolution of F at
vertices0,1,2:

    P3^3 -> P2^3 -> P1.

The other quotient fits the actual degreewise split sequence

    0 -> F2^5 -> E1 -> Eres1 -> 0,

where Eres1 is the projective resolution of E at vertices1,2,3. In
particular the vertex0 terms of F2,E1 are P3^3,P3^15 respectively.
These statements follow by taking cokernels of the actual inclusions
in section2, or by the snake lemma on the original universal-extension
sequences. The Z summand itself has zero quotient.

The module G4 is an ordinary Hom-sink in the remaining quotient
collection: it has no outgoing maps to any other summand. For L_P this
is the factor Hom(j,p)=0 at its first p. For W it is Hom(j,u)=0 at a u
factor. For E1,F2 it follows from their vertex0 terms and
Hom_A(G,P3)=0. The latter vanishing is immediate from the projective
cover P1->G and Hom_A(P1,P3)=0. Finally End(G4)=End_A(G)=k.

## 4. Finite global dimension after both quotients

First apply the same Z-trace construction only to

    H65^1 = M1 direct_sum L_P.

Its ordinary end algebra has finite global dimension, because H65^1 is
selforthogonal and generates the same admissible smooth subcategory as
the completed H65 construction. Its Z-ideal is the heredity ideal just
proved. Hence its trace quotient has finite global dimension. This
quotient is the ordinary end algebra of

    E1 direct_sum F2 direct_sum (L_P minus D0(P1)) direct_sum G4.

Removing the Hom-sink G4 is a triangular homological quotient, so

    R_base = End(E1 direct_sum F2 direct_sum
                 (L_P minus D0(P1)))

has finite global dimension.

Now restore the W family. It has no ordinary maps to R_base's generator:
W->L_P is zero by the auxiliary p-factor, and W->E1,F2 is zero because
the relevant incoming cohomology starts in degree2. Equivalently the
first old-line terms above give the same vanishing. The ordinary end
algebra of the W family is End_A(A) tensored with the directed finite
end algebra of U15, and has finite global dimension. The combined
ordinary end algebra is triangular with these two diagonals. Thus it
has finite global dimension. Finally reattach the Hom-sink G4, whose
corner is k. This proves finite global dimension of R/ReR.

A finite-dimensional algebra with a heredity ideal whose quotient has
finite global dimension also has finite global dimension. Applying this
to ReR completes the proof for R and hence R^op.

## 5. Full ordinary mirror input and its scope

Order H_Y as M1(3), L_P(195), Y(45). Its class matrix G_new has columns

    [M1] = [Dplus]-[M],
    [P_l tensor w] unchanged for P65,
    [Y_(l,w)] = [W_(l,w)] + G_l[Z].

If C_Gamma is the projective-dimension matrix, compute

    D = G_new^t C_Gamma^(-t) G_new.

The ordinary source-row Hom matrix E equals D except that rows Y and
columns M1 are zero. No other Euler-to-ordinary correction is permitted
or needed. The nonzero Euler rows in that block are, independently of w,

    l=1: (2,1,0), l=2: (3,1,0), l=3: (4,1,0).

The complete ordinary-mirror formulas use all243 columns of the forward
and reverse regular seeds, including the kernel and coupled summands.
The theorem just proved supplies the finite-global-dimension eligibility
required by those formulas.

This repair preserves the ambient thick category, but it is not an
add(common)-split replacement of the full ordinary end algebra. The
nonzero connecting isomorphism Hom(Z^(G_l),M1)->Ext1(W,M1) is the explicit
failure of that approximation. Consequently the old full-mirror derived
 equivalence cannot be used to decide this new mirror.

## 6. Exact constructing arithmetic excludes this mirror

The parent /root computed the complete ordinary input over Q:

    dim End(H_Y)=153411,
    dim ordinary mirror=380987,
    number of mirror simples=486.

Its numerical return has rank2, with an exact integer compressed factor

    N = [[-10,8],[-87,62]],
    characteristic polynomial t^2-52t+76,
    det N=76.

The complete243-column forward and reverse seeds have respectively

    (Q^2 W_first)_120 = -329383,
    ((Q^R)^2 Z_first)_0 = -261953140.

The parent owns the rational/integer certificate and its replay program.
Since N is invertible, these are permanent numerical survivors, not
merely nonzero finite prefixes. Both regular injective dimensions of the
380987-dimensional ordinary mirror are infinite. The G contribution has
been removed (numerical return rank3 has dropped to2), while the coupled
ordinary construction and its exact remaining F/E extensions remain
available for another replacement. No GSC refutation is claimed.

## Exact computation record

The [integer matrix certificate](../../../results/gorenstein-symmetry-counterexample/mutated-kernel80-mirror-euler.md) records both this coupled mirror and its full80-word predecessor. It reconstructs the theoretical dimension matrices, retains the sole higher-Ext correction, and checks an invertible rank2 return together with nonzero complete seed coordinates.

## Canonical implications

The full coupled end algebra has finite global dimension. Its380987-dimensional mirror has two infinite regular injective dimensions. The complete G-degree repair is ordinary and eligible, but its F/E channels still survive. Further repair must change those actual groups; the first mutation does not supply an asymmetric side.
