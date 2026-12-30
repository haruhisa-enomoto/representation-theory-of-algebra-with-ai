# Endomorphisms and commuting actions on the initial-gap module

Date: 2026-10-27T20:36:58+09:00
Agent: /root/canonical_engineering; /root supplied the highest first-Ext count.
Status: new structural deductions are `proved/agent`, not independently
audited or owner-checked. The native certificate has the exact rational
specialization scope stated in Section 6.

## 1. The supplied all-degree input

Let F=Q(a), where a is transcendental, and let

    B=F[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²).

Use the column presentation

        [v       −x       a y]
    A = [−2y     v+3z       x],
        [−12x/7   y       v+5z]
    Psi=(vx,0,0),       N=coker [A;Psi],       C=coker A.

The constructing proof by /root/structural_route is recorded at

[the positive-gap construction](2026-10-27-203124-positive-initial-betti-gap.md).

Its scalar recurrence identities are checked by
`experiments/commutative-auslander-reiten/initial_gap_parameter_identities.py`,
with the manifest in
`results/commutative-auslander-reiten/initial-gap-parameter-identities.md`.

We use its all-degree conclusions over F with their original provenance:
the graph presentation gives `0→B→N→C→0`, kills the one-dimensional
first regular-target Ext of C, and produces a projective-free N with
`Ext_B^{>0}(N,B)=0`. Its initial Betti numbers are 4,3,3,..., with
a linear rank-three tail. Its radical layers are (4,13,3).

Write f for the fourth target generator, in degree −1, and u₁,u₂,u₃
for the first three, in degree zero. The embedded B is Bf, and

    H_N(t)=t^(−1)+7+12t.

No rational value of a has been certified for the all-degree input.
The rational calculation below is a separate finite calculation.

## 2. Four explicit degree-zero nilpotent endomorphisms

Let H=Hom_B(C,B)_1. The following four rows form an F-basis:

    phi₁=(6x,0,v−5z),
    phi₂=(−2x,y,0),
    phi₃=(228y,(21+24a)(v−3z),7(5−16a)x),
    phi₄=(−6v,2(a+4)x,(2−a)y).                          (1)

Each row phi satisfies phi A=0. Here is an explicit dimension check.
Write its jth entry as

    alpha_j v+beta_j x+gamma_j y+delta_j z.

Comparing the three coefficients vx,vy,vz in phi A gives eight
independent constraints over F:

    delta₁=0,  delta₂=−3alpha₂,  delta₃=−5alpha₃,
    beta₁+2gamma₂=6alpha₃,
    gamma₁=8alpha₂+(12/7)beta₃,
    alpha₁=−beta₂/2−gamma₃,
    (5−16a)alpha₂=(3+24a/7)beta₃,
    (2−a)beta₂=2(a+4)gamma₃.

The remaining coefficient equation repeats the fourth one. This gives
dimension four, and the rows (1) are visibly independent from their
y coefficient in the first entry, v coefficient in the first entry,
and the remaining phi₁,phi₂ coefficients.

Each phi defines an endomorphism H_phi of N by

    H_phi(f)=0,       H_phi(u_j)=phi_j f.                (2)

It is the composite `N→C→B→N`, hence factors through a free module.
All products of two such endomorphisms vanish.

The degree-zero endomorphisms of C are scalars. Indeed a degree-zero
map is a constant matrix S on its three generators. Compatibility
with its three linear relations gives `SA=AT` for a constant matrix T.
The v coefficient gives S=T; the remaining coefficients require S to
commute with X,Y,Z in `A=vI+xX+yY+zZ`. The diagonal entries 0,3,5
of Z are distinct, so S is diagonal. The three nonzero cyclic edges
of X force its diagonal entries to agree.

Every degree-zero endomorphism of N preserves Bf because f spans
N_(−1). It therefore acts by a scalar lambda on Bf and a scalar mu
on C. The nonzero extension class defining N forces lambda=mu:
pushout by lambda and pullback by mu must give the same class in
Ext_B¹(C,B). Its kernel on these two scalar actions is exactly H.
Consequently

    End_B(N)_0 = F id_N ⊕ H,       H²=0,    dim H=4.     (3)

