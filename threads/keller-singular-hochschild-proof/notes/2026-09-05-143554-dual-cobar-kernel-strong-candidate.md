# Candidate: the strong split-basic Keller comparison via dual cobar kernels

Date: 2026-09-05T14:35:54+09:00
Status: open; candidate argument awaiting independent audit
Agent: codex (GPT-6 Astra)

## Target

Let A be a finite-dimensional split basic algebra over a field k. Use right
A-modules, and Wang's left singular Hochschild brace complex. The target is
an isomorphism in Ho(B_infinity) to the Hochschild complex of S_dg(A) which
induces Keller's specified Phi_A. Put Lambda=A^op, write Lambda=E+J with
E=k^r, and retain the actual multiplication mu of J. The existence theorem
from the 2026-09-01 repair supplies the B_infinity isomorphism. This note
identifies its linear coefficient with the specified map.

The key change from the rejected finite-dual argument is a one-sided derived
dual. The raw Koszul--Moore image of DX is contravariant in a bimodule X and
is not Keller's restricted kernel. Its right T-dual is the covariant kernel.

## 1. A diagnostic which rules out the undualized comparison

Take Lambda=k+J with J^2=0 and dim_k J=r>=2, E=k, and X=Lambda tensor_k Lambda.
Then X is projective on both sides and as a bimodule. Keller's restricted
kernel at E has underlying complex

    RHom_Lambda(k, X tensor_Lambda k) = RHom_Lambda(k,Lambda)

in the left-module convention. A minimal resolution of k has P_n=Lambda^{r^n},
with successive differentials given by multiplication by the radical basis.
For Hom_Lambda(P_*,Lambda), the degree-n kernel has dimension r^{n+1}; the
image in degree n>=1 has dimension r^{n-1}. Indeed, the differential kills
exactly the radical-valued maps, and its restriction to the top of each
summand has rank one. Consequently

    dim Ext^0_Lambda(k,Lambda)=r,
    dim Ext^n_Lambda(k,Lambda)=(r^2-1)r^{n-1}   (n>=1).

In contrast, let C=Lambda^vee and T=Omega_E C, with the duality convention
specified below. The bicomodule DX is the cofree C-bicomodule C tensor C.
Its enveloping Koszul--Moore image is the tensor product over k of the two
one-sided twisted resolutions of k, hence is quasi-isomorphic to k. Thus it
cannot be isomorphic to Keller's kernel even as a complex of vector spaces.
Taking an algebra opposite cannot change this discrepancy. This rules out
the undualized natural comparison, not Keller's conjecture.

## 2. Coalgebra, modules, and the correct covariant kernel

Use the CKWW dual coalgebra convention: right Lambda-modules correspond
covariantly to right C-comodules, and left Lambda-modules to left C-comodules.
For E=k this means Delta(c)(a tensor b)=c(ba). With E=k^r put
e_i C e_j=D(e_j Lambda e_i); the corresponding coproduct reverses balanced
tensor factors. This is the convention
in which T is the CKWW tensor algebra and its differential is

    d xi_b = sum_{a,c} mu(a,c;b) xi_c xi_a,

where the xi_a have degree one and mu(a,c;b) is the coefficient of m_b in
m_a m_c. Incompatible idempotent indices have coefficient zero. Use the
acyclic twisting cochain tau(c_b)=-xi_b and tau(E)=0. Thus
d tau+tau*tau=0. In conventions where the canonical cobar generator has
negative coproduct differential, our xi is its negative; this is precisely
the positive-differential tensor algebra in CKWW's main text. Let

    F_r(M)=M tensor_tau T

be the Koszul--Moore equivalence from right C-comodules to right T-modules.
It restricts to an equivalence from bounded finite right Lambda-modules to
perfect right T-modules, sending E to T and D Lambda to E. Here D is the
finite k-dual; it reverses module sides and morphisms.

For bounded finite left Lambda-modules N, use the covariant equivalence

    G(N)=RHom_T(F_r(DN),T)                 (left T-modules).

This is the selected Yoneda equivalence, with the correct variance. Indeed,
the natural enriched identifications

    RHom_Lambda(E,N)
       = RHom_{Lambda^op}(DN,E)
       = RHom_T(F_r(DN),F_r(E))
       = RHom_T(F_r(DN),T)

identify its full Hom action, not just its value at E. On tensor words this
is CKWW's signed map phi_n and the tensor--Hom comparison chi. In particular,
End(E)=T^op; no identification of T and T^op is being made.

