# A finite semi-free dg lift of the Abels compression and its actual counit

Date: 2026-10-10T09:16:47.842852+09:00
Agent: /root/cotilting_construction.
Status: proved/agent for the finite semi-free dg construction, exact compact
projective ladder, and explicit counit and compactness tests below.
For the collapsed redundant-relation class in Section7, restriction
is not compact-preserving and every eventual counit fails. Outside
that class these two questions remain open.
Not independently audited or owner-checked. No computation or new data.

## 1. Finite presentation and a finite semi-free dg algebra

Retain the rational ordinary source R and psi from root's
[the exact source](2026-10-10-085519-abels-finitely-presented-exact-compression.md). Fix an augmented finite
presentation

    R=Q< x_1,...,x_d >/(p_1,...,p_t).

The augmentation sends x_i to a scalar c_i; each p_j has augmentation
zero. Auxiliary generators may quadraticize the presentation but are
not necessary for the construction in this note.

Define the nonpositive finite semi-free dg algebra

    S=Q< x_1,...,x_d, h_1,...,h_t >,
    |x_i|=0, |h_j|=-1, dx_i=0, dh_j=p_j.              (1)

The word finite here refers only to the number of semi-free dg
generators. S is infinite-dimensional over Q; no finite-dimensional
dg model is claimed.

There is an actual augmented dg epimorphism pi:S->R, with
H^0(S)=R. No vanishing of H^m(S) for m<0 is asserted.

S is homologically smooth. Indeed its universal one-forms Omega_S
are a finite semi-free S-bimodule on dx_i and dh_j. The differential
of dh_j is the universal derivative of p_j, hence a finite linear
combination of the dx_i. The exact graded bimodule sequence

    0 -> Omega_S -> S tensor_Q S -> S -> 0

is a dg sequence. Its associated cone gives a finite perfect diagonal
resolution. This proves smoothness of the dg algebra S; it does not
prove smoothness of the ordinary algebra H^0(S).

## 2. An actual dg lift of psi from finite ideal expressions

Choose polynomials f_i representing psi(x_i) in R. Since psi is an
ordinary algebra homomorphism, for every j choose a finite ideal
expression in the free algebra

    p_j(f_1,...,f_d)=sum_l u_(jl) p_(k(j,l)) v_(jl).   (2)

Then

    Psi(x_i)=f_i,
    Psi(h_j)=sum_l u_(jl) h_(k(j,l)) v_(jl)            (3)

defines an ACTUAL unital dg endomorphism Psi:S->S. Equation (2) proves
d Psi(h_j)=Psi(dh_j) on the free generators, so no additional relation
or unspecified higher coherence is needed. It satisfies

    pi Psi=psi pi.

All expressions are finite. Different choices in (2) can differ by
closed degree-minus-one terms and can change the derived functor.
No choice-independence statement is used.

Let

    F=S_Psi tensor_S^L -,          G=Res_Psi.           (4)

They are the actual extension/restriction adjunction on D(S). F
preserves perfect objects because F(S)=S. G preserves perfect objects
if and only if the restricted left module {}_Psi S is perfect.
The analogous right-module restriction is a separate condition when
the orientations are reversed; neither is assumed below.

## 3. Exact compact projective witnesses, before any ordinary encoder

The elements q_n of H^0(S)=R are actual idempotent endomorphism classes
of the free left S-module, with the opposite action convention supplied
by right multiplication. Let U_n be their images in Perf(S), which is
idempotent complete. Base change along pi sends U_n to P_n=Rq_n.
Thus U_n is nonzero.

Extension of scalars along Psi sends the endomorphism class q_n to
psi(q_n). Consequently the actual functor (4) satisfies

    F(U_0)=0,       F(U_(n+1))=U_n.                    (5)

This is an exact compact mortal ladder over the finite semi-free dg algebra S.
It requires no lifting of a source diagonal and no assertion that an
ordinary finite-host localization is homological.

The right adjoint exists on D(S), even if it is not compact-preserving.
For every b, (5) and adjunction give

    Hom(U_b,G^b U_0)=Hom(F^b U_b,U_0)=End(U_0)!=0.

Therefore G^b U_0 is nonzero and the actual opposite eventual unit on
U_0,

    G^b U_0 -> G^(b+1)F U_0=0,

fails for every b. If G preserves compact objects, this is the desired
opposite-unit failure inside Perf(S). It is not a proof of any forward
eventual counit.