## 3. The complete graded End profile and top action

There are no negative-degree endomorphisms. For degree −1, f must map
to zero and each u_j to a scalar multiple of f. Applying the map to
the presentation relations, and using injectivity of Bf→N, forces
all three scalars to vanish already in the v coefficient. Lower
degrees have no possible generator images.

Every assignment in degree one is allowed: f can map to any vector
of N₀, and each u_j to any vector of N₁. All relations then land
in degree two, beyond the support of N. In degree two, only f can
have a nonzero image, and it can be any vector of N₁. Hence

    dim End_B(N)_0=5,
    dim End_B(N)_1=7+3·12=43,
    dim End_B(N)_2=12,
    End_B(N)_j=0 otherwise.                             (4)

In particular dim End_B(N)=60. Its image on the ordinary radical
top is

    F I₄ ⊕ Hom_F(F f, span(u₁,u₂,u₃)),                 (5)

whose radical has dimension three and square zero. The degree-zero
maps (2) have radical-valued images and vanish on that top. For a
degree-one endomorphism, the only possible nonzero top action is
the u-component of the image of f. All three such components occur.

The kernel of the top action consists of maps N→m_B N. Its third
power is zero because m_B³=0. Thus End_B(N) is local with residue F.
The descriptions survive every field extension of F, so N is
absolutely indecomposable. This statement concerns the coefficient
module, before choosing any extra commuting action.

The formulas give a finite exact interface for such actions. Write
a radical endomorphism as `H_i+G_i+S_i` in degrees 0,1,2. Two such
endomorphisms commute exactly when their degree-one and degree-two
commutators vanish:

    H_iG_j+G_iH_j = H_jG_i+G_jH_i,
    H_iS_j+G_iG_j+S_iH_j = H_jS_i+G_jG_i+S_jH_i.        (6)

All other degrees are zero by (3)–(4). Products here are compositions;
one may consistently reverse every product for the native row-map
convention. Formula (6) includes arbitrary numbers of generators and
retains the higher correction terms.

## 4. Injectivity of cross composition and the resulting restriction

Let V=C₀=F³. There is a natural map

    V⊗_F H → Hom_B(C,C)_1,
    r⊗phi ↦ [u_j↦phi_j r].                             (7)

This map is injective over F. We establish this using one exact native
rank certificate and a polynomial nonzero-minor argument.

Use coordinates `(input generator, output generator, coefficient)`
with three choices for each generator and coefficients v,x,y,z, so
the ambient space has dimension 36. For each input generator, the
three columns of A supply its relation subspace; altogether these
nine rows are independent because A has identity v coefficient.
The twelve rows from (7), using the standard basis of V and (1), have
entries polynomial in a with rational coefficients. At a=1 the native
rank of the nine relation rows is 9, and the rank after adjoining the
twelve product rows is 21. Therefore a 21-by-21 minor is nonzero
over Q at a=1, hence is a nonzero polynomial in a. Over Q(a) the
quotient rank is 12, proving injectivity of (7). No conclusion about
an infinite homological tail at a=1 is used in this argument.

Now consider any family of commuting B-endomorphisms. Subtract their
scalar parts and use (6). Let `r_i∈V` be the image of G_i(f) in
`N₀/(Bf)₀=C₀`, and identify H_i with an element of H. Projecting the
degree-one commutator to C on the three degree-zero source generators
gives zero for H_iG_j and H_jG_i; the other terms give precisely

    r_i⊗H_j − r_j⊗H_i.

By (7), every commuting family therefore satisfies

    r_i⊗H_j = r_j⊗H_i       for all i,j.                (8)

If both a nonzero H_i and a nonzero r_j occur, they occur together
at some index: otherwise (8) contradicts the nonvanishing of a simple
tensor. Fix such an index. Equality of the simple tensors then yields

    (H_j,r_j)=lambda_j(H,r)       for every j.            (9)

Thus either all H_i vanish, or all r_i vanish, or all these paired
leading terms are proportional. This is a restriction on the full
ordinary commuting action, not merely on separately liftable
endomorphisms. It does not assert that the remaining equations (6)
automatically hold.

