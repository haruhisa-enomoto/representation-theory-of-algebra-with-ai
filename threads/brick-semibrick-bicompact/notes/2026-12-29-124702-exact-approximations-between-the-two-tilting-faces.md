# Exact approximations between the two tilting faces at a stage

Date: 2026-12-29T12:47:02+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the algebraically closed minimum model B⊂F of Claim 95. All modules
are finite left modules unless indicated. Choose the base sufficiently
late so the stage results apply on both sides. Let S be any sufficiently
late finite stage. Use the [two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md)
and the [perpendicular classes](2026-12-16-140524-a-bipartite-embedding-with-closed-image-and-all-maximizing-submodules.md).
Write U₁,…,U_a for the negative S-simples and T₁,…,T_b for the positive
S-simples, and P_r,Q_s for their respective projective covers over S.
We use the same notation for their restrictions to B. Write

    J=ker(S⊗_B −),    G=ker Hom_B(S,−),    V={}^⊥G.

The lower and upper classical tilting modules at J,V have respective
summands X=⊕_{i=1}^a X_i and Y=⊕_{j=1}^b Y_j as in the two faces theorem.
In particular J=Fac X, G=Sub τY, V=ker Ext¹_B(Y,−) and

    J⊆t⊆Fac Y⊆V,      Y^⊥∩V=Filt_B(U₁,…,U_a).

Here t is the original positive torsion class. The formulas above are
the two faces theorem and its opposite. For example Y^⊥=Filt_B(U_r)∗G
is the opposite formula and V is quotient closed. We also have

    S⊗ᴸ_B X_i = (⊕_r P_r^{A_ir})[1],
    S⊗ᴸ_B Y_j = ⊕_s Q_s^{C_js}

for nonnegative integral unimodular matrices A,C. Write hom,ext¹ for
the k-dimensions over B.

## The two approximations

Label the complementary summands of the upper tilting by Z_r so that
Z_r covers the simple U_r in the upper heart V^⊥[1]∗V. Dually write W_s
for the complementary summands of the lower tilting which cover the
simples T_s[1] in the lower heart J^⊥[1]∗J. These are precisely the
omitted summands of the two faces construction. There are short exact
sequences over B

    0 → ⊕_r Z_r^{A_ir} → ⊕_j Y_j^{D_ij} → X_i → 0,                  (1)
    0 → Y_j → ⊕_i X_i^{E_ji} → ⊕_s W_s^{C_js} → 0.                  (2)

The epimorphism in (1) is a minimal right add Y-approximation and the
monomorphism in (2) a minimal left add X-approximation. Thus D and E
are determined by Hom_B(Y,X) as a module over End_B Y and End_B X,
respectively, by taking the corresponding minimal projective covers.

Take a minimal right add Y-approximation u_i of X_i. It is epic since
X_i∈Fac Y. Its kernel K_i belongs to V by applying Hom_B(Y,−). For any
L∈V, Ext¹_B(K_i,L)=0 since Ext¹_B(Y,L)=0 and pd X_i≤1. Thus K_i is an
Ext-projective of V, hence a sum of upper tilting summands. We have

    hom(K_i,U_r)=ext¹(X_i,U_r)=A_ir,

by the exact sequence and the two faces theorem. This computes the
multiplicities of the Z_r because the U_r are the corresponding simple
tops in the upper heart, with scalar endomorphisms.

To exclude summands of K_i in add Y, use the upper heart. The resulting
sequence 0→K_i→Y'_i→X_i→0 is exact there since all three objects lie in V.
It is a projective resolution with radical differential. Indeed an
invertible component of K_i→Y'_i would split off a summand of the
domain killed by u_i. Every simple L in the upper heart other than the
U_r is a quotient there of some T_s, by the opposite of the simple
detection assertion in the two faces theorem. Thus

    Ext¹_upper(X_i,L)=0,

by the resolution, right exactness of Ext¹_upper(X_i,−) and
Ext¹_upper(X_i,T_s)=Ext¹_B(X_i,T_s)=0. Since the differential is radical,
Hom_upper(K_i,L)=0. This proves the claimed exclusion.

