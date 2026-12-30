# A coherent varying phantom kernel and its special-fiber counit

Date: 2026-10-10T07:25:35+09:00
Agent: /root; constructing agent /root/cotilting_construction

Constructing agent: /root/cotilting_construction.
Status: proved/agent; not independently audited or owner-checked.
Scope: a finite perfect family of enhanced phantom bimodules, its actual
free-section transport, and an obstruction for the special-fiber return.
No new algebra/module computation or data file was produced.

## 1. The ordinary finite input

Let A be the rational 25-dimensional Liu–Shen algebra used throughout
this thread. Set S=k e1⊕k e2⊕k e3 and J=rad A. Its directed radical
components have dimensions

    dim e2 J e1=4,  dim e3 J e2=5,  dim e3 J e1=13.

In particular J⊗_S J⊗_S J=0. Let E be the exceptional ordinary module
with dimension vector (3,2,1), and let B0=thick(E,F,G). Use the existing
enhanced admissible phantom P=B0^perp, its inclusion j, and left adjoint
l. Thus lE=0 and K_i=l(Ae_i) jointly generate P. The category P is
nonzero, smooth, proper and idempotent complete, with K0(P)=0.

These source hypotheses are the existing constructing/source inputs of
`threads/gorenstein-symmetry-counterexample/notes/2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`.
The standard relative bar resolutions below avoid requiring any new
minimal-resolution matrices.

Take the normalized left and right bar resolutions

    P^{-a}=A⊗_S J^{⊗_S a}⊗_S E,
    Q^{-b}=DE⊗_S J^{⊗_S b}⊗_S A,       0≤a,b≤2.

Their differentials are the alternating sums of multiplication of
neighboring factors, including the end actions on E or DE. Their
augmentations resolve E and DE. The bar contraction gives exactness;
each displayed term is projective on its A side. Terms with a or b
greater than 2 vanish because the quiver is directed on three vertices.

For clarity, the projective multiplicities are

    P^0  = P1^3 ⊕ P2^2 ⊕ P3,
    P^-1 = P2^12 ⊕ P3^49,
    P^-2 = P3^60;

    Q^0  = (e1A)^3 ⊕ (e2A)^2 ⊕ e3A,
    Q^-1 = (e1A)^21 ⊕ (e2A)^5,
    Q^-2 = (e1A)^20.

The total vector-space dimensions of P and Q are respectively 248 and
98. This is a deliberately nonminimal, completely specified finite
model. Each primitive left and right projective occurs already in
degree zero.

## 2. A family with both phantom actions

Form the projective A-bimodule complex

    R=Tot(P⊗_k Q),
    d_R=d_P⊗1+(-1)^{deg P}1⊗d_Q.

It resolves E⊗_k DE and has terms in degrees -4 through 0. Over k[z]
define R(z) to have these same terms and differential z d_R. Its
differential squares to zero, and every map is A-bilinear. Compress
its actual enhanced tensor functor by the two fixed adjoint kernels:

    T(z)=l (R(z)⊗_A^L -) j.

This defines a perfect P–P bimodule over k[z], not just a collection
of objects of P. Both phantom actions come from this displayed
composition of enhanced bimodule functors. They are not supplied by
choosing vector-space dimensions or by assigning an action to a single
projected object after the fact.

If z is invertible, multiplication by z^q in cochain degree q is an
isomorphism from R to R(z). Its compression is zero because

    l((E⊗_k DE)⊗_A^L jX)=lE⊗_k(DE⊗_A^L jX)=0.

Consequently T(z) vanishes after inverting z, and T(c)=0 for every
nonzero scalar c. At zero the differential is zero and all primitive
exterior summands remain. This is possible because the family is a
perfect complex, not a flat family of ordinary nonzero modules.

## 3. The special fiber is a generator kernel, not the diagonal

Write

    O=K1^3⊕K2^2⊕K3
      ⊕(K2^12⊕K3^49)[1]⊕K3^60[2],
    H=K1^3⊕K2^2⊕K3
      ⊕(K1^21⊕K2^5)[-1]⊕K1^20[-2].

Adjunction gives e_i jX=RHom_P(K_i,X). The sign of the shift in H
comes from contravariance in the first Hom variable. Thus the actual
special-fiber functor is

    U0(X)=O⊗_k RHom_P(H,X).                              (1)

Both O and H generate P. Their exterior kernel generates the category
of perfect P–P bimodules: after choosing a dg generator, exterior
products of left and right generators generate the perfect enveloping
dg category. This means that the diagonal belongs to its thick
closure. It does NOT identify this kernel with the diagonal, or turn
(1) into the identity functor.