## 4. The actual counit has a finite bimodule model

Use the finite diagonal resolution from Section1 between the two
graph bimodules of Psi. The resulting perfect S-bimodule complex C_Psi
represents

    S_Psi tensor_S^L {}_Psi S.                          (6)

Its outer graded bimodule is finite semi-free on

    one cell in degree 0,
    xi_i in degree -1 (1<=i<=d),
    eta_j in degree -2 (1<=j<=t).

Retain the differential of the two outer S coefficients. On these
additional cells the differential is

    d xi_i = Psi(x_i) tensor 1 - 1 tensor Psi(x_i),

    d eta_j = Psi(h_j) tensor 1 - 1 tensor Psi(h_j)
                 - (partial p_j)_Psi.                 (7)

Here universal differentiation writes

    partial p_j=sum_(u,i,v) c_(uiv) u (dx_i) v,
    (partial p_j)_Psi=sum c_(uiv) Psi(u) xi_i Psi(v).

The expression in (7) is conventionally an outer bimodule expression;
the right coefficient has the usual opposite-algebra convention. The
standard graded tensor signs apply to its internal differential.
The universal-derivative telescoping identity gives

    d(partial p_j)_Psi
       =Psi(p_j) tensor 1 - 1 tensor Psi(p_j),

which cancels the differential of the first two terms of d eta_j.
Thus (7) records actual differential maps, not just cell dimensions.

The ACTUAL adjunction counit is the multiplication map

    mu:C_Psi -> S,                                     (8)

which multiplies the outer coefficients on the degree-zero cell and
sends the xi and eta generators to zero. It is the map induced by
x tensor y -> xy in (6). In degree zero it gives

    H^0(C_Psi)=R_psi tensor_R {}_psi R -> R,

the isomorphism inherited from the ordinary Abels compression.
Negative homology is not thereby identified with zero.

Let D_Psi=Cone(mu). An actual eventual counit for (4) is equivalent to

    S_(Psi^a) tensor_S^L D_Psi = 0                     (9)

for some a>=0, as an enhanced functor kernel. This formula preserves
the actual multiplication and every negative-degree relation term.
It does not substitute the H^0 counit for (8).

Notice that C_Psi is perfect over S^e regardless of whether G preserves
perfects. Since S is not proper, S^e-perfection alone does not imply
perfection after forgetting one of the S actions.

## 5. Explicit necessary tests for compact preservation

For clarity use left modules as in (4). If G(S)={}_Psi S is perfect as
a left S-module, then tensoring it on the left with ANY proper right
S-module gives a finite-dimensional total cohomology complex.
In particular

    k tensor_S^L {}_Psi S                              (10)

must be proper over k=Q. The finite-cell model for (10) is obtained by
taking the RIGHT augmentation resolution and substituting Psi in all
its left-action coefficients.

There is an entirely parallel explicit test for compact preservation
of RIGHT-module restriction, namely properness of

    S_Psi tensor_S^L k.                                (11)

Write the augmented left Fox derivatives D_i(p_j) by

    p_j=sum_i D_i(p_j)(x_i-c_i).

A finite free left S-resolution of k has generators 1,xi_i,eta_j of
degrees 0,-1,-2 with

    d xi_i=x_i-c_i,
    d eta_j=h_j-sum_i D_i(p_j) xi_i.

Applying F gives the following explicit model for (11):

    d xi_i=Psi(x_i)-c_i,
    d eta_j=Psi(h_j)-sum_i Psi(D_i(p_j)) xi_i.          (12)

The right-handed version of (12), with right Fox derivatives, models
(10). These are finite cell complexes over S. They need not have finite
total cohomology over Q, because S is infinite-dimensional and can have
unbounded negative homology.

Thus a single infinite-dimensional or unbounded cohomology calculation
in (10) would prove that the actual right adjoint of F is not compact-
preserving. Passing the test would only be a necessary condition;
proper augmentation fibers alone have not been shown to detect every
perfectness issue over this non-noetherian dg algebra.

## 6. What source nonsmoothness does and does not settle

The rational source nonsmoothness result is constructed separately in
[the rational nonsmoothness theorem](2026-10-10-090314-abels-source-nonsmoothness-and-derived-localization.md).
It excludes S being quasi-isomorphic to R and excludes an identification
of a smooth finite encoder's dg quotient with Perf(R).