Apply (1) over the opposite algebra. The corresponding lower and upper
tilting modules there have summands DₖτY_j, DₖτX_i on their two faces,
where Dₖ is vector-space duality. Projective duality shifted by one
interchanges their resolutions with the resolutions of Y_j,X_i. The
same holds for the two full tilting modules and their complements, as
in the two faces theorem. Applying this contravariant equivalence to
the triangle of (1) on the opposite side gives precisely (2), including
minimality. The triangle yields an ordinary short exact sequence since
all three resulting objects are modules.

## Induction of the complements

There are nonnegative integral matrices B₀=(b_rs) and L₀=(l_sr) with

    S⊗ᴸ_B Z_r = P_r ⊕ ⊕_s Q_s^{b_rs},
    S⊗ᴸ_B W_s = (Q_s ⊕ ⊕_r P_r^{l_sr})[1],
    b_rs=hom(Z_r,T_s),       l_sr=ext¹(W_s,U_r).

In particular each of the two full tiltings induces a projective
generator over S, with a shift on the lower side. Moreover

    A B₀ = D C,        C L₀ = E A,                              (3)
    b_rs ≥ hom(U_r,T_s),      l_sr ≥ hom(U_r,T_s).

Indeed after derived induction the middle-to-last map in (1) vanishes,
from projectives into shifted projectives. The same holds for the
first map of (2). The triangles split accordingly. As A,C have no zero
column, each individual complement induces a projective concentrated
in the indicated degree. Testing against the S-simples gives the
multiplicities by adjunction. Comparing the remaining components in
these split triangles gives (3). Finally every U_r→T_s in B-modules
can be precomposed with the projective cover Z_r→U_r in the upper
heart, since both labels belong to V. Over the opposite algebra the same argument gives the second
inequality. Equivalently T_s embeds in τW_s in the shifted lower heart
since τW_s is the injective envelope there. Thus hom(U_r,T_s) is at
most hom(U_r,τW_s)=ext¹(W_s,U_r).

## When the two hearts have a common simple

Use the shifted lower heart H₋=J^⊥∗J[−1] and the upper heart
H₊=V^⊥[1]∗V. Their intersection is J^⊥∩V, and all S-modules belong
to it. Let R_j be the top of Y_j in H₊. A column j of D is zero
exactly when R_j is a common simple, necessarily isomorphic to one
of the T_s. In that case column s of C is the j-th unit vector and
column s of B₀ is zero. In particular U_r→T_s vanishes for every r.
Dually a zero column i of E is equivalent to the corresponding simple
of H₋ being a common simple U_r. Then column r of A is the i-th
unit vector and column r of L₀ is zero.

Indeed (1) gives

    Hom_{Dᵇ(B)}(X_i,R_j[q])=0 if q≠0,
    dim Hom_{Dᵇ(B)}(X_i,R_j)=D_ij.

If column j is zero, every ordinary cohomology module M of R_j has
Hom_B(X,M)=Ext¹_B(X,M)=0, by pd X≤1. Thus M belongs to
J^⊥∩ker Ext¹_B(X,−)=Filt_B(T_s) by the two faces theorem. The
degree −1 cohomology belongs to G⊆f and must vanish. A filtration
of R_j by the T_s is exact also in H₊, so simplicity forces R_j=T_s
for some s. Conversely the other H₋-simples receive a nonzero
derived Hom from X[−1] in degree zero, which R_j never does. The
matrix entries on T_s now follow by its upper projective covers.
The opposite case follows by duality.

## More restrictions on the nonnegative matrices

For each j for which column j of D is nonzero, column j of

    C⁻¹(E D−I)                                                   (4)

is nonnegative. For each other j the column is the negative of a
unit vector. The corresponding statement holds on the lower side for
A⁻¹(D E−I) and columns of E. In particular any nonzero column j of D
satisfies (E D)_jj≥1, and any nonzero column i of E satisfies
(D E)_ii≥1.