For a finite Lambda-bimodule X which is projective as a right Lambda-module,
put

    S(X)=T tensor_tau DX tensor_tau T,
    S(X)^r=RHom_{T, right}(S(X),T).

S(X) is a T-bimodule; its right dual has left action on the target T and right
action by precomposition with the left action on S(X). The assertion is

    G(X tensor_Lambda N) = S(X)^r tensor_T^L G(N),        (2.1)

naturally in X and N, including the enriched morphisms in N. Hence S(X)^r
is Keller's restricted category-bimodule kernel, with its two T-actions.

Here is a construction of the comparison. Finite duality gives the natural
isomorphism

    D(X tensor_Lambda N) = DN square_C DX.

DX is coflat on its left C-side because X is right projective, so this
cotensor computes the derived cotensor. The two-sided cobar comparison gives

    F_r(DN square_C^R DX)
       = F_r(DN) tensor_T^L S(X).                        (2.2)

Concretely, the map into the two-sided cobar complex is the length-zero
inclusion of the cotensor equalizer into DN tensor_E T tensor_E DX. Its
internal cobar differential is dual to multiplication; the two exterior
terms are the two coactions, and cancel on the equalizer. Resolve by cofree
comodules to derive this construction. The standard cofree cobar contraction
shows it is a weak equivalence. It is natural in both arguments and preserves
the remaining coaction, so it retains both bimodule actions. This is the
monoidal Koszul--Moore comparison, not an identification of a one-sided Hom
complex with a two-sided diagonal term by term.

Apply right T-duality to (2.2). Tensor--Hom adjunction gives

    RHom_T(F_r(DN) tensor_T^L S(X),T)
       = RHom_T(F_r(DN),S(X)^r)
       = S(X)^r tensor_T^L RHom_T(F_r(DN),T),

where the last equality uses that F_r(DN) is perfect. This proves (2.1).
All maps are the natural bar/cobar and adjunction maps on functorial
replacements, so the square for a bimodule map X->Y commutes. The finite
objects F_r(DN) give finite perfect models for the Hom calculation. This
accounts for the right adjoint rather than replacing its totalization by an
ordinary tensor.

The relative E-version uses the same cofree contractions componentwise;
E-bimodule tensor products are exact and the finite idempotent decompositions
preserve those contractions. No characteristic assumption enters.

Only finite bimodules, finite bar syzygies, and their homogeneous maps are
needed below. A closed stage-p cochain of input length n factors through the
finite nth bar syzygy. Its singular class is the resulting finite syzygy
roof. The comparisons above apply naturally to each map in this roof.
Functorial cofree coresolutions of these finite comodules are bounded below
with finite terms. The cobar degree is nonnegative, so the totalizations used
in (2.2) have finitely many summands in each fixed degree. There is no
exchange of an unbounded Hom product with an ordinary tensor here.

When X is also left projective, X tensor_Lambda - preserves perfect left
Lambda-complexes. Thus (2.1) descends through the singular quotient. Under
right T-duality the subcategory generated by G(Lambda) corresponds to
thick(E) in perfect right T-modules. CKWW's derived localization T->L kills
this latter subcategory. Consequently the localized action is represented
by the right dual of

    L tensor_T^L S(X) tensor_T^L L.                      (2.3)

One way to check this last assertion without assuming that duality commutes
with arbitrary base change is to use perfect objects: for perfect right
T-modules P there is a natural equality

    RHom_L(P tensor_T^L L,L) = L tensor_T^L RHom_T(P,T).

The functor - tensor_T^L S(X) preserves thick(E), because it is conjugate by
finite duality to X tensor_Lambda -. Therefore it descends to perfect right
L-modules. Its value at L is S(X) tensor_T^L L, and the left T-action extends
across T->L by the localization property. Thus the natural multiplication
L tensor_T^L S(X) tensor_T^L L -> S(X) tensor_T^L L is an isomorphism, and
this object is perfect on the right. Conjugate the descended functor by
perfect L-duality. This gives
(2.3) with its specified action on morphisms. In particular, no base-change
claim for arbitrary nonperfect duals is used.

## 3. The dual form modules are right-word subcomplexes

Write Omega_p=(sJ)^{tensor_E p} tensor_E Lambda, with the transported right
noncommutative-form bimodule structure and degree -p. All Omega_p are finite
and projective on both Lambda-sides: the relative bar syzygy sequences split
on either side inductively.

