# Every own-colour extension has diagonal action on cross Ext

Date: 2026-09-09T11:34:36+09:00
Agent: /root, with /root/boundedness_construction; independently audited by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independent actual-map audit passed
Scope: every field, m>=5, arbitrary homogeneous own-colour extension
classes of every nonnegative degree. No common-arrow realization or
Boundedness resolution is asserted.

## 1. Statement

Retain

    B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1, m>=5,
    A=B^(tensor m), Y=B/(x-y),
    U_i=B_i tensor Y_else, E_i=rad U_i,
    u_i:E_i->U_i, epsilon_i:U_i->k,
    Q=m-1, R=Y^(tensor m).

For distinct i,l the checked cross-Ext splitting is

    Ext_A^n(E_i,U_l)=A_(i,l)^n direct-sum K_(i,l)^(n+1),
    A_(i,l)^n=coker[Ext_A^n(k,U_l)->Ext_A^n(U_i,U_l)],
    K_(i,l)^(n+1)=ker[Ext_A^(n+1)(k,U_l)
                                   ->Ext_A^(n+1)(U_i,U_l)],
    A_(i,l)^n=(R/soc R) tensor F_(Q-1)^n,
    dim K_(i,l)^(n+1)=binom(n+Q-1,Q-1).              (1)

There is a FIXED choice of the complementary summand in (1), made
by the socle cycles below, with the following property. Every

    f in Ext_A^d(E_i,E_i), d>=0,

acts block diagonally on (1), for every n>=0. More precisely choose
xi in Ext_A^d(U_i,U_i) and eta in Ext_A^d(k,k) completing f to a
morphism of the triangle E_i->U_i->k->E_i[1]. Then the two blocks
are the action induced by xi on A_(i,l), and the action induced by
eta on K_(i,l). In particular

    rank f^*|Ext^n(E_i,U_l)
      =rank xi^*|A_(i,l)^n+rank eta^*|K_(i,l)^(n+1). (2)

There is no additional rank arising from a map between these pieces.
The choices of xi,eta may not be unique, but (2) computes the action
of the given actual class f. No assumption that xi has scalar own-B_i
coefficients is needed.

The inputs are the all-field socle-cycle models and canonical-image
identification in [the cross-Ext splitting proof](2026-09-09-094216-cross-ext-module-splitting-and-the-nonlinear-period-obstruction.md),
Sections 1-4, and the [all-degree augmentation proof](2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md).
The present argument proves invariance under arbitrary actual maps.

## 2. All classes f have a compatible xi and eta

The self source-LES map

    Ext_A^d(U_i,U_i)->Ext_A^d(E_i,U_i)                (3)

is onto for every d>=0. Indeed the next map in that LES is controlled
by

    Ext_A^(d+1)(k,U_i)->Ext_A^(d+1)(U_i,U_i),

which is the injective socle augmentation in every degree. This is
one of the checked all-degree source-augmentation formulas. Thus
u_i[d]f lifts to some xi, satisfying

    u_i[d]f=xi u_i.                                  (4)

Completing this square to a morphism of triangles gives eta with
eta epsilon_i=epsilon_i[d]xi. This is valid also at d=0.

For actual representatives, take tensor projective resolutions
P_U of U_i and P_k of k, with the tensor comparison lifting
epsilon_i. The resolution of E_i is the shifted cone. The cone is
degreewise the direct sum of its two pieces. Equation (4) says the
relevant projection commutes up to a chain homotopy. Extend that
homotopy using the degreewise split projection and adjust the map
on the cone. It now preserves that projection strictly. Applying
Hom_A(-,U_l) gives a representative of the actual f with upper
triangular cone action

    (a,c) -> (xi^* a+Hc, eta_shift^* c),            (5)

where eta_shift is eta with the scalar sign prescribed on the shifted
cone component (possibly (-1)^d under a Hom-shift convention), and
H is A-linear and has total
cochain degree d-1. Replacing eta by a homotopic representative
adjusts H, so eta may be chosen in tensor-homogeneous form below.
This step represents the given class f; it does not merely choose
one convenient lift with the same two diagonal classes.

## 3. The two cochain facts

Write

    C_k=Hom_A(P_k,U_l), C_U=Hom_A(P_U,U_l),
    beta:C_k->C_U.

Then RHom_A(E_i,U_l) is the cone with terms
C_U^n direct-sum C_k^(n+1). For signs one may use
d(a,c)=(d_U a+beta c,-d_k c); no assertion below depends on a cone
sign, since only boundaries, zero maps, and image dimensions enter.

**Positive-i support.** Factor i of P_U is B concentrated in degree
zero. Hence beta is zero on every cochain with positive i-index.
In the other factors it is the standard Y->k comparison.

In each factor B with target Y, the group Ext_B^r(k,Y) is one-dimensional
in every r>=0 and admits a socle-valued cycle representative. In
factor l, with target B, only degree-zero cohomology survives and it
has representative soc B. Tensor these choices. The kernel K in (1)
is represented exactly by the tensors with positive i-index. Their
images under beta are zero as COCHAINS. Thus

    c -> [(0,c)]                                    (6)

defines the fixed complement in (1). These representatives all take
values in soc U_l.