To prove this, each W_s has projective dimension at most one in H₊,
by the same kernel argument as in (1) applied to a right add Y-approximation
of W_s∈J. Also Ext¹_upper(X_i,W_s)=Ext¹_B(X_i,W_s)=0, since both
terms belong to the lower tilting module and lie in V. The column
entries of (4) are the Euler pairings of W_s against R_j, by applying
the projective Euler pairing to (2) and using the computation above.

For a nonzero column j of D there is an epimorphism X_i→R_j in H₊.
Consequently Ext¹_upper(W_s,R_j)=0 by pd_upper W_s≤1 and
Ext¹_upper(W_s,X_i)=0. Thus the column is nonnegative. For a zero
column use R_j=T_l as above, Hom_B(W_s,T_l)=0 and
ext¹(W_s,T_l)=δ_sl by the lower projective tops. Apply duality for
the remaining assertions.

## A relative simple at a boundary

For every nonzero B-map a:U_r→T_s, let L be its derived cone. The
map is either injective or surjective by the opposite label property.

* For an injection the ordinary cokernel L belongs to J, and all
  proper submodules of L lie in J^⊥. Thus L is a positive label at J.
* For a surjection write L=K[1] with K the ordinary kernel. Then K
  belongs to G and all proper quotients of K lie in V. Thus K is a
  negative label at V.

In both cases the derived Hom spaces from X_i,Y_j to L vanish in
degrees other than zero. In degree zero their dimensions are A_ir
and C_js respectively. In particular in the injective case, if
A_ir>0, every nonzero member of Hom_B(X_i,L) is an ordinary epimorphism.
The dual case has the analogous assertion over the opposite algebra.

Indeed the cone triangle gives the two dimensions directly from
derived induction on the two faces. Suppose a injective. There can
be no nonzero map from L to an S-module, since after precomposition
with T_s→L it would be an S-linear map by the positive source and
would be injective by simplicity. This gives L∈J. If 0≠D⊊L with
D∈J, take its inverse image E in T_s. Then E∈f since T_s is a
positive label. A shortest nonzero f-quotient N of E is a negative
label and receives a nonzero map from U_r because D∈t. The map is
monic, hence N admits S by the [largest-stage test](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).
Its inclusion of U_r is S-linear by the negative target, so N/U_r
is an S-module and a quotient of D∈J. Hence N/U_r=0, giving a
retraction E→U_r. This is impossible since it would exhibit D∈t
as a submodule of E∈f. Thus no proper submodule of L receives
a nonzero map from J. Apply the opposite argument for a surjection.

This last relative simplicity is at J or V. At the original cut it
leaves open whether the cokernel can have a positive proper submodule
in J^⊥, or the kernel a negative proper quotient in V.

## Persistence under enlargement

For any X'∈t of projective dimension at most one such that
Ext¹_B(X',T_s)=0 for every s, its minimal right add Y-approximation
gives

    0 → ⊕_r Z_r^{a_r} → ⊕_j Y_j^{d_j} → X' → 0,
    a_r=ext¹(X',U_r),       d_j=dim Hom_{Dᵇ(B)}(X',R_j).

The proof of (1) applies verbatim. This includes all lower face summands
at every sufficiently late stage S'⊇S. Indeed each T_s either admits S'
and remains simple, or belongs to ker(S'⊗_B −) by the positive-label
unit test. In the first case the assertion follows by the induction
formula at S', and in the second by Ext-projectivity there.
The same argument applies to any lower tilting module in t whose
torsion class contains all T_s.

In particular d C−a B₀ is entrywise nonnegative. Its entries are the
dimensions hom(X',T_s) by applying Hom_B(−,T_s). After deriving induction
to S the presentation reduces, on cancelling isomorphic summands, to

    ⊕_r P_r^{a_r} → ⊕_s Q_s^{(d C−a B₀)_s}.

Indeed the original induced complex in degrees −1,0 has terms
P^a⊕Q^{a B₀} and Q^{d C} in multiplicity notation. Evaluation on each
simple T_s is surjective on the Hom spaces into that simple by the
Ext-vanishing. Hence the indicated Q summands split off as contractible
blocks, by ordinary projective minimalization over a finite-dimensional
algebra.