Put Q=T tensor_tau C tensor_tau T, with augmentation epsilon:Q->T. For c in C
write q_c=1 tensor c tensor 1 (degree zero), and define

    R_i c(a)=c(a m_i),       L_i c(a)=c(m_i a).

Then the two-sided twisting differential is

    d q_c = sum_i xi_i q_{R_i c} - sum_i q_{L_i c} xi_i. (3.1)

This includes the unit and reduced coproduct terms and uses the actual mu.
Let I be the augmentation ideal of T. Its pth power is the span of right
words of length at least p and is stable under d. Define

    Q[p]=Q I^p = T tensor_E C tensor_E I^p.

As a graded bimodule it is free relative to E on the generators

    q_{c; beta_1,...,beta_p} = q_c xi_beta_1 ... xi_beta_p,

of degree p. There is a dg bimodule isomorphism

    S(Omega_p) = Q[p].                                   (3.2)

For clarity, choose the dual basis of Omega_p by declaring that
(c; beta_1,...,beta_p) evaluates the terminal Lambda coefficient by c and
selects the output word s m_beta_p tensor ... tensor s m_beta_1. This fixes
the identification in (3.2) without an implicit tensor-duality sign.

Here is the differential verification. Dualizing the right action on
Omega_p gives R_i acting on c only. Dualizing its left action gives three
groups of terms: multiplication on the first form factor; multiplication of
two adjacent form factors with signs (-1)^j; and multiplication of the last
form factor with the terminal coefficient with sign (-1)^p. The right
coaction contribution to the twisting differential on a degree-p generator
has coefficient -(-1)^p. After reversing the p output factors, these three
groups become, respectively,

    (-1)^{p-1} q_c xi_beta_1 ... xi_beta_(p-1) d xi_beta_p,
    sum_{h=1}^{p-1} (-1)^{h-1}
        q_c xi_beta_1 ... (d xi_beta_h) ... xi_beta_p,
    - sum_i q_{L_i c} xi_i xi_beta_1 ... xi_beta_p.

The other coaction contributes

    sum_i xi_i q_{R_i c} xi_beta_1 ... xi_beta_p.

Together these are exactly d(q_c xi_beta_1 ... xi_beta_p) by (3.1) and the
Leibniz rule. The formula remains valid for p=0 with the middle groups empty.
This proves (3.2) for arbitrary radical multiplication, not only J^2=0.

In the no-sink case let L=L_mu be CKWW's dg Leavitt algebra, with ghost
generators m_i of degree -1. Its relations are

    m_i xi_j = delta_ij (with the indicated vertex idempotent),
    sum_i xi_i m_i = 1 (vertexwise).

The inclusion b_p:Q[p]->Q becomes an isomorphism after two-sided extension
to L. Its inverse on the diagonal generators is

    q_c |-> sum_beta q_{c;beta_1,...,beta_p}
                         m_beta_p ... m_beta_1.          (3.3)

The sums are over composable words with the required endpoints. Both inverse
identities follow by iterating the two Leavitt relations. Since b_p is dg,
its graded inverse (3.3) is automatically dg. No infinite perturbation sum
or unspecified inverse homotopy appears here.

## 4. A natural cochain identification at every finite form stage

For a degree-d cochain z at stage p set n=d+p>=0. Define

    Xi_p: C_E^*(Lambda,Omega_p) -> Hom_{T^e}(Q[p],T).

On the generator selecting c and the output word beta, its value is the sum
of the reverse input dual words, multiplied by the coefficient selected by
c and beta, and by (-1)^{nd}. Thus if z has the single nonzero value

    z(s alpha_n tensor ... tensor s alpha_1)
       = a (s beta_p tensor ... tensor s beta_1 tensor beta_0),

then Xi_p(z) sends q_{c;beta_1,...,beta_p} to

    (-1)^{nd} a c(beta_0) xi_alpha_1 ... xi_alpha_n.       (4.1)

This is a graded vector-space isomorphism. It is a chain isomorphism and is
the finite-dual Koszul--Moore map on Ext, with the stated variance.