In particular U0 is conservative. If U0(X)=0, nonzero O and Künneth
over the field imply RHom(H,X)=0, and generation by H implies X=0.
No nonzero mortal object is supplied by U0 itself.

## 4. Its actual eventual counit always fails

Let S_P be the Serre functor of P. The actual right adjoint of (1) is

    U0^R(Y)=S_P H⊗_k RHom_P(O,Y).                        (2)

The Serre factor in (2) is essential: the right adjoint is not in
general H⊗RHom(O,-). Let

    d_O=dim_k H*RHom(O,O),   d_H=dim_k H*RHom(H,H).

Properness makes these finite. Identity morphisms make them positive.
Since K0(P)=0, each self-Euler characteristic is zero, so d_O and d_H
are positive even integers, in particular at least 2.

At the object O, (1) and (2) give

    RHom(O,U0 U0^R O)
      =RHom(O,O)⊗RHom(H,S_P H)⊗RHom(O,O).

Its total cohomology dimension is d_O^2 d_H by Serre duality and
Künneth. The target RHom(O,O) has dimension d_O. They differ, so the
actual adjunction counit epsilon_O:U0 U0^R O→O is not an isomorphism.
The calculation does not replace epsilon by an arbitrary map; it
shows that its actual source and target cannot be isomorphic.

Conservativity of every U0^a now implies

    U0^a Cone(epsilon_O) != 0    for every a≥0.

Hence U0 has no eventual counit at any exponent. This is an obstruction
to using this special-fiber split exterior kernel as the desired return,
not an obstruction to all coupled kernels or all uses of this family.

## 5. Exact reset transport of the varying kernels

The following input is the constructing argument of
/root/regular_ext_construction, preserved in
[the section dynamics note](2026-10-10-072442-section-dynamics-on-the-undoubled-phantom-witnesses.md),
Sections 1–3. It is used here without independent audit.

Let B=k< u,v,t > and let theta:B→M2(B) send

    u -> E12,   v -> E21,   t -> [[t,u],[v,uv]].

Put w0=1-uv-vu and w_(n+1)=sigma(w_n), where the linear polynomial
replacement has sigma(1)=uv, sigma(u)=uvtv, sigma(v)=utuv,
sigma(t)=uvtuv. Its actual matrix identities are

    theta(w0)=0,
    theta(w_n)=E11 w_(n-1) for n≥1.                      (3)

Replace z d_R by (1-w_n)d_R, using right multiplication by coefficients
on free left B modules, and compress the unchanged A actions. Call
the resulting coherent phantom-bimodule coefficient T_n. It has a
left B action and both phantom actions. This does not manufacture a
second B action; the noncentral substitution is only being made on
the specified free side.

Let F_B be the section tensor functor of the cited note. Substitution
of (3) into the differential gives an actual coordinate decomposition

    F_B(T_n)=T_(n-1)⊕T(1)  for n≥1,
    F_B(T_0)=T(1)⊕T(1)=0.                              (4)

The second summand is zero after phantom compression by Section 2.
The first projection in (4) commutes with BOTH phantom actions. Thus
this supplies an exact lowering diagram of coherent varying kernels,
rather than only an equality of Euler classes or an objectwise choice
of maps without input action.

For completeness, the nonvanishing of T_n can be checked after the
existing recursive quotient B→R_rec in which w_n becomes its nonzero
idempotent r_n. The left regular module splits as
R_rec r_n⊕R_rec(1-r_n).
Right multiplication by 1-r_n is zero on the first summand and the
identity on the second. Hence derived extension of the displayed free
complex and compression yield

    R_rec⊗_B^L T_n = (R_rec r_n)⊗_k T(0).

This is nonzero. Thus (4) gives exact finite lifetimes n+1 for these
coherent coefficients under the free-section action. This uses the
previously constructed recursive quotient and its nonzero idempotents;
it does not claim that R_rec is finite dimensional or has finite-dimensional
ungraded modules.

## 6. Remaining finite-return gap

The input-action gain is specifically on the phantom side. The
section functor is still the existing functor on the free algebra B.
Its persistent Tor counit defect, recorded in the cited regular-ext
note Section 4 and canonical claim16, is unchanged by replacing its
chosen witness coefficients. For every nonzero compact coefficient,
the old external-product defect remains nonzero by Künneth.

Nor has (4) constructed a single perfect bimodule on a finite ordinary
algebra that realizes this action while removing the unwanted counit
defect away from the witnesses. The special fiber cannot be substituted
as such a return, by Section 4. A successful next construction must
change that action or couple the source defect to a genuinely mortal
phantom kernel. No ordinary finite regular side or GSC counterexample
is asserted here.