For a finite commutative local F-algebra R acting centrally over B,
the minimal number of generators of N is

    4−dim_F span{r_i : i in rad R}.                      (10)

If this span has dimension three, N is cyclic over R. When R is
finite free over B, N is nonfree over R because dim_F N=20 is not
divisible by dim_F B=8. The cyclic-module argument then gives
Ext_R¹(N,N)≠0. This excludes the full three-dimensional top-generation
case. In the mixed case (9), that span has dimension at most one.
Cases with smaller span, including the remaining higher terms in
(6), are not decided here.

## 5. The highest first-Ext classes

This exact count and its intended use were proposed by /root. The
source resolution of N has first free generators in degrees
`−1,0,0,0`, first relation generators in degree one, and next
generators in degree two. Hence in internal degree zero the Hom
complex begins with dimensions

    22 → 36 → 0.

Its first differential has kernel End_B(N)_0 of dimension five by
(3). Therefore

    dim_F Ext_B¹(N,N)_0 =36−(22−5)=19.                  (11)

There are no positive internal degrees in Ext_B¹(N,N), because its
degree-one cochain term is three copies of N shifted by one.

Each element of H factors through B. Its postcomposition action on
positive self-Ext factors through Ext_B^{>0}(N,B)=0, and its
precomposition action factors through Ext_B^{>0}(B,N)=0. Thus H
annihilates every positive self-Ext on both sides. The positive-degree
endomorphisms annihilate (11) on both sides by internal degree.
Consequently the entire radical of End_B(N) annihilates this
19-dimensional space on both sides.

This is not an arbitrary-action nonrigidity theorem. Simultaneously
lifting an algebra action requires its multiplication and defining
relations to lift, not merely each individual endomorphism. The
previous ramification examples show why that distinction matters.
Equations (6), the restriction (8), and the surviving degree-zero
coefficient deformation space form a concrete next interface; no
automatic extension of all 19 classes to every acting algebra is
claimed.

## 6. Native finite certificate

The standalone package consists of
`experiments/commutative-auslander-reiten/initial_gap_endomorphisms.py`
and `data/commutative-auslander-reiten/initial-gap-endomorphisms.json`.
It uses qpa-rust 0.2.1 over Q, with a=1,
column presentation matrices, and native right modules over the
commutative coefficient ring. The task preflight passed. All quotient
algebra, cokernel, radical, socle, Hom kernel, image, product, and rank
operations use native QPA; Python generates inputs and records data.

Exact finite results at a=1:

    dim N=20; radical layers=(4,13,3); socle dimension=12;
    graded End dimensions=5,43,12 in degrees0,1,2;
    no negative-degree End;
    top image dimension=4;
    nine relation rows have rank9;
    the nine relation plus twelve product rows have rank21.

The certificate contains the ring presentation, the module
presentation, parameter and conventions, homogeneous module bases,
all homogeneous endomorphism generator images, the top-action basis,
the degree0/degree0 and both degree0/degree1 product tables, and the
entire relation/product rank matrices. The verifier reconstructs the
native objects without importing any other experiment or paper file
and compares every mathematical field; the backend version is recorded
rather than used as a compatibility allowlist.

No Ext group beyond this finite construction was computed at a=1.
The all-degree coefficient-module claim in Section 1 is only the
separately proved statement over Q(a). The generic product injection
is the explicit polynomial-rank deduction in Section 4.

The [computation manifest](../../../results/commutative-auslander-reiten/initial-gap-endomorphisms.md)
records commands, timings, hashes, and the negative control.

## Canonical implications

The new three-layer input is absolutely indecomposable and has a fully
specified finite action interface. Mixed degree-zero and top-generating
terms in any commuting action must be proportional. Full top generation
makes it cyclic and nonrigid over a finite-free acting algebra. The
remaining cases and their higher compatibility equations are open.
The 19 highest-degree coefficient self-extensions are annihilated by the
endomorphism radical, but their simultaneous survival under an arbitrary
new algebra action is not proved here.