To see the chain identity directly, let R_i^(p) and L_i^(p) denote the
transposes on D Omega_p of the right and left multiplication by m_i.
The latter includes the full left form action, not just L_i on the terminal
coefficient c in (3.1). The differential on Hom(Q[p],T) has three types of
terms on a degree-p generator:

    d_T Xi(z),
    - sum_i xi_i Xi(z)(R_i^(p) -),
    (-1)^{d+p} sum_i Xi(z)(L_i^(p) -) xi_i.

These correspond to the internal multiplication faces, the right coefficient
action, and the left coefficient action of the relative Hochschild
differential. Under input reversal, a multiplication at positions i,i+1
becomes a split at position n+1-i. The sign differences are

    (n+1)(d+1)+p-nd = 1                 (mod 2),
    (n+1)(d+1)+(d+1)-nd = n=d+p         (mod 2),
    (n+1)(d+1)+(d+i+1)-nd = n-i         (mod 2).

They are precisely the two exterior signs above and the Leibniz sign in d_T.
This verifies every face.

For the interpretation on derived morphisms, dualize the normalized relative
bar resolution of Lambda. It is the cofree C-bicomodule resolution of C,
with underlying terms C tensor_E (s^{-1}J^vee)^{tensor n} tensor_E C. Its
signed reversed-word identification is the cofree model G^e(T) right adjoint
to the enveloping twisting functor. Hence the actual adjunction is

    Hom_{T^e}(S(X),T)
       = Hom_{C^e}(DX,G^e(T))
       = Hom_{C^e}(DX,D Bar_E(Lambda))
       = Hom_{Lambda^e}(Bar_E(Lambda),X).

For X=Omega_p the inverse of this adjunction is (4.1). Each homogeneous
coefficient pairing is finite. This constructs the cochain comparison and
its naturality; it does not infer it from agreement on a diagonal object.

The stabilization theta_p z=1_{sJ} tensor z contributes (-1)^d on evaluation.
Since (n+1)d+d=nd modulo two, (4.1) gives the literal identity

    Xi_(p+1)(theta_p z)=Xi_p(z)|_{Q[p+1]}.                (4.2)

In particular, theta^p(1) represents the canonical iterated bar-syzygy map
Lambda->Omega_p, and its image is epsilon b_p. Thus b_p represents the
specified dual connecting morphism, not just a convenient isomorphism after
localization.

For a cocycle z, localize Xi_p(z) and precompose with (3.3). This produces

    Psi(z): Q_L -> L[d],                                 (4.3)

where Q_L=L tensor_T Q tensor_T L. Equations (4.1)--(4.2) show representative
and stabilization compatibility. For the elementary cochain above, put

    w=xi_alpha_1 ... xi_alpha_n m_beta_p ... m_beta_1.

Then the values of (4.3) are

    Psi(z)(q_c)=(-1)^{nd} a c(beta_0) w.                  (4.4)

This is the Koszul--Moore image of the dual of the actual singular bimodule
class. Applying the right dual from Section 2 gives Keller's action.

The one-sided mate does not introduce an unknown automorphism of the
endomorphisms of the unit. For a homogeneous psi:P->L of degree d its right
dual is given by

    psi^r(t)(x)=(-1)^{d|t|} t psi(x).

Evaluation at t=1 recovers psi. This is the tensor--Hom adjunction at the
unit, and is compatible with the augmentation, the maps b_p, and shifts.
It identifies the right-dual roof with the class represented by (4.3).
For a general perfect right module P the same mate is obtained by tensoring
the roof with P and then dualizing; naturality of evaluation makes the
square commute for every homogeneous map P->P'. Thus the identification is
an identification of the transported category-bimodule morphism, including
its action on Hom complexes, rather than just evaluation of a natural
transformation at a generator.

Finally, the Hochschild target for perfect LEFT L-modules is L^op. Transport
bimodules through the graded opposite. If q_i=s d_univ(xi_i) and q_e denotes
a vertex generator, the standard bar reversal sends the diagonal generator
for L^op to q_e and its reduced generator to -q_i. The minus sign follows
already from the boundary xi_i q_e-q_e xi_i; the reduced coproduct terms
respect the same reversal. Thus the actual class in the L^op target has
values (4.4) on q_e and the negative of (4.4) on the reduced q_i.

## 5. Agreement with the existing B_infinity comparison

The repaired existence map is the primitive twist of Chen--Li--Wang's map,
transported by the signed graded algebra isomorphism

    vartheta:L_CLW -> L^op,
    alpha_i |-> xi_i,       alpha_i^* |-> -m_i.