It does not by itself decide compact preservation in Section5. Extending
the graph bimodule on both ends along pi retains the derived factor

    R_psi tensor_R^L (R tensor_S^L R),                 (13)

with the corresponding orientation for the adjoint graph. The ordinary
bimodule R_psi cannot be substituted for (13) without removing this
factor by an actual argument. Source nonsmoothness does not supply
that removal.

The finite expressions (2) also do not automatically supply the
source's inverse corner map or its adjunction identities at dg level.
They lift one endomorphism. They give (5), but no quasi-isomorphism
{}_Psi S to a compact corner summand and no equivalence (8).

The exact remaining question outside the class decided below is
whether some allowed choice of (2) makes the restricted module
{}_Psi S perfect and makes (9) vanish. Source nonsmoothness alone
has not proved that EVERY such choice fails.

## 7. Collapsing a redundant negative generator is decisively impossible

Normalize a finite presentation by adjoining one redundant ZERO
relation. Its semi-free dg model is

    S=S_base * Q<z>,             |z|=-1, dz=0.          (14)

The ordinary algebra H^0(S)=R is unchanged. The datum (3) permits
the especially natural choice Psi(z)=0. More generally suppose

    Psi(z)=db              for some b in S^(-2).       (15)

There is no condition on the other finite ideal expressions or on
their possible use of z. Every lift satisfying (15) fails BOTH of
the following tests:

* restriction along Psi preserves compact objects;
* some actual eventual counit F^a epsilon is invertible.

Here is the complete actual-map proof. In the finite counit model
(7), the zero relation has an additional generator eta_z of degree
-2, with differential

    d eta_z=Psi(z) tensor 1 - 1 tensor Psi(z).

Replace that basis generator by

    eta'_z=eta_z-(b tensor 1-1 tensor b).               (16)

It is a closed generator. No other cellular differential has any
eta generator as a target: the only cellular targets in (7) are the
degree-zero cell and the xi cells. Consequently (16) splits an actual
S-bimodule direct summand

    C_Psi = S^e[2] direct_sum C_rest.                  (17)

The coefficient differential of S^e is retained in this summand.
Multiplication (8) is ZERO on (17)'s first summand, since it was zero
on eta_z and multiplies b tensor 1-1 tensor b to b-b=0. Thus

    D_Psi = S^e[3] direct_sum D_rest.                  (18)

After any number a of left F-iterations,

    S_(Psi^a) tensor_S^L S^e = S tensor_Q S

as outer bimodules: the middle free S factor is absorbed, and the two
outer regular actions remain. This is nonzero. Hence the summand
(18) survives for EVERY a, proving failure of all the actual maps
in (9). This is a global bimodule defect, not an evaluated width or
Euler argument.

There is a simultaneous compactness obstruction. In the right
augmentation-resolution model for (10), the extra eta_z generator
has differential Psi(z)=db. Changing it by the degree-zero basis
generator multiplied by b splits an actual summand S[2]. The analogous
change in (12) gives the same summand on the other side. Thus

    k tensor_S^L {}_Psi S contains S[2],
    S_Psi tensor_S^L k contains S[2]                    (19)

as complexes over Q. Since H^0(S)=R is infinite-dimensional over Q,
both complexes in (19) have infinite-dimensional total cohomology.
They cannot be obtained by tensoring a perfect restricted graph
module with the proper augmentation module. Therefore neither
left- nor right-module restriction preserves all compact objects.

The proof also covers a visibly redundant NONZERO defining relation.
If p_0=sum u_l p_(k(l)) v_l, the triangular change of free generators

    z=h_0-sum u_l h_(k(l)) v_l

gives dz=0 and identifies the dg model with (14). Any lift killing
the cohomology class of this free negative generator satisfies (15)
and is excluded. Adding a redundant relation to the ordinary source
is harmless in degree zero but is not harmless in the finite derived
presentation.

The standard finite ideal-expression construction can always be made
with Psi(z)=0, so this decides a concrete, broad class of its choices
without an expanded Abels presentation. Choosing Psi(z) nonexact
(for example preserving z) escapes precisely this proof. Removing
the redundant generator also escapes it. No universal failure for
those choices is inferred from (17)--(19).

## Canonical implications

Claim77 supplies exact mortal compact ladders over a smooth dg algebra with finitely many semi-free generators, and an actual finite counit model. Its underlying algebra is infinite-dimensional. Lifts killing a free redundant negative generator are excluded at both compactness and eventual counit; minimal or nonexact relation choices remain open.