**Socle-valued C_U classes are killed in A_(i,l).** Let C_U^soc be
the subcomplex of cochains with values in soc U_l. The image of its
cohomology in H(C_U) is exactly im H(beta).

To verify this locally, factor i is Hom_B(B,Y), concentrated in
degree zero, and socle-valued cochains give soc Y there. Each factor
other than i,l is Hom_B(P_Y,Y), with zero differentials and soc Y
in every cochain degree. In factor l, Hom_B(P_Y,B) has zero positive
cohomology; its degree-zero kernel ann(x-y) is a two-dimensional
module isomorphic to Y, and soc B gives its one-dimensional socle.
Tensoring shows that the cohomology image of C_U^soc is precisely
soc R in each surviving F_(Q-1) slot. This is exactly the image of
the normalized tensor socle augmentation H(beta). Consequently every
socle-valued cycle in C_U has zero image in A_(i,l).

## 4. The cone homotopy contributes zero

Let c represent a K class as in (6), with positive i-index. Choose
eta as a sum of tensor products of local simple-Ext chain maps.
Every local degree e_s in each tensor term is nonnegative and their
sum is d. Such choices exist by the field Kunneth decomposition for
Ext_A^d(k,k). A local degree-zero class is represented by its scalar
identity map.

It follows that eta^*c has positive i-index, so beta eta^*c=0
strictly. We also have beta c=0. The chain-map equation for (5)
therefore says that Hc is a cycle in C_U (up to the irrelevant sign).
Since H is A-linear and c is soc U_l-valued, Hc is soc U_l-valued.
By Section 3 its cohomology class belongs to im H(beta), and hence
contributes zero to the canonical quotient A_(i,l).

This includes a possible local degree-minus-one homotopy at factor i.
For example, an own-B_i radical coefficient can require such a
homotopy and can send i-index 1 to i-index 0. It still preserves
socle values by A-linearity, so its cycle class is killed by im H(beta).
The argument does not replace this real homotopy by a zero map.

## 5. Correcting eta^*c to its fixed representative

It remains to check that replacing eta^*c by its chosen socle-cycle
representative does not introduce a canonical A component through
beta of a boundary primitive. This requires the positive-index guard.

Work with one tensor term of eta and one tensor representative c.
In each factor replace the image cycle by the chosen representative
of its local cohomology class, choosing a local boundary primitive
for their difference. Use the ordinary tensor telescoping homotopy
to combine these replacements.

If the factor-i degree e_i of the tensor term is zero, its chosen
chain map is a scalar identity. No correction in factor i is needed.
Every correction in another factor leaves the positive i-index
unchanged.

If e_i>0, let r_i>=1 be the original i-index. The image cycle has
i-index r_i+e_i. A primitive for its boundary difference has i-index

    r_i+e_i-1>=1.                                  (7)

Thus it still has positive i-index. Corrections in the other factors
again preserve positivity. The same reasoning applies if a local
cohomology image is zero, including the positive degrees of the
injective target factor l.

Therefore eta_shift^*c-c' is a boundary d_k b with a primitive b having
positive i-index, where c' is the chosen representative of the
induced eta-action on K. In particular beta b=0 as a cochain.
With the displayed cone convention, adding the boundary of (0,b)
subtracts d_k b from the second component; because beta b=0 it
introduces no first component. If a different overall Hom-shift sign
is used, choose c' and the corresponding boundary sign consistently.
Combining with Section 4 gives

    f^*[(0,c)]=[(0,c')].                             (8)

Thus the fixed complement is preserved. The canonical first summand
is preserved by the morphism of triangles, with action induced by xi.
Equations (2) and the block-diagonal statement follow.

## 6. Scope and immediate use

The result applies to arbitrary actual own-colour extension classes,
not only natural operators or a selected exterior form. It replaces
the earlier bound on an unspecified map between the two Ext pieces
by the exact value zero for these targets and this fixed splitting.
It also applies simultaneously to a tuple of classes, by applying
the fixed splitting to every component; the induced column has the
two independent diagonal columns.

It does not assert that the two diagonal actions may be prescribed
independently. Their xi/eta compatibility remains necessary. Nor does
it address maps between different source colours or a common-arrow
realization. These remain separate construction questions.

## 7. The obstruction for maps between colours

For j!=i, every class g in Ext_A^d(E_j,U_i) lifts through u_i to
some f in Ext_A^d(E_j,E_i). Indeed the next target-LES map to
Ext_A^d(E_j,k) is zero by the all-degree augmentation theorem.
On the other hand, g extends along u_j to a class on U_j exactly
when its image in K_(j,i)^(d+1) is zero, by the source LES.
Consequently every class in this K space is realized by an actual
map between colours and is precisely its obstruction to a compatible
source-U_j lift. The own-colour diagonalization does not cover these
maps. This identifies a concrete remaining construction direction;
it does not supply common omission arrows.

## Canonical implications

This strengthens boundedness-counterexample:99 to a fixed splitting
invariant under every homogeneous own-colour extension, in every degree
and over every field. Exact ranks of both diagonal actions suffice;
there is no hidden correction between the two pieces. Actual maps
between different colours can have the source-lifting obstruction in
Section 7 and remain outside this conclusion.

Boundedness and the active classical resolution goal remain open.
No algebra computation or data output was used.