Its Taylor coefficients are unchanged by primitive twisting. Its linear
coefficient factors through the opposite corrected diagonal, so it suffices
to compare its values on the vertex and reduced diagonal generators.
Equivalently, restrict its Hochschild cochain along the bar--cobar section:
the vertex generator maps to the empty word, and a reduced generator has
leading term [xi_i]; the remaining terms have bar length greater than one
and the linear comparison vanishes on them.

Let d=n-p. Chen--Li--Wang's elementary path coordinate represents a cochain
with coefficient (-1)^sigma, where

    sigma=dp+d(d+1)/2.

For an E terminal output its Leavitt word is

    beta_1^* ... beta_p^* alpha_n ... alpha_1.

Transport by vartheta gives (-1)^gamma_0 w, where

    gamma_0=p+(n+p)(n+p-1)/2.

Since gamma_0+sigma=nd modulo two, this equals the vertex value prescribed
by (4.4), for the original cochain coefficient.

For a radical terminal output beta_0, the small path word is

    u=beta_0^* beta_1^* ... beta_p^* alpha_n ... alpha_1.

The linear Hochschild map evaluates on s alpha_i as -alpha_i u. Put

    gamma_1=p+1+(n+p+1)(n+p)/2.

After vartheta this value is

    (-1)^{d+gamma_1} w m_beta_0 xi_i
       =(-1)^{d+gamma_1} delta_(beta_0,i) w.

The equalities gamma_1-gamma_0=1+d and gamma_0+sigma=nd modulo two show that,
for the original cochain coefficient a, this is

    -(-1)^{nd} a delta_(beta_0,i) w.

That is exactly the reduced-cell value from the preceding section. The
calculation is for arbitrary n,p, and all structure constants of mu are
retained in the differentials verified in Sections 3--4.

The source change from C_sg,L(A) to C_sg,R(Lambda)^opp induces the canonical
opposite-bimodule map on singular Ext. Its reversed-bar sign is sigma above;
the intervening antipode/transpose comparison has identity linear
coefficient. Consequently the composite is the map Phi_A with Keller's
right-module convention.

The existing comparison is a B_infinity quasi-isomorphism independently of
this identification. Thus Sections 2--5 prove the strong theorem when the
chosen radical quiver of Lambda has no sinks.

## 6. Canonicality under removal of a sink

Let Lambda have a sink e and put f=1-e and B=f Lambda f. Nilpotence gives
Je=0 and hence

    Lambda = [ k  M ]     with M=e Lambda f.
             [ 0  B ]

Let q:Lambda->B be the quotient. As a right Lambda-module, B=f Lambda is
projective. As a left Lambda-module, B has projective dimension at most one:

    0 -> (M,0) -> Lambda f -> (0,B) -> 0,

and (M,0) is a direct sum of the projective left module Lambda e=k e.
The exact functor R=B tensor_Lambda - = f(-) and its inflation right adjoint
induce inverse equivalences on dg singularity categories. The unit
N->inflation(RN) has cone supported at e, hence perfect.

For a bimodule X projective on both sides, set

    q^e(X)=B tensor_Lambda^L X tensor_Lambda^L B.

This sends the diagonal to B and bimodule projectives to bimodule
projectives. The tensor action square commutes after singular quotient:

    R(X tensor_Lambda^L N)
       -> q^e(X) tensor_B^L RN

is induced by N->inflation(RN). Its cone is perfect: X tensor_Lambda Lambda e
is X e, a projective left Lambda-module. More explicitly the cone functor
factors through the perfect-valued functor X e tensor_k e(-)[1], before
applying R. Hence it becomes zero as a dg functor after quotient; this does
not rely on testing an arbitrary category bimodule objectwise.
This construction is natural in X,
N, and bimodule morphisms, and therefore intertwines the classes defining
Keller's specified comparison.

At the relative bar level, two-sided base change of Bar_E(Lambda) is exactly
Bar_(fEf)(B). Any tensor word passing through e vanishes because it cannot
return to f. Both base changes are exact on the bar-syzygy sequences: B is
right Lambda-projective and each f Omega_p is right Lambda-projective.
Thus this derived bimodule map on singular Ext is induced by the strict
corner restriction on singular Hochschild cochains. Chen--Li--Wang prove
that this restriction is a B_infinity quasi-isomorphism for a one-point
coextension. The induced target map is the Hochschild isomorphism of the dg
singularity equivalence. The square with Phi therefore commutes.

It follows that a strong lift for B gives a strong lift for Lambda by
composing with these B_infinity isomorphisms. Iterate the removal of sinks.
The process either reaches a no-sink radical quiver or the semisimple case,
where both singular complexes are acyclic. Passing back to A=Lambda^op
retains Keller's right-module convention throughout.

## 7. Absolute normalization and conclusion

For E=k^r the triangular relative-to-absolute singular normalization from
claim 5 induces the identity on singular bimodule Ext. Ordinary target
normalization and dg Morita invariance use their standard diagonal maps.
Consequently they preserve the equality with Phi established above. No
nonsplit descent or nonbasic extension is claimed.

Subject to a fresh independent mathematical audit of this candidate and its
load-bearing interfaces, this proves the exact strong split-basic theorem
over every field. The circulation manuscript is not modified.

## Two checks with nonzero radical multiplication

These are symbolic consistency checks, not substitutes for the general
argument. For Lambda=k[x]/(x^3), use m_1=x, m_2=x^2 and dual tensor generators
xi,eta. Then d xi=0 and d eta=xi^2. The diagonal differential includes

    d q_x = xi q_1-q_1 xi,
    d q_(x^2) = eta q_1-q_1 eta+xi q_x-q_x xi.

The ordinary central cochain x (n=p=d=0) gives Xi(q_x)=1 and zero on the
other two generators. The two terms involving q_x in d q_(x^2) cancel under
the Hom differential. In the opposite target its reduced-cell value is -1,
which agrees with the corrected linear Leavitt map.

The weight derivation z(x)=x, z(x^2)=2x^2 has n=d=1, p=0. Its Xi values are
-xi on q_x and -2eta on q_(x^2). On the latter generator, d_T(-2eta)=-2xi^2
and the Hom precomposition term is +2xi^2. This check retains the quadratic
cobar differential and works in every characteristic. Opposite transport
changes the reduced-cell signs as in Section 5.

## Primary sources used

- Keller, Singular Hochschild cohomology via the singularity category,
  arXiv:1809.05121v10, source lines 525--574 and 627--664: the adjoint kernel,
  its diagonal, quotient, and specified map; lines 797--817: the lift problem.
- Chen--Keller--Yu Wang--Zhengfang Wang, The dg Leavitt algebra, singular
  Yoneda category and singularity category, arXiv:2109.11278v3, source
  lines 1329--1373: the selected tensor/Yoneda signs; 1996--2168 and
  2185--2228: finite duality, the opposite category, and derived localization.
- Keller, A remark on Hochschild cohomology and Koszul duality,
  arXiv:1911.00965 (local source), lines 468--555: enveloping twisting and
  the image of the coalgebra diagonal.
- Booth--Chuang--Lazarev, Nonsmooth Calabi-Yau structures for algebras and
  coalgebras, arXiv:2502.12162v2, CalabiYauKoszul.tex lines 650--713:
  bimodule Koszul duality, its monoidal comparison, and one-sided duals.
  The relative E extension and the finite-stage formulas above are arguments
  of this candidate, not statements quoted from that source.
- Chen--Li--Wang, arXiv:2007.06895v3, Chen-Li-Wang-2021.tex lines
  2010--2081: left/right singular comparison; 2081--2143: relative forms and
  stabilization; 3195--3238: path-coordinate signs; 3768--3882: linear
  comparison and suspended evaluation; 2302--2468 and 3102--3127:
  one-point-coextension invariance.
- Wang, arXiv:1801.07990v1, source lines 407--543: bar-syzygy representatives
  and the canonical stabilization interpretation.

## Candidate checks still required

A fresh audit must check the dg-natural kernel comparison with its correct
one-sided dual, the strict identification S(Omega_p)=Q I^p, the signed
adjunction Xi_p, the passage from unit mates to the opposite target, and the
canonical sink square. An agreement of objects alone is not sufficient at
any of these points. The old undualized comparison must not be revived.

## Canonical implications

The strong theorem remains open pending a fresh independent mathematical
audit and lead adjudication. Section 1 is a proved/agent refutation of the
undualized kernel comparison; its explicit Ext calculation is independent of
the remaining candidate. A corrected comparison must include the one-sided
derived dual, as Sections 2--5 propose. Sections 3--4 supply explicit finite
form-stage and stabilization formulas, and Section 6 proposes the canonical
sink square. The existing existence theorem and manuscript are unchanged.
